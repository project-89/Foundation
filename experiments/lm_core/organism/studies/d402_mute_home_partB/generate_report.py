#!/usr/bin/env python3
"""
Deterministic, Zero-Bare-Assert Confirmatory Report Generator for `d402_mute_home_partB` (R2-final).

Verification scope (stated honestly):
  - Independently recomputes ALL B2, B3, B4 paired statistics (exact 2^n sign-flip tests,
    paired means/SDs/95% t-CIs, non-preregistered exact-enumeration Wilcoxon cross-checks,
    and Gate R1-R5 rungs) directly from the 16 Cohort 1 raw JSONs + 16 read-certs and the
    64 Cohort 2 Fresh Gate raw JSONs in `runs/`.
  - Independently verifies manifest completeness, event types, lock SHA, output directories,
    exact kernel/env flags, standing configuration fields, software/hardware version parity
    across arms, Stage 2 == Final Cohort 2 decision equality, Stage 3 exposure fingerprint
    match, and SHA-256 binding between bundle copies, locked git files at `12e1fb544`/
    `9b0dee9b0`, and external scratch binaries (`.final.pkl`, `.trace.npz`, `.r0.npz`).
  - Cross-checks B1 (OL, CL-all, CL-ctx), post-results band-level & life-level B1(ii) `r0`
    telemetry, and signed/absolute S8 scale-guard values against `final_confirmatory_verdict.json`
    and `external_evidence_extracted.json` (produced by `extract_external_evidence.py` outside
    the locked analyzer from the hashed scratch binaries).

Zero bare `assert` statements (`_require(...)` throughout) so `python3` and `python3 -O`
produce 100% byte-identical `REPORT.md`, `audit_extract.json`, and `manifest_sha256.json`.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import math
import os
import platform
import sys

sys.dont_write_bytecode = True

import numpy as np  # noqa: E402
import scipy  # noqa: E402
from scipy import stats as sp_stats  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
LOCK_COMMIT = "12e1fb544f565b57dac39b457bf78bc2e23fc0e2"
STAGE3_COMMIT = "9b0dee9b0f6677022298f11a5af4a6cfa009dfcc"

ACTUAL_C1_DIR = "/Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1"
BUNDLE_PATH_LABEL = "/Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/promotion_bundle/"
STAGE2_CWD_LABEL = "/Users/parzival/workspace/foundation-lean-integrate2"

SLOW_REL_BAR = 0.65
READ_REL_BAR = 0.65
EVAL_CONVERGE_BAR = 0.85
NULL_MAX_BAR = 0.35
CL_CTX_CLAIM_MIN_M = 3
EXP_MIN_HOMES, EXP_MIN_LIVES, EXP_MIN_COLLAPSED = 4, 3, 2

T1_VERBATIM = (
    "Read hygiene: inferiority beyond 10 pp was not detected. This is a safety test at "
    "alpha=0.05/6, which at n=8 catches a 20 pp deterioration only about half the time. "
    "Non-inferiority is not established. Point estimates and 95% CIs are reported."
)

STAGE2_CMD = (
    "(cwd: /Users/parzival/workspace/foundation-lean-integrate2) "
    "python3 experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py "
    "--gate-only --cohort2-dir /Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/cohort2_gate "
    "--lock-commit 12e1fb544f565b57dac39b457bf78bc2e23fc0e2 "
    "--out /Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/stage2_gate_confirmatory.json"
)
STAGE3_CMD = (
    "python3 /Users/parzival/workspace/foundation-d402-lock/experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py "
    "--cohort1-dir /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1 "
    "--exposure-only --lock-commit 12e1fb544f565b57dac39b457bf78bc2e23fc0e2 "
    "--out /Users/parzival/workspace/foundation-d402-lock/experiments/lm_core/organism/studies/d402_mute_home_partB/exposure_only.json"
)
STAGE4_CMD = (
    "python3 /Users/parzival/workspace/foundation-d402-lock/experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py "
    "--cohort1-dir /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1 "
    "--cohort2-dir /Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/cohort2_gate "
    "--exposure-json /Users/parzival/workspace/foundation-d402-lock/experiments/lm_core/organism/studies/d402_mute_home_partB/exposure_only.json "
    "--exposure-sha256 8849aa9e2b015fd185bb872a7caa828b84cd9177dda14a4580cb090004506877 "
    "--lock-commit 12e1fb544f565b57dac39b457bf78bc2e23fc0e2 "
    "--out /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/final_confirmatory_verdict.json"
)
EXTRACT_CMD = (
    "OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 "
    "NUMBA_CACHE_DIR=/Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/.numba_cache_w0 "
    "python3 /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/promotion_bundle/extract_external_evidence.py"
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
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_jsonl(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return [json.loads(ln) for ln in f if ln.strip()]


def _fmt_gap_hm(utc_a: str, utc_b: str) -> str:
    ta = datetime.datetime.strptime(utc_a, "%Y-%m-%dT%H:%M:%SZ")
    tb = datetime.datetime.strptime(utc_b, "%Y-%m-%dT%H:%M:%SZ")
    sec = int((tb - ta).total_seconds())
    _require(sec > 0, f"Expected {utc_b} > {utc_a}, got {sec}s")
    hrs, rem = divmod(sec, 3600)
    mins = rem // 60
    return f"{hrs}h {mins:02d}m"


def _sign_matrix(n: int) -> np.ndarray:
    idx = np.arange(1 << n, dtype=np.uint32)[:, None]
    bits = (idx >> np.arange(n, dtype=np.uint32)[None, :]) & 1
    return np.where(bits == 1, 1.0, -1.0).astype(np.float64)


def exact_signflip_threeway(
    deltas: list[float], margin: float, alpha_ni: float, alpha_inf: float, *, safety_only: bool = False
) -> dict:
    """Independent exact 2^n one-sided sign-flip test + scipy-independent exact-enumeration Wilcoxon."""
    n = len(deltas)
    _require(1 <= n <= 20, f"Invalid n={n}")
    d = np.asarray(deltas, dtype=np.float64)
    _require(bool(np.all(np.isfinite(d))), f"Non-finite delta detected: {deltas}")
    S = _sign_matrix(n)
    total = 1 << n

    def _p1s(vec: np.ndarray) -> tuple[int, float]:
        obs = float(np.sum(vec))
        tol = 1e-12 * max(1.0, abs(obs), float(np.sum(np.abs(vec))))
        ge = int(np.count_nonzero((S @ vec) >= obs - tol))
        _require(ge >= 1, f"Sign-flip ge={ge} < 1")
        return ge, ge / total

    shifted = d + margin
    ge_ni, p_ni = _p1s(shifted)
    ge_inf, p_inf = _p1s(-shifted)

    mean_d = float(np.mean(d))
    sd_d = float(np.std(d, ddof=1)) if n >= 2 else 0.0
    if n >= 2 and sd_d > 0.0:
        tcrit = float(sp_stats.t.ppf(0.975, df=n - 1))
        half = tcrit * sd_d / math.sqrt(n)
        ci_lo, ci_hi = mean_d - half, mean_d + half
        ci_degenerate = False
    else:
        ci_lo, ci_hi = mean_d, mean_d
        ci_degenerate = True

    nz = shifted[np.abs(shifted) > 1e-12]
    m_nz = int(nz.size)
    if m_nz == 0:
        wilcoxon_ge, wilcoxon_total, wilcoxon_p_ni = 1, 1, 1.0
    else:
        abs_nz = np.abs(nz)
        order = np.argsort(abs_nz, kind="mergesort")
        ranks = np.empty(m_nz, dtype=np.float64)
        i = 0
        while i < m_nz:
            j = i
            while j + 1 < m_nz and abs(abs_nz[order[j + 1]] - abs_nz[order[i]]) <= 1e-12:
                j += 1
            ranks[order[i : j + 1]] = 0.5 * ((i + 1) + (j + 1))
            i = j + 1
        signed_ranks = np.where(nz > 0.0, ranks, -ranks)
        Snz = _sign_matrix(m_nz)
        obs_w = float(np.sum(signed_ranks))
        tol_w = 1e-12 * max(1.0, abs(obs_w), float(np.sum(ranks)))
        wilcoxon_ge = int(np.count_nonzero((Snz @ signed_ranks) >= obs_w - tol_w))
        wilcoxon_total = 1 << m_nz
        wilcoxon_p_ni = wilcoxon_ge / wilcoxon_total

    res = {
        "role": "safety_only" if safety_only else "primary_ni",
        "ni_claim_permitted": not safety_only,
        "n": n,
        "total_sign_flips": total,
        "margin": margin,
        "deltas_exact": [round(float(x), 6) for x in d.tolist()],
        "mean_delta": round(mean_d, 6),
        "sd_delta": round(sd_d, 6),
        "ci95_lo": round(ci_lo, 6),
        "ci95_hi": round(ci_hi, 6),
        "ci_degenerate": ci_degenerate,
        "min_delta": round(float(np.min(d)), 6),
        "max_delta": round(float(np.max(d)), 6),
        "p_inf_ge_count": ge_inf,
        "p_inf_1s": round(p_inf, 6),
        "p_inf_exact_frac": f"{ge_inf}/{total}",
        "fail_inferior": bool(p_inf <= alpha_inf),
    }
    if safety_only:
        res["nominal_p_ni_ge_count_not_a_claim"] = ge_ni
        res["nominal_pass_ni_not_a_claim"] = bool(p_ni <= alpha_ni)
    else:
        res["p_ni_ge_count"] = ge_ni
        res["p_ni_1s"] = round(p_ni, 6)
        res["p_ni_exact_frac"] = f"{ge_ni}/{total}"
        res["min_achievable_p_1s"] = round(1.0 / total, 6)
        res["wilcoxon_nonprereg_ge_count"] = wilcoxon_ge
        res["wilcoxon_nonprereg_total"] = wilcoxon_total
        res["wilcoxon_nonprereg_p_ni_1s"] = round(wilcoxon_p_ni, 6)
        res["wilcoxon_nonprereg_exact_frac"] = f"{wilcoxon_ge}/{wilcoxon_total}"
        res["pass_ni"] = bool(p_ni <= alpha_ni)
    return res


def clopper_pearson_upper_zero_fails(k: int, alpha: float = 0.05) -> float:
    _require(k >= 1, f"k must be >= 1, got {k}")
    return round(1.0 - (alpha ** (1.0 / k)), 6)


def eval_gate_r15_from_raw(life: dict, ctrl: dict) -> dict[str, bool]:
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
    ext = load_json(os.path.join(HERE, "external_evidence_extracted.json"))

    # Read seeds & thresholds directly from PREREG_LOCK.json (G6 / §7 nit 7)
    c1_seeds = list(prereg["seed_blocks_freshness_verified"]["cohort1_primary_N8"])
    c2_seeds = list(prereg["seed_blocks_freshness_verified"]["cohort2_gate_primary_N16"])
    ni_rule = prereg["confirmatory_rules_v4"]["standard_three_way_NI_and_safety_rule_R1_R2_R3"]
    alpha_ni = float(ni_rule["alpha_ni_for_PASS"])
    alpha_inf = float(ni_rule["alpha_inf_for_FAIL_INFERIOR_bonferroni"])
    ni_margins = {ep["name"]: float(ep["margin"]) for ep in ni_rule["PASS_NI_endpoints_4"]}
    sf_margins = {ep["name"]: float(ep["margin"]) for ep in ni_rule["SAFETY_ONLY_endpoints_2_R3"]}
    _require(
        T1_VERBATIM == prereg["claim_scope_and_permitted_claims_T1_to_T4"]["permitted_claim_if_PASS"]["read_hygiene_T1_exact"],
        "T1_VERBATIM mismatch against PREREG_LOCK.json",
    )

    # Cross-check locked repo hashes against PREREG_LOCK.json & local bundle copies
    repo_hashes = ext["repo_locked_hashes_at_9b0dee9b0"]
    m3_prereg = prereg["m3_joint_oc_verification_summary"]
    _require(
        sha256_file(os.path.join(HERE, "PREREG_LOCK.json"))
        == repo_hashes["experiments/lm_core/organism/studies/d402_mute_home_partB/PREREG_LOCK.json"],
        "PREREG_LOCK.json bundle copy != locked git file",
    )
    oc_sha = sha256_file(os.path.join(HERE, "joint_oc_decide.json"))
    _require(
        oc_sha == m3_prereg["oc_json_sha256"]
        == repo_hashes["experiments/lm_core/organism/studies/d402_mute_home_partB/joint_oc_decide.json"],
        "joint_oc_decide.json SHA mismatch",
    )
    for k_rel, k_prereg in [
        ("experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py", "analyzer_sha256"),
        ("experiments/lm_core/organism/studies/d402_mute_home_partB/run_partb_launcher.py", "launcher_sha256"),
        ("experiments/lm_core/organism/studies/d402_mute_home_partB/run_joint_oc.py", "oc_script_sha256"),
        ("experiments/lm_core/organism/studies/d402_mute_home_partB/test_analyze_partb.py", "synthetic_tests_sha256"),
    ]:
        _require(repo_hashes[k_rel] == m3_prereg[k_prereg], f"{k_rel} SHA mismatch")

    exp_sha = sha256_file(os.path.join(HERE, "exposure_only.json"))
    _require(
        exp_sha == repo_hashes["experiments/lm_core/organism/studies/d402_mute_home_partB/exposure_only.json"],
        "exposure_only.json SHA mismatch vs committed 9b0dee9b0",
    )

    # Verify exposure_only.json metadata & N6 counts
    _require(exp["mode"] == "EXPOSURE_ONLY_BLINDED_E10_N6", f"exposure mode unexpected: {exp['mode']}")
    _require(
        exp["git"]["git_head"] == LOCK_COMMIT
        and exp["git"]["lock_commit"] == LOCK_COMMIT
        and exp["git"]["dirty"] is False
        and exp["git"]["dev_dryrun"] is False,
        "exposure_only.json git provenance mismatch",
    )
    _require(
        exp["exposure_met"] is True
        and exp["target_n"] == len(c1_seeds)
        and exp["n_valid_pairs"] == len(c1_seeds)
        and exp["valid_seeds"] == c1_seeds
        and exp["baseline_invalid_seeds"] == []
        and exp["n_candidate_missing_or_crashed"] == 0,
        "exposure_only.json counts mismatch",
    )
    _require(
        exp["s4_open_loop_monopole_band_homes"] >= EXP_MIN_HOMES
        and exp["s4_open_loop_monopole_band_lives"] >= EXP_MIN_LIVES
        and exp["s4_open_loop_monopole_collapsed_lt065"] >= EXP_MIN_COLLAPSED,
        "N6 bar unmet despite exposure_met=True",
    )

    # Verify Stage 2 & Final Verdict provenance, equality, and ALL empty defect/failure lists
    _require(stage2["verdict"] == "GATE_PASS_PROCEED_TO_COHORT1" and stage2["stop_before_cohort1"] is False, "Stage 2 verdict mismatch")
    _require(
        stage2["git"]["git_head"] == LOCK_COMMIT
        and stage2["git"]["lock_commit"] == LOCK_COMMIT
        and stage2["git"]["dirty"] is False
        and stage2["git"]["dev_dryrun"] is False,
        "Stage 2 git provenance mismatch",
    )
    _require(stage2["cohort2_decision"] == verdict["cohort2_decision"], "Stage 2 != Final cohort2_decision")
    _require(verdict["verdict"] == "PASS" and verdict["raw_verdict"] == "PASS", "Final verdict not PASS")
    _require(
        verdict["git"]["lock_commit"] == LOCK_COMMIT
        and verdict["git"]["git_head"] == STAGE3_COMMIT
        and verdict["git"]["dirty"] is False
        and verdict["git"]["dev_dryrun"] is False,
        "Final verdict git provenance mismatch",
    )
    for empty_key in (
        "defect_reasons", "inferior_reasons", "inconclusive_reasons",
        "baseline_invalid_seeds", "candidate_missing_or_crashed", "candidate_law_trace_fails",
        "e9_identical_arms", "candidate_probe_errors", "candidate_discordant_converge",
    ):
        _require(verdict[empty_key] == [], f"Expected empty {empty_key}, got {verdict[empty_key]}")
    _require(verdict["valid_seeds"] == c1_seeds, f"Final valid_seeds mismatch: {verdict['valid_seeds']}")
    _require(verdict["cohort1_decision"]["exposure_met"] is True, "cohort1_decision.exposure_met != True")
    _require(verdict["cohort1_decision"]["s8_ok"] is True and verdict["cohort1_decision"]["s8_n_exceed_20pct"] == 0, "S8 decision mismatch")
    _require(verdict["B2_details"]["s3_null_fails"] == [], "B2 s3_null_fails non-empty")
    _require(verdict["B3_details"]["hard_fails"] == [], "B3 hard_fails non-empty")
    b4d = verdict["B4_details"]
    _require(
        b4d["valid_seeds"] == c2_seeds
        and b4d["baseline_invalid_seeds"] == []
        and b4d["missing_unit0_seeds"] == []
        and b4d["u0_law_trace_fails"] == []
        and b4d["e9_identical_arms_seeds"] == []
        and b4d["discordant_unit0_failures"] == [],
        "B4_details lists non-empty",
    )

    # Cross-check EVERY copied bundle file against external_evidence_extracted.json original scratch SHA
    ext_map = ext["external_scratch_evidence_hashes_P7_G5"]
    copy_bindings = [
        ("exposure_only.json", f"{ACTUAL_C1_DIR}/exposure_only.json"),
        ("final_confirmatory_verdict.json", f"{ACTUAL_C1_DIR}/final_confirmatory_verdict.json"),
        ("stage2_gate_confirmatory.json", "/Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/stage2_gate_confirmatory.json"),
        ("r13b_dev1303_comparison.json", "/Users/parzival/workspace/foundation-scratch/mute_home_partb_dev1303/r13b_dev1303_comparison.json"),
        ("runs/cohort1/manifest.jsonl", f"{ACTUAL_C1_DIR}/manifest.jsonl"),
        ("runs/cohort2_gate/manifest.jsonl", "/Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/cohort2_gate/manifest.jsonl"),
    ]
    for rel, orig in copy_bindings:
        _require(sha256_file(os.path.join(HERE, rel)) == ext_map[orig]["sha256"], f"Bundle copy {rel} != original {orig}")

    # Verify Cohort 1 manifest (including actual Cohort 1 out_json path check per R2 Item 7!)
    c1_dir = os.path.join(HERE, "runs", "cohort1")
    c1_manifest = load_jsonl(os.path.join(c1_dir, "manifest.jsonl"))
    _require(all(e["event"] in ("launch", "completed") for e in c1_manifest), "Unexpected C1 manifest event")
    c1_launches = [e for e in c1_manifest if e["event"] == "launch"]
    c1_completed = [e for e in c1_manifest if e["event"] == "completed"]
    expected_c1_pairs = {(s, arm) for s in c1_seeds for arm in ("monopole", "unit0_phasor")}
    _require(len(c1_launches) == 2 * len(c1_seeds) and len(c1_completed) == 2 * len(c1_seeds), "C1 manifest counts mismatch")
    _require({(e["seed"], e["arm"]) for e in c1_launches} == expected_c1_pairs, "C1 launch pair set mismatch")
    _require({(e["seed"], e["arm"]) for e in c1_completed} == expected_c1_pairs, "C1 completed pair set mismatch")
    for e in c1_launches:
        _require(
            e["git_head"] == LOCK_COMMIT
            and e["dev_dryrun"] is False
            and e["allow_rerun_killed"] is False
            and e["per_combo"] == 256
            and e["depth"] == 32
            and str(e["out_json"]).startswith(ACTUAL_C1_DIR + "/"),
            f"C1 launch provenance/path mismatch: {e}",
        )
    c1_wall_seconds = sum(float(e["seconds"]) for e in c1_completed)
    c1_times_utc = sorted(e["utc"] for e in c1_manifest)

    # Verify Cohort 1 raw JSONs (explicit key presence / explicit absence for defaulted keys — R2 Item 7!)
    c1_rows = []
    d_eval, d_nf, d_neg_oe, d_cert = [], [], [], []
    total_c1_inproc_seconds = 0.0
    total_c1_law_calls = 0
    env_fingerprints = set()
    c1_absent_default_keys = ("pacemaker", "read_phase", "bank_source", "bank_strike")
    for s in c1_seeds:
        jm = load_json(os.path.join(c1_dir, f"C1_d32_{s}_monopole.json"))
        ju = load_json(os.path.join(c1_dir, f"C1_d32_{s}_unit0_phasor.json"))
        cm = load_json(os.path.join(c1_dir, f"C1_d32_{s}_monopole.json.cert.json"))
        cu = load_json(os.path.join(c1_dir, f"C1_d32_{s}_unit0_phasor.json.cert.json"))
        for arm, j, c, exp_code in [("monopole", jm, cm, "0"), ("unit0_phasor", ju, cu, "1")]:
            for suf in (".json", ".json.cert.json", ".json.law.json"):
                rel = f"runs/cohort1/C1_d32_{s}_{arm}{suf}"
                orig = f"{ACTUAL_C1_DIR}/C1_d32_{s}_{arm}{suf}"
                _require(sha256_file(os.path.join(HERE, rel)) == ext_map[orig]["sha256"], f"SHA mismatch {rel}")
            _require(j["seed"] == s and j["K"] == 8 and j["T"] == 2 and j["depth"] == 32 and j["per_combo"] == 256, f"C1 config mismatch {s}/{arm}")
            ex_cfg = j["extra"]
            _require(
                ex_cfg["bank_target"] == arm
                and ex_cfg["write_keys"] == "none"
                and ex_cfg["context_mode"] == "gain"
                and ex_cfg["write_gate"] == "bells",
                f"C1 explicit standing config mismatch {s}/{arm}",
            )
            # Explicitly require omitted keys are NOT overridden to non-default values (launcher/organism defaults apply)
            for k_abs in c1_absent_default_keys:
                _require(k_abs not in ex_cfg, f"Unexpected key {k_abs} in C1 extra on {s}/{arm}")
            rr = j["runtime_record"]
            _require(rr["git_head"] == LOCK_COMMIT, f"C1 git_head mismatch {s}/{arm}")
            _require(rr["resolved_kernel"] == "exact" and rr["sparse"] is False and rr["noise_thread"] is False, f"C1 env mismatch {s}/{arm}")
            _require(str(rr["history_vocab"]) == "16" and rr["optimize"] == 0, f"C1 vocab/opt mismatch {s}/{arm}")
            env_fingerprints.add((rr["numpy_version"], rr["numba_version"], rr["llvmlite_version"], rr["machine"]))
            ltc = rr["law_trace_codes_incl_cert"]
            _require(set(ltc.keys()) == {exp_code} and int(ltc[exp_code]) > 1_000_000, f"C1 law trace mismatch {s}/{arm}")
            total_c1_law_calls += int(ltc[exp_code])
            _require(j["eval"]["target"] >= EVAL_CONVERGE_BAR, f"C1 eval < {EVAL_CONVERGE_BAR} on {s}/{arm}")
            _require(j["shuffled"]["target"] <= NULL_MAX_BAR and j["frozen"]["target"] <= NULL_MAX_BAR, f"C1 null > {NULL_MAX_BAR} on {s}/{arm}")
            _require(c["replay_identical"] is True and c["bound"]["holds"] is True and c["owner_recalls"] >= 100, f"C1 cert fail {s}/{arm}")
            total_c1_inproc_seconds += float(j["seconds"])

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
            "mono_c6_count": int(cm["c6_other_lit_at_end_count"]),
            "unit0_c6_count": int(cu["c6_other_lit_at_end_count"]),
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

    all_16_no_filler_one = all(r["mono_no_filler"] == 1.0 and r["unit0_no_filler"] == 1.0 for r in c1_rows)
    _require(all_16_no_filler_one, "Expected share_no_filler_lit == 1.0 on all 16 Cohort 1 lives")

    # Verify Cohort 2 Fresh Gate manifest & all 64 raw JSONs
    c2_dir = os.path.join(HERE, "runs", "cohort2_gate")
    c2_manifest = load_jsonl(os.path.join(c2_dir, "manifest.jsonl"))
    _require(all(e["event"] in ("launch", "completed") for e in c2_manifest), "Unexpected C2 manifest event")
    c2_launches = [e for e in c2_manifest if e["event"] == "launch"]
    c2_completed = [e for e in c2_manifest if e["event"] == "completed"]
    expected_c2_triples = {(s, arm, part) for s in c2_seeds for arm in ("monopole", "unit0_phasor") for part in ("life", "controls")}
    c2_n_runs = len(expected_c2_triples)
    _require(len(c2_launches) == c2_n_runs and len(c2_completed) == c2_n_runs, "C2 manifest counts mismatch")
    _require({(e["seed"], e["arm"], e["part"]) for e in c2_launches} == expected_c2_triples, "C2 launch set mismatch")
    _require({(e["seed"], e["arm"], e["part"]) for e in c2_completed} == expected_c2_triples, "C2 completed set mismatch")
    locked_c2_dir = prereg["external_paths_outside_repo_R6_N5"]["cohort2_gate_dir"]
    for e in c2_launches:
        _require(
            e["git_head"] == LOCK_COMMIT
            and e["dev_dryrun"] is False
            and e["allow_rerun_killed"] is False
            and str(e["out_json"]).startswith(locked_c2_dir + "/"),
            f"C2 launch provenance/path mismatch: {e}",
        )
    c2_wall_seconds = sum(float(e["seconds"]) for e in c2_completed)
    c2_times_utc = sorted(e["utc"] for e in c2_manifest)

    c2_rows = []
    d_tb, d_neg_lk = [], []
    total_c2_inproc_seconds = 0.0
    total_c2_law_calls = 0
    c2_absent_default_keys = ("pacemaker", "read_phase", "bank_strike")
    for s in c2_seeds:
        ml = load_json(os.path.join(c2_dir, "monopole", f"FCXP0KSL_bt-monopole_R64_W64_life_{s}.json"))
        mc = load_json(os.path.join(c2_dir, "monopole", f"FCXP0KSL_bt-monopole_R64_W64_controls_{s}.json"))
        ul = load_json(os.path.join(c2_dir, "unit0_phasor", f"FCXP0KSL_bt-unit0_phasor_R64_W64_life_{s}.json"))
        uc = load_json(os.path.join(c2_dir, "unit0_phasor", f"FCXP0KSL_bt-unit0_phasor_R64_W64_controls_{s}.json"))
        for arm, part, j, exp_code in [
            ("monopole", "life", ml, "0"), ("monopole", "controls", mc, "0"),
            ("unit0_phasor", "life", ul, "1"), ("unit0_phasor", "controls", uc, "1"),
        ]:
            rel = f"runs/cohort2_gate/{arm}/FCXP0KSL_bt-{arm}_R64_W64_{part}_{s}.json"
            orig = f"{locked_c2_dir}/{arm}/FCXP0KSL_bt-{arm}_R64_W64_{part}_{s}.json"
            _require(sha256_file(os.path.join(HERE, rel)) == ext_map[orig]["sha256"], f"C2 SHA mismatch {rel}")
            cfg = j["config"]
            _require(
                j["seed"] == s and j["bank_target"] == arm and j["part"] == part
                and j["per_cue"] == 96 and j["eval_reps"] == 24
                and cfg["registers"] == 64 and cfg["width"] == 64
                and cfg["write_keys"] == "none" and cfg["context_mode"] == "gain"
                and cfg["bank_source"] == "slots" and cfg["write_gate"] == "bells",
                f"C2 explicit standing config mismatch {s}/{arm}/{part}",
            )
            for k_abs in c2_absent_default_keys:
                _require(k_abs not in cfg, f"Unexpected key {k_abs} in C2 config on {s}/{arm}/{part}")
            rr = j["runtime_record"]
            _require(
                j["partb_env"]["git_commit"] == LOCK_COMMIT
                and rr["git_head"] == LOCK_COMMIT
                and rr["resolved_kernel"] == "exact"
                and rr["sparse"] is False
                and rr["noise_thread"] is False
                and rr["optimize"] == 0,
                f"C2 runtime mismatch {s}/{arm}/{part}",
            )
            env_fingerprints.add((rr["numpy_version"], rr["numba_version"], rr["llvmlite_version"], rr["machine"]))
            ltc = j["law_trace_codes"]
            _require(set(ltc.keys()) == {exp_code} and int(ltc[exp_code]) > 0, f"C2 law trace mismatch {s}/{arm}/{part}")
            total_c2_law_calls += int(ltc[exp_code])
            total_c2_inproc_seconds += float(j["seconds"])

        mr = eval_gate_r15_from_raw(ml, mc)
        ur = eval_gate_r15_from_raw(ul, uc)
        _require(all(mr.values()) and all(ur.values()), f"Gate R1-R5 failure on seed {s}")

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

    _require(len(env_fingerprints) == 1, f"Runtime library/machine mismatch across arms: {env_fingerprints}")
    rt_numpy, rt_numba, rt_llvm, rt_machine = next(iter(env_fingerprints))

    # Recompute all 6 endpoint tests & cross-check element-by-element + integer p-counts
    stats = {
        "B2_eval_target": exact_signflip_threeway(d_eval, ni_margins["B2_eval_target"], alpha_ni, alpha_inf, safety_only=False),
        "B3_share_no_filler_lit": exact_signflip_threeway(d_nf, ni_margins["B3_share_no_filler_lit"], alpha_ni, alpha_inf, safety_only=False),
        "B3_neg_share_other_end_safety": exact_signflip_threeway(d_neg_oe, sf_margins["B3_neg_share_other_end"], alpha_ni, alpha_inf, safety_only=True),
        "B3_share_certified_safety": exact_signflip_threeway(d_cert, sf_margins["B3_share_certified"], alpha_ni, alpha_inf, safety_only=True),
        "B4_gate_train_success_B": exact_signflip_threeway(d_tb, ni_margins["B4_gate_train_success_B"], alpha_ni, alpha_inf, safety_only=False),
        "B4_gate_neg_leak_eval": exact_signflip_threeway(d_neg_lk, ni_margins["B4_gate_neg_leak_eval"], alpha_ni, alpha_inf, safety_only=False),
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
        _require(len(got["deltas_exact"]) == len(ref["deltas"]), f"Delta length mismatch {key}")
        for x_g, x_r in zip(got["deltas_exact"], ref["deltas"]):
            _require(abs(x_g - float(x_r)) <= 1e-6, f"Element delta mismatch {key}: {x_g} vs {x_r}")
        for fld in ("mean_delta", "sd_delta", "ci95_lo", "ci95_hi"):
            _require(abs(got[fld] - float(ref[fld])) <= 1e-6, f"Mismatch {key}.{fld}: {got[fld]} vs {ref[fld]}")
        ge_ni_got = got["nominal_p_ni_ge_count_not_a_claim"] if got["role"] == "safety_only" else got["p_ni_ge_count"]
        _require(
            round(float(ref["p_ni_1s"]) * got["total_sign_flips"]) == ge_ni_got
            and round(float(ref["p_inf_1s"]) * got["total_sign_flips"]) == got["p_inf_ge_count"],
            f"Exact sign-flip integer count mismatch on {key}",
        )
        _require(got["fail_inferior"] == ref["fail_inferior"], f"fail_inferior mismatch {key}")
        if got["role"] == "primary_ni":
            _require(got["pass_ni"] == ref["pass_ni"], f"pass_ni mismatch {key}")

    # Cross-check B1, post-results band-level r0 (H8), CL-ctx wins (H9), and signed S8 (G2)
    b1 = verdict["B1_details"]
    ol_rows = b1["ol_swap_rows"]
    cl_all_rows = b1["cl_all_rows"]
    cl_ctx_rows = b1["cl_ctx_rows"]
    r0_stats = b1["r0_life_stats"]
    band_r0_rows = ext["band_level_r0_H8"]
    cl_ctx_extra = ext["cl_ctx_pos0_wins_H9"]
    s8_signed = ext["s8_signed_per_life_Opt2"]

    _require(len(ol_rows) == exp["s4_open_loop_monopole_band_homes"] and len(b1["ol_fails"]) == 0, "OL counts mismatch")
    _require(len({r["seed"] for r in ol_rows}) == exp["s4_open_loop_monopole_band_lives"], "OL lives mismatch")
    _require(len(cl_all_rows) == len(band_r0_rows) and len(b1["cl_all_fails"]) == 0, "CL-all/band_r0 mismatch")
    _require(len(cl_ctx_rows) == len(cl_ctx_extra) and len(b1["cl_ctx_fails"]) == 0, "CL-ctx mismatch")
    _require(len(r0_stats) == len(c1_seeds) and b1["r0_missing_seeds"] == [], "r0_life_stats mismatch")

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
    _require(mono_ol_collapsed == exp["s4_open_loop_monopole_collapsed_lt065"], "OL collapsed count != exposure_only")

    for r_cl, r_r0 in zip(cl_all_rows, band_r0_rows):
        _require(r_cl["seed"] == r_r0["seed"] and r_cl["home"] == r_r0["home"] and r_cl["role"] == r_r0["role"], "Band r0 alignment mismatch")
        _require(r_cl["unit0_phasor_over_power_rel"] >= SLOW_REL_BAR, f"CL-all fail: {r_cl}")
        _require(r_r0["r0_frac_lt_025"] == 0.0 and r_r0["r0_n_lit"] > 0, f"Band r0 unexpected: {r_r0}")

    for r_ctx, r_ex in zip(cl_ctx_rows, cl_ctx_extra):
        _require(r_ctx["seed"] == r_ex["seed"] and r_ctx["home"] == r_ex["home"], "CL-ctx extra alignment mismatch")
        _require(r_ctx["slow_rel"] >= SLOW_REL_BAR and r_ctx["read_rel"] >= READ_REL_BAR, f"CL-ctx fail: {r_ctx}")
        _require(r_ex["pos0_wins"] >= 16, f"R12 pos0_wins < 16: {r_ex}")

    s8_verdict_per_life = [float(x) for x in b1["s8_per_life_rel_diffs"]]
    _require(len(s8_verdict_per_life) == len(c1_seeds) == len(s8_signed["per_life"]), "S8 length mismatch")
    for s_exp, v_abs, s_row in zip(c1_seeds, s8_verdict_per_life, s8_signed["per_life"]):
        _require(s_row["seed"] == s_exp, f"S8 seed order mismatch: {s_row['seed']} != {s_exp}")
        _require(abs(abs(s_row["signed_rel_diff"]) - abs(v_abs)) <= 2e-5, f"S8 per-life mismatch on {s_exp}")
        _require(abs(s_row["signed_rel_diff"]) <= 0.20, f"S8 > 20% on {s_exp}")
    s8_pooled_abs = abs(float(b1["s8_pooled_rel_diff"]))
    _require(abs(abs(s8_signed["pooled_signed_rel_diff_med_of_meds"]) - s8_pooled_abs) <= 2e-5, "S8 pooled mismatch")
    _require(s8_pooled_abs <= 0.10, "S8 pooled > 10%")

    ol_lives = len({r["seed"] for r in ol_rows})
    cl_all_lives = len({r["seed"] for r in cl_all_rows})
    ol_pairs = {(r["seed"], r["home"]) for r in ol_rows}
    cl_all_pairs = {(r["seed"], r["home"]) for r in cl_all_rows}
    shared_ol_cl_pairs = sorted(ol_pairs & cl_all_pairs)
    ol_counts_by_seed = {s: sum(1 for r in ol_rows if r["seed"] == s) for s in sorted({r["seed"] for r in ol_rows})}
    max_ol_seed, max_ol_in_one_seed = max(ol_counts_by_seed.items(), key=lambda kv: kv[1])
    min_all_b1_unit0_rel = min(
        min(r["unit0_phasor_over_power_rel"] for r in ol_rows),
        min(r["unit0_phasor_over_power_rel"] for r in cl_all_rows),
    )

    total_r0_rows = sum(int(r["n_lit_rows"]) for r in r0_stats)
    r0_p05_min = min(float(r["r0_p05"]) for r in r0_stats)
    r0_p05_max = max(float(r["r0_p05"]) for r in r0_stats)
    r0_min_all = min(float(r["r0_min"]) for r in r0_stats)
    r0_max_min = max(float(r["r0_min"]) for r in r0_stats)
    _require(max(float(r["frac_lt_025"]) for r in r0_stats) == 0.0, "Unexpected life r0 < 0.25")

    band_r0_total_lit = sum(int(r["r0_n_lit"]) for r in band_r0_rows)
    band_r0_p05_range = [round(min(r["r0_p05"] for r in band_r0_rows), 6), round(max(r["r0_p05"] for r in band_r0_rows), 6)]
    band_r0_min_range = [round(min(r["r0_min"] for r in band_r0_rows), 6), round(max(r["r0_min"] for r in band_r0_rows), 6)]

    # R2 Item 7 & §7 nit 2: Separate out-of-range vs beyond-margin checks + symmetric favourable disclosure
    arch_ranges = verdict["B3_details"]["archived_reference_ranges"]
    arch_oe_lo, arch_oe_hi = float(arch_ranges["share_other_lit_at_end_A32l"][0]), float(arch_ranges["share_other_lit_at_end_A32l"][1])
    arch_ct_lo, arch_ct_hi = float(arch_ranges["share_certified_A32l"][0]), float(arch_ranges["share_certified_A32l"][1])
    m_oe_safety = sf_margins["B3_neg_share_other_end"]

    mono_oe_out = [r["seed"] for r in c1_rows if not (arch_oe_lo <= r["mono_other_end"] <= arch_oe_hi)]
    u0_oe_above_max = [
        {"seed": r["seed"], "unit0_other_end": r["unit0_other_end"], "delta_neg_other_end": r["delta_neg_other_end"]}
        for r in c1_rows if r["unit0_other_end"] > arch_oe_hi
    ]
    u0_oe_beyond_margin = [
        {"seed": r["seed"], "unit0_other_end": r["unit0_other_end"], "delta_neg_other_end": r["delta_neg_other_end"]}
        for r in c1_rows if r["delta_neg_other_end"] < -m_oe_safety
    ]
    _require(len(mono_oe_out) == 0, f"Unexpected concurrent monopole out-of-range other_end: {mono_oe_out}")
    _require(len(u0_oe_above_max) == 1 and len(u0_oe_beyond_margin) == 1, "Expected exactly 1 adverse out-of-range/beyond-margin life")
    _require(u0_oe_above_max[0]["seed"] == u0_oe_beyond_margin[0]["seed"], "Out-of-range seed != beyond-margin seed")
    adv_seed = u0_oe_above_max[0]["seed"]
    rem7_deltas = [r["delta_neg_other_end"] for r in c1_rows if r["seed"] != adv_seed]
    u0_oe_below_min = [{"seed": r["seed"], "unit0_other_end": r["unit0_other_end"]} for r in c1_rows if r["unit0_other_end"] < arch_oe_lo]
    u0_ct_above_max = [{"seed": r["seed"], "unit0_certified": r["unit0_certified"]} for r in c1_rows if r["unit0_certified"] > arch_ct_hi]

    # R2 Item 7: Select OC boundary scenarios by label (never positional [1:5] slice!)
    oc_by_name = {sc["scenario"]: sc for sc in oc["joint_oc_results"]["joint_oc_scenarios"]}
    oc_eq = oc_by_name["equivalent_Delta_0"]
    bd_names = [
        "B2_eval_target_Delta=-0.02",
        "B3_share_no_filler_lit_Delta=-0.02",
        "B4_gate_train_success_B_Delta=-0.02",
        "B4_gate_neg_leak_eval_Delta=-0.02",
    ]
    for bn in bd_names:
        _require(bn in oc_by_name, f"Missing OC boundary scenario {bn}")
    n_mc = int(oc_eq["n_mc"])
    p_pass_eq = float(oc_eq["P_PASS"])
    p_fail_eq = float(oc_eq["P_FAIL_total"])
    max_bd_p_pass = max(float(oc_by_name[bn]["P_PASS"]) for bn in bd_names)

    def _mc_se(p: float) -> float:
        return round(math.sqrt(p * (1.0 - p) / n_mc), 4)

    cl_ctx_meets_claim = bool(len(cl_ctx_rows) >= CL_CTX_CLAIM_MIN_M)
    gap_stage2_to_c1 = _fmt_gap_hm(ext["stage2_gate_confirmatory_mtime_utc"], c1_times_utc[0])
    gap_dev1303_to_c1 = _fmt_gap_hm(ext["dev1303_manifest_utc"][1], c1_times_utc[0])

    b1_summary = {
        "b1_i_ol": {
            "k_homes": len(ol_rows),
            "n_lives": ol_lives,
            "max_homes_seed": max_ol_seed,
            "max_homes_in_single_life": max_ol_in_one_seed,
            "shared_seed_home_pairs_with_cl_all": [[s, h] for s, h in shared_ol_cl_pairs],
            "monopole_collapsed_lt065": mono_ol_collapsed,
            "monopole_min_rel": round(min(r["monopole_over_power_rel"] for r in ol_rows), 6),
            "monopole_max_rel": round(max(r["monopole_over_power_rel"] for r in ol_rows), 6),
            "unit0_fails": 0,
            "unit0_min_rel": round(min(r["unit0_phasor_over_power_rel"] for r in ol_rows), 6),
            "unit0_max_rel": round(max(r["unit0_phasor_over_power_rel"] for r in ol_rows), 6),
            "clopper_pearson_95_onesided_home": clopper_pearson_upper_zero_fails(len(ol_rows), 0.05),
            "clopper_pearson_95_twosided_home": clopper_pearson_upper_zero_fails(len(ol_rows), 0.025),
            "clopper_pearson_95_onesided_life": clopper_pearson_upper_zero_fails(ol_lives, 0.05),
        },
        "b1_i_cl_all": {
            "k_prime_homes": len(cl_all_rows),
            "n_lives": cl_all_lives,
            "unit0_fails": 0,
            "unit0_min_rel": round(min(r["unit0_phasor_over_power_rel"] for r in cl_all_rows), 6),
            "unit0_max_rel": round(max(r["unit0_phasor_over_power_rel"] for r in cl_all_rows), 6),
            "min_across_ol_and_cl_all": round(min_all_b1_unit0_rel, 6),
            "clopper_pearson_95_onesided_home": clopper_pearson_upper_zero_fails(len(cl_all_rows), 0.05),
            "clopper_pearson_95_twosided_home": clopper_pearson_upper_zero_fails(len(cl_all_rows), 0.025),
            "clopper_pearson_95_onesided_life": clopper_pearson_upper_zero_fails(cl_all_lives, 0.05),
        },
        "b1_i_cl_ctx": {
            "m_homes": len(cl_ctx_rows),
            "prereg_claim_threshold_m": CL_CTX_CLAIM_MIN_M,
            "defect_guard_passed": True,
            "meets_confirmatory_claim_threshold": cl_ctx_meets_claim,
            "status_note": (
                f"Defect guard passed (0/{len(cl_ctx_rows)} fails); confirmatory live closed-loop context claim withheld "
                f"because m = {len(cl_ctx_rows)} < {CL_CTX_CLAIM_MIN_M} preregistered threshold."
            ),
            "unit0_fails": 0,
            "rows": cl_ctx_extra,
        },
        "b1_ii_hopf_r0_descriptive": {
            "n_lives": len(r0_stats),
            "total_lit_rows_life": total_r0_rows,
            "life_r0_p05_range": [round(r0_p05_min, 6), round(r0_p05_max, 6)],
            "life_r0_min_range": [round(r0_min_all, 6), round(r0_max_min, 6)],
            "life_max_frac_lt_025": 0.0,
            "band_level_provenance": "Post-results descriptive extract computed outside locked analyze_partb.py via extract_external_evidence.py from hashed .r0.npz files.",
            "band_n_homes": len(band_r0_rows),
            "band_total_lit_rows": band_r0_total_lit,
            "band_r0_p05_range": band_r0_p05_range,
            "band_r0_min_range": band_r0_min_range,
            "band_max_frac_lt_025": 0.0,
            "per_life": r0_stats,
            "per_band_home": band_r0_rows,
        },
        "b1_iii_s8_scale_guard": {
            "pooled_definition": "abs(median(u0_per_life_medians) / median(mono_per_life_medians) - 1.0)",
            "signed_extract_provenance": "Signed per-life values and raw all-homes figure computed post-results via extract_external_evidence.py; abs values cross-checked to <=2e-5 against locked analyze_partb.py.",
            "pooled_mono_median": s8_signed["pooled_mono_median_of_life_medians"],
            "pooled_unit0_median": s8_signed["pooled_unit0_median_of_life_medians"],
            "pooled_signed_rel_diff": s8_signed["pooled_signed_rel_diff_med_of_meds"],
            "pooled_abs_rel_diff": round(s8_pooled_abs, 6),
            "pooled_all_homes_signed_rel_diff": s8_signed["pooled_all_homes_signed_rel_diff"],
            "per_life": s8_signed["per_life"],
            "max_per_life_abs_rel_diff": round(max(abs(r["signed_rel_diff"]) for r in s8_signed["per_life"]), 6),
            "n_exceed_20pct": 0,
            "pass": True,
        },
    }

    dev_cl_row = dev1303["b1_diagnostics"]["b1_i_cl_all_rows"][0]
    dev_ctx_row = dev1303["b1_diagnostics"]["b1_i_cl_ctx_rows"][0]
    dev_rc = dev1303["read_cert"]

    return {
        "study_id": "d402_mute_home_partB",
        "prereg_id": prereg["prereg_id"],
        "verdict": verdict["verdict"],
        "generator_runtime": {
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
        },
        "provenance": {
            "parent_commit": prereg["parent_commit"],
            "lock_commit": LOCK_COMMIT,
            "stage3_exposure_commit": STAGE3_COMMIT,
            "git_commit_timestamps_utc": ext["git_commit_timestamps"],
            "bundle_path": BUNDLE_PATH_LABEL,
            "stage2_cwd": STAGE2_CWD_LABEL,
            "exposure_only_sha256": exp_sha,
            "stage2_gate_verdict_sha256": sha256_file(os.path.join(HERE, "stage2_gate_confirmatory.json")),
            "stage2_gate_verdict_birthtime_utc": ext["stage2_gate_confirmatory_birthtime_utc"],
            "stage2_gate_verdict_mtime_utc": ext["stage2_gate_confirmatory_mtime_utc"],
            "gap_stage2_verdict_to_cohort1_launch": gap_stage2_to_c1,
            "gap_dev1303_completion_to_cohort1_launch": gap_dev1303_to_c1,
            "final_verdict_sha256": sha256_file(os.path.join(HERE, "final_confirmatory_verdict.json")),
            "joint_oc_sha256": oc_sha,
            "prereg_lock_sha256": sha256_file(os.path.join(HERE, "PREREG_LOCK.json")),
            "extractor_script_sha256": sha256_file(os.path.join(HERE, "extract_external_evidence.py")),
            "external_evidence_extracted_sha256": sha256_file(os.path.join(HERE, "external_evidence_extracted.json")),
            "cohort2_utc_window": [c2_times_utc[0], c2_times_utc[-1]],
            "cohort1_utc_window": [c1_times_utc[0], c1_times_utc[-1]],
            "cohort2_n_runs": c2_n_runs,
            "cohort2_inproc_elapsed_hours": round(total_c2_inproc_seconds / 3600.0, 2),
            "cohort2_summed_wall_hours": round(c2_wall_seconds / 3600.0, 2),
            "cohort1_n_runs": 2 * len(c1_seeds),
            "cohort1_inproc_elapsed_hours": round(total_c1_inproc_seconds / 3600.0, 2),
            "cohort1_summed_wall_hours": round(c1_wall_seconds / 3600.0, 2),
            "cohort1_total_law_calls_incl_cert": total_c1_law_calls,
            "cohort2_total_law_calls": total_c2_law_calls,
            "recorded_runtime_stack": {
                "numpy_version": rt_numpy, "numba_version": rt_numba,
                "llvmlite_version": rt_llvm, "machine": rt_machine,
                "resolved_kernel": "exact", "sparse": False, "noise_thread": False, "optimize": 0,
            },
            "standing_config_absent_default_keys": {
                "cohort1": list(c1_absent_default_keys),
                "cohort2": list(c2_absent_default_keys),
                "note": "Keys omitted from run JSON extra/config inherit locked organism.py defaults (pacemaker=None, read_phase=False, bank_source='slots', bank_strike='relax').",
            },
            "e9_identical_arms_counts": {"cohort1": 0, "cohort2": 0},
            "external_scratch_files_hashed": len(ext_map),
            "stage_commands": {
                "stage2": STAGE2_CMD,
                "stage3": STAGE3_CMD,
                "stage4": STAGE4_CMD,
                "post_results_extract": EXTRACT_CMD,
            },
        },
        "b1_physical_rescue": b1_summary,
        "ol_swap_rows": ol_rows,
        "cl_all_rows": cl_all_rows,
        "endpoint_statistics": stats,
        "archived_reference_ranges_H3": {
            "share_other_lit_at_end_A32l": [arch_oe_lo, arch_oe_hi],
            "share_certified_A32l": [arch_ct_lo, arch_ct_hi],
            "concurrent_monopole_out_of_range_other_end": mono_oe_out,
            "unit0_adverse_above_max_other_end": u0_oe_above_max,
            "unit0_adverse_beyond_margin_other_end": u0_oe_beyond_margin,
            "remaining_7_seeds_delta_neg_other_end_range": [round(min(rem7_deltas), 6), round(max(rem7_deltas), 6)],
            "unit0_favourable_below_min_other_end": u0_oe_below_min,
            "unit0_favourable_above_max_certified": u0_ct_above_max,
        },
        "cohort1_per_seed": c1_rows,
        "cohort2_per_seed": c2_rows,
        "t1_verbatim_read_hygiene_statement": T1_VERBATIM,
        "pre_cohort1_dev_r13b_1303_non_confirmatory": {
            "dev_only": True,
            "prereg_stop_go_rule": "None (PREREG_LOCK.json defines R13(b) solely as an optional pre-lock dev check under T4, with no stop/go gate).",
            "counts_toward_cl_ctx_m_threshold": False,
            "manifest_utc_window": ext["dev1303_manifest_utc"],
            "runtime_git_head_end_of_run": dev1303["runtime_record"]["git_head"],
            "inproc_elapsed_hours": round(float(dev1303["seconds"]) / 3600.0, 2),
            "eval_monopole": round(float(dev1303["behavior"]["eval_target"]["monopole"]), 6),
            "eval_unit0": round(float(dev1303["behavior"]["eval_target"]["unit0_phasor"]), 6),
            "eval_delta": round(float(dev1303["behavior"]["eval_target"]["delta"]), 6),
            "read_cert_monopole": dev_rc["monopole"],
            "read_cert_unit0": dev_rc["unit0_phasor"],
            "read_cert_deltas": dev_rc["deltas"],
            "band_home_id": int(dev_cl_row["home"]),
            "band_home_near_pi_rad": float(dev_cl_row["near_pi"]),
            "band_home_near_pi_deg": round(math.degrees(float(dev_cl_row["near_pi"])), 2),
            "b1_cl_all_ratio": float(dev_cl_row["unit0_phasor_over_power_rel"]),
            "b1_cl_ctx_slow_rel": round(float(dev_ctx_row["slow_rel"]), 6),
            "b1_cl_ctx_read_rel": round(float(dev_ctx_row["read_rel"]), 6),
            "r0_n_lit_rows": int(dev1303["b1_diagnostics"]["b1_ii_r0"]["r0_n_total"]),
            "r0_min": float(dev1303["b1_diagnostics"]["b1_ii_r0"]["r0_life_min"]),
            "r0_frac_lt_025": float(dev1303["b1_diagnostics"]["b1_ii_r0"]["r0_life_frac_lt_025"]),
            "s8_abs_rel_diff": float(dev1303["b1_diagnostics"]["s8_scale_guard"]["abs_rel_diff"]),
        },
        "prelock_joint_oc_summary": {
            "n_mc": n_mc,
            "m2_min_gate_margin_sds": oc["m2_gate_rung_calibration"]["min_finite_margin_in_pooled_sds"],
            "P_PASS_equiv": p_pass_eq,
            "P_PASS_equiv_mc_se": _mc_se(p_pass_eq),
            "P_FAIL_equiv": p_fail_eq,
            "P_FAIL_equiv_mc_se": _mc_se(p_fail_eq),
            "max_boundary_P_PASS": max_bd_p_pass,
            "max_boundary_P_PASS_mc_se": _mc_se(max_bd_p_pass),
            "t4_assumption": prereg["claim_scope_and_permitted_claims_T1_to_T4"]["candidate_body_null_assumption_T4"],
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
    rt = prov["recorded_runtime_stack"]
    dev = ex["pre_cohort1_dev_r13b_1303_non_confirmatory"]
    oc = ex["prelock_joint_oc_summary"]
    arch = ex["archived_reference_ranges_H3"]
    c1_n = len(ex["cohort1_per_seed"])
    c2_n = len(ex["cohort2_per_seed"])
    s8_min_abs = min(abs(r["signed_rel_diff"]) for r in s8["per_life"])
    s8_max_abs = s8["max_per_life_abs_rel_diff"]
    out_adv = arch["unit0_adverse_above_max_other_end"][0]
    rem7_lo, rem7_hi = arch["remaining_7_seeds_delta_neg_other_end_range"]
    cl_ctx_pairs_str = " and ".join(f"`{r['seed']}/{r['home']}`" for r in cl_ctx["rows"])
    fav_oe = arch["unit0_favourable_below_min_other_end"]
    fav_ct = arch["unit0_favourable_above_max_certified"]
    fav_note = ""
    if fav_oe or fav_ct:
        bits = []
        if fav_oe:
            bits.append(", ".join(f"seed `{x['seed']}` (`other_end = {x['unit0_other_end']:.4f} < {arch['share_other_lit_at_end_A32l'][0]:.5f}`)" for x in fav_oe))
        if fav_ct:
            bits.append(", ".join(f"seed `{x['seed']}` (`certified = {x['unit0_certified']:.4f} > {arch['share_certified_A32l'][1]:.5f}`)" for x in fav_ct))
        fav_note = " In the favourable direction, `unit0_phasor` also lay outside the archived range on " + " and ".join(bits) + "."

    lines = [
        "# `d402_mute_home_partB` — Confirmatory Study of the `unit0_phasor` Bell-Readout Law",
        "",
        f"**Confirmatory Verdict:** **`{ex['verdict']}`** (Zero defects, zero inferiorities, zero inconclusives; primary Cohort 1 `n = {c1_n}` + Cohort 2 Fresh Gate `n = {c2_n}`, zero replacements, zero extensions).",
        "",
        "---",
        "",
        "## 1. Geometric Problem & Physical Law",
        "",
        "In the Resonant Organism's two-unit register homes ($w = (w_0, w_1) \\in \\mathbb{C}^2 \\setminus \\{0\\}$), the baseline `SoftCeilingBank` bell-readout law (`monopole`) drives the slow bank from the complex sum $w_0 + w_1$. Phase-equivariant continuous readouts on the unit sphere $S^3 \\subset \\mathbb{C}^2$ correspond to continuous sections of the degree-1 Hopf line bundle over $S^2$ (via the Hopf fibration $S^3 \\to S^2$). Because this line bundle has Chern number $1$, every continuous $U(1)$-equivariant section must vanish on at least one Hopf fiber (generically on finitely many fibers, each a circle of codimension 2 in $S^3$, or complex line in $\\mathbb{C}^2$). For `monopole`, that zero fiber is the anti-phase diagonal $\\{w_0 = -w_1\\}$: when two units in a carved home lock near relative phase $|\\delta - \\pi| \\le 0.064\\text{ rad}$, their monopole sum cancels and the slow bell collapses.",
        "",
        "The candidate law `unit0_phasor` replaces the monopole sum with the phase-preserving single-unit phasor scaled by home amplitude, $r_\\text{home} \\cdot (w_0 / |w_0|)$ (with zero regularized at $w_0 = 0$ and exact radial magnitude $|w_0|$ logged live as $r_0$). Because `unit0_phasor` is discontinuous on the Hopf fiber $\\{w_0 = 0\\}$ (a circle in $S^3$, complex line in $\\mathbb{C}^2$), it escapes the continuous-section obstruction on the anti-phase diagonal $\\{w_0 = -w_1\\}$ by relocating its topological defect to $\\{w_0 = 0\\}$. Our working physical hypothesis — evaluated descriptively via live $r_0$ telemetry below — is that lit Stuart-Landau register equilibria remain bounded away from $\\{w_0 = 0\\}$. The phase-discarding law `power_ceiling` removes the topological defect altogether by discarding complex phase and serves as the same-home upper-envelope physical normalizer in isolated probes.",
        "",
        "This preregistered confirmatory study tests whether `unit0_phasor` removes anti-phase slow-bell collapse on fresh seeds while preserving non-inferiority on 32-back sequence recall, filler isolation, and Fresh Gate behavior, without triggering safety deterioration in read hygiene or shifting the non-band slow-bell scale.",
        "",
        "---",
        "",
        "## 2. Provenance, Blinding & Execution Record",
        "",
        "| Field | Recorded Value (Source) |",
        "|---|---|",
        f"| Preregistration ID | `{ex['prereg_id']}` (`PREREG_LOCK.json`) |",
        f"| Parent commit | `{prov['parent_commit']}` (`git` at `{prov['git_commit_timestamps_utc']['7f5b28658']}`) |",
        f"| Single lock commit (`LOCK_SHA`) | `{prov['lock_commit']}` (`git` at `{prov['git_commit_timestamps_utc']['12e1fb544']}`) |",
        f"| Stage 3 blinded exposure commit (`DESCENDANT_ALLOWLIST`: `LEDGER.md` + `exposure_only.json` only) | `{prov['stage3_exposure_commit']}` (`git` at `{prov['git_commit_timestamps_utc']['9b0dee9b0']}`) |",
        f"| `PREREG_LOCK.json` SHA-256 | `{prov['prereg_lock_sha256']}` (verified against `12e1fb544`) |",
        f"| `exposure_only.json` SHA-256 | `{prov['exposure_only_sha256']}` (verified against `9b0dee9b0`) |",
        f"| `stage2_gate_confirmatory.json` SHA-256 / APFS `birthtime` & `mtime` | `{prov['stage2_gate_verdict_sha256']}` / `{prov['stage2_gate_verdict_birthtime_utc']}` (birth & mtime identical) |",
        f"| `final_confirmatory_verdict.json` SHA-256 | `{prov['final_verdict_sha256']}` |",
        f"| Pre-lock `joint_oc_decide.json` SHA-256 | `{prov['joint_oc_sha256']}` (verified against `12e1fb544`) |",
        f"| Recorded runtime stack (verified identical across all {prov['cohort1_n_runs'] + prov['cohort2_n_runs']} runs) | `resolved_kernel={rt['resolved_kernel']}`, `sparse={rt['sparse']}`, `noise_thread={rt['noise_thread']}`, `optimize={rt['optimize']}`, `HISTORY_VOCAB=16` (C1), `numpy={rt['numpy_version']}`, `numba={rt['numba_version']}`, `llvmlite={rt['llvmlite_version']}`, `machine={rt['machine']}` *(single-threaded BLAS/Numba env vars enforced by launcher, not serialized in run JSONs)* |",
        f"| Stage 2 Fresh Gate (`2601–2616`, `n = {c2_n}`, `{c2_n}` seeds × 2 arms × (life + controls) = `{prov['cohort2_n_runs']}` runs) | `{prov['cohort2_utc_window'][0]}` to `{prov['cohort2_utc_window'][1]}` (`{prov['cohort2_inproc_elapsed_hours']:.2f}` summed in-process elapsed hours; `{prov['cohort2_summed_wall_hours']:.2f}` summed per-run wall-clock hours) |",
        f"| Stage 3 Cohort 1 runs (`2801–2808`, `n = {c1_n}`, `{prov['cohort1_n_runs']}` full `d = 32, P = 256` lives + read-certs) | `{prov['cohort1_utc_window'][0]}` to `{prov['cohort1_utc_window'][1]}` (`{prov['cohort1_inproc_elapsed_hours']:.2f}` summed in-process elapsed hours; `{prov['cohort1_summed_wall_hours']:.2f}` summed per-run wall-clock hours) |",
        f"| Pure law-trace & `E9` identical-arms checks | **100% pure** (`{prov['cohort1_total_law_calls_incl_cert']:,}` C1 calls incl. read-cert; `{prov['cohort2_total_law_calls']:,}` C2 calls); `E9` identical arms: `{prov['e9_identical_arms_counts']['cohort1']}/{c1_n}` (C1), `{prov['e9_identical_arms_counts']['cohort2']}/{c2_n}` (C2) |",
        f"| Pre-lock joint OC (`n_mc = {oc['n_mc']:,}`, `M2` min Gate rung margin = `{oc['m2_min_gate_margin_sds']:.2f}` pooled SDs) | `P(PASS; equiv) = {oc['P_PASS_equiv']:.4f} ± {oc['P_PASS_equiv_mc_se']:.4f}`, `P(FAIL; Δ=0) = {oc['P_FAIL_equiv']:.4f} ± {oc['P_FAIL_equiv_mc_se']:.4f}`, max boundary `P(PASS; Δ=-m) = {oc['max_boundary_P_PASS']:.4f} ± {oc['max_boundary_P_PASS_mc_se']:.4f}` *(Monte Carlo SEs; see `T4` below)* |",
        f"| External binary/scratch evidence hashed (`external_evidence_extracted.json`) | **`{prov['external_scratch_files_hashed']}`** files (all 16 `.final.pkl`, 16 `.trace.npz`, 16 `.r0.npz`, all original raw JSONs & manifests); extractor script `extract_external_evidence.py` SHA-256 `{prov['extractor_script_sha256']}` |",
        "",
        f"> **Pre-lock OC `T4` assumption:** {oc['t4_assumption']} **Applicability note:** Because `R13(b)` ran after the lock and did not feed the pre-lock simulation, `T4`'s assumption that candidate-body null rates come from monopole-trained bodies applies in full.",
        "",
        f"**Blinding sequence consistent with manifests and git history:** Stage 2 Fresh Gate (`2601–2616`) finished at `{prov['cohort2_utc_window'][1]}` and created `stage2_gate_confirmatory.json` (APFS `birthtime` & `mtime` `{prov['stage2_gate_verdict_birthtime_utc']}`, `GATE_PASS_PROCEED_TO_COHORT1`) `{prov['gap_stage2_verdict_to_cohort1_launch']}` before Cohort 1 primary (`2801–2808`) launched at `{prov['cohort1_utc_window'][0]}` from an isolated detached worktree pinned to `12e1fb544`. Stage 3 `--exposure-only` evaluated monopole open-loop exposure strictly without computing `unit0_phasor` efficacy, found `exposure_met = True` (`{ol['k_homes']}` monopole band homes across `{ol['n_lives']}` lives, `{ol['monopole_collapsed_lt065']}` collapsed `< {SLOW_REL_BAR}`, exceeding `>= {EXP_MIN_HOMES} / >= {EXP_MIN_LIVES} / >= {EXP_MIN_COLLAPSED}`), and committed `exposure_only.json` + its SHA-256 in `LEDGER.md` (`9b0dee9b0`) prior to unblinding Stage 4. *(Artifact-level limitation: static files cannot cryptographically prove no human inspected raw Cohort 1 JSONs before `9b0dee9b0`, nor did `stage2_gate_confirmatory.json` embed an internal UTC timestamp; however, `exposure_met = True` with `0` baseline-invalid seeds left zero branching, replacement, or extension choices open.)*",
        "",
        "### 2.1 Logged Operational Deviations, Exact Commands & Commit Durability (`P1–P7`, `H8`)",
        "",
        f"1. **Cohort 1 output directory (`P1`):** Cohort 1 executed in `{ACTUAL_C1_DIR}/` rather than the locked path `mute_home_partb_runs/cohort1_d32` in `PREREG_LOCK.json` (kept isolated from Stage 2; `find /Users/parzival/workspace/foundation-scratch -name 'C1_d32_28*' -not -path '*/mute_home_partb_cohort1/*'` returned empty, confirming no second Cohort 1 run exists under the locked path). Cohort 2 paths match the lock verbatim.",
        f"2. **Stage 2 verdict filename & timestamp (`P2`):** Saved as `stage2_gate_confirmatory.json` rather than the locked filename `stage2_gate_verdict.json`; JSON has no embedded UTC field, while APFS `birthtime` and `mtime` are both `{prov['stage2_gate_verdict_birthtime_utc']}` (`{prov['gap_stage2_verdict_to_cohort1_launch']}` before Cohort 1 launched).",
        f"3. **Exploratory 3rd Gate arm omitted (`P3`):** `PREREG_LOCK.json` Stage 2 listed `~4.2 CPU-h across 3 arms`; only the 2 confirmatory arms (`monopole` and `unit0_phasor`, `{prov['cohort2_n_runs']}` runs, `{prov['cohort2_inproc_elapsed_hours']:.2f}` summed in-process elapsed hours) ran (`exploratory_power_ceiling: null`). The omitted arm was exploratory and does not enter `decide()`.",
        f"4. **Post-lock timing of optional dev `R13(b)` seed `1303` (`P4`):** `PREREG_LOCK.json` listed `R13(b)` as an optional *pre-lock* dev check (with no stop/go gate). In execution, `LOCK_SHA = 12e1fb544` (freezing `R3` and `T1`) was committed at `{prov['git_commit_timestamps_utc']['12e1fb544']}`, and `R13(b)` launched **after** the lock at `{dev['manifest_utc_window'][0]}` (`manifest.jsonl` `git_head: 12e1fb544`), finishing at `{dev['manifest_utc_window'][1]}` (`{prov['gap_dev1303_completion_to_cohort1_launch']}` before Cohort 1 launched). The artifacts show `R13(b)` launched after the lock and no earlier `R13(b)` run is recorded. Its end-of-run `runtime_record.git_head = {dev['runtime_git_head_end_of_run'][:9]}` reflects concurrent Wave 4 commits (`d403–d406` & Lean 4, `{prov['git_commit_timestamps_utc']['c51950498']}`) advancing `W2` while `R13(b)` ran (`git merge-base --is-ancestor 12e1fb544 c51950498` passes and `git diff --stat 12e1fb544 c51950498` across `organism/` runtime, `d1213_law`, `d1215_homeostasis`, and `d402_mute_home_partB` is empty).",
        "5. **Post-results band-level `r0` extraction (`H8`):** Although `T2` called for life/band `r0` reporting and locked `analyze_partb.py` computes `live_r0_by_home` internally, it serialized only `r0_life_stats` into `final_confirmatory_verdict.json`. Band-level `r0` statistics (plus signed per-life `S8`, raw all-homes `S8`, and `pos==0` win counts) were therefore extracted post-results by `extract_external_evidence.py` (outside the locked analyzer) from the hashed `.r0.npz`/`.trace.npz`/`.final.pkl` binaries and are labeled descriptive/post-results throughout.",
        "6. **Commit durability & reproduction (`P5`):** Stage 3 commit `9b0dee9b0` currently lives on detached HEAD in `/Users/parzival/workspace/foundation-d402-lock`. Both `12e1fb544` and `9b0dee9b0` must be tagged and pushed immediately, and `9b0dee9b0` integrated into `W2` by `--no-ff` merge (never rebase/cherry-pick) so commit hashes remain intact. Because subsequent post-results commits sit outside `DESCENDANT_ALLOWLIST`, re-running locked `analyze_partb.py` in confirmatory mode requires checking out `9b0dee9b0` (and `analyze_partb.py` uses non-recursive `os.listdir`, so the staging subdir inside Cohort 1 does not affect Stage 4 reproduction).",
        f"7. **Bundle location & evidence binding (`P7`/`G5`):** Staging bundle path: `{BUNDLE_PATH_LABEL}`. `generate_report.py` runs over lightweight copied JSONs whose SHA-256s are cross-verified against the original scratch files and locked git blobs at `12e1fb544`/`9b0dee9b0`; all `{prov['external_scratch_files_hashed']}` external files are pinned in `external_evidence_extracted.json` via `extract_external_evidence.py`.",
        "8. **Exact command lines (`P6`):**",
        f"   - Stage 2: `{STAGE2_CMD}`",
        f"   - Stage 3: `{STAGE3_CMD}` *(operator attestation to be recorded in `LEDGER.md`: `analyze_partb.py` ran once on Cohort 1 prior to `9b0dee9b0` — this single `--exposure-only` call)*",
        f"   - Stage 4: `{STAGE4_CMD}`",
        f"   - Post-results external extract: `{EXTRACT_CMD}`",
        "",
        "---",
        "",
        "## 3. Confirmatory Primary, Guard & Safety Results (`B1`–`B4`, `S8`)",
        "",
        "### 3.1 Physical Mute-Home Rescue (`B1(i)`) and Guards / Descriptive Diagnostics (`B1(ii)`, `S8`)",
        "",
        f"- **`B1(i-OL)` — Open-loop swap on monopole-trained bodies (`k = {ol['k_homes']}` near-$\\pi$ band homes across `{ol['n_lives']}` lives):**",
        f"  - Under **`monopole`**: **`{ol['monopole_collapsed_lt065']} / {ol['k_homes']}` (`{100.0 * ol['monopole_collapsed_lt065'] / ol['k_homes']:.1f}%`) collapsed below `{SLOW_REL_BAR}`** of same-home `power_ceiling` (range `{ol['monopole_min_rel']:.4f}`–`{ol['monopole_max_rel']:.4f}`).",
        f"  - Under **`unit0_phasor`**: **no collapse in `{ol['k_homes']}/{ol['k_homes']}` tested homes (including all `{ol['monopole_collapsed_lt065']}` that collapsed under `monopole`)** (`0/{ol['k_homes']}` failures; range **`{ol['unit0_min_rel']:.4f}`–`{ol['unit0_max_rel']:.4f}`**).",
        f"  - Exact Clopper-Pearson 95% upper bounds on failure probability: home-level one-sided **`{ol['clopper_pearson_95_onesided_home']:.4f}`** (two-sided `{ol['clopper_pearson_95_twosided_home']:.4f}`); life-level one-sided (`0/{ol['n_lives']}` lives) **`{ol['clopper_pearson_95_onesided_life']:.4f}`**.",
        f"- **`B1(i-CL-all)` — Isolated probes on candidate-trained bodies, all roles (`k' = {cl_all['k_prime_homes']}` near-$\\pi$ band homes across `{cl_all['n_lives']}` lives):**",
        f"  - **No collapse in `{cl_all['k_prime_homes']}/{cl_all['k_prime_homes']}` tested homes** (`0/{cl_all['k_prime_homes']}` failures; range **`{cl_all['unit0_min_rel']:.4f}`–`{cl_all['unit0_max_rel']:.4f}`** of same-home `power_ceiling`).",
        f"  - Exact Clopper-Pearson 95% upper bounds: home-level one-sided **`{cl_all['clopper_pearson_95_onesided_home']:.4f}`** (two-sided `{cl_all['clopper_pearson_95_twosided_home']:.4f}`); life-level one-sided (`0/{cl_all['n_lives']}` lives) **`{cl_all['clopper_pearson_95_onesided_life']:.4f}`**.",
        f"  - *Clustering & non-independence caveat (`H6`):* Homes are clustered within lives (up to `{ol['max_homes_in_single_life']}` of `{ol['k_homes']}` OL homes occur in seed `{ol['max_homes_seed']}`), and `B1(i-OL)` and `B1(i-CL-all)` share `{len(ol['shared_seed_home_pairs_with_cl_all'])}` `(seed, home)` pairs (`{', '.join(f'{s}/{h}' for s, h in ol['shared_seed_home_pairs_with_cl_all'])}`), so they are not independent replications and must not be pooled into `k = {ol['k_homes'] + cl_all['k_prime_homes']}`.",
        f"  - *Physical interpretation note:* Because `unit0_phasor` has instantaneous modulus $r_\\text{{home}}$ matching `power_ceiling` whenever $w_0 \\ne 0$, `unit0 / power` can differ from `1` only via the slow bell's response to phase motion. `B1(i)` therefore confirms designed physical behavior and slow-bell phase insensitivity (`>= {cl_all['min_across_ol_and_cl_all']:.4f}`); the primary empirical tests of downstream organism integrity are `B2`–`B4`, `S8`, and the read-hygiene safety check.",
        f"- **`B1(i-CL-ctx)` — Live closed-loop `pos==0` band context homes (`m = {cl_ctx['m_homes']}`, defect guard PASSED, confirmatory claim WITHHELD):**",
        "  - *Exact code definitions (`analyze_partb.py` lines 653–664, 712–726, `H9`):* `slow_mean` is `org.substrate.amp_mean.reshape(nb, R)[-1][h]` (end-of-life running mean amplitude `amp_mean` of the slowest bank for register `h`); `nonband_ctx_slow_median` is the median of `slow_mean` over carved non-band `pos==0` context homes in that life; `read_share` is the mean squared bank reading energy `(train_rd ** 2).reshape(N, nb, R).sum(axis=1)` over training target trials matching `modal_pos0_cue`; `slow_rel = slow_mean / nonband_ctx_slow_median` and `read_rel = read_share / nonband_ctx_read_median`. (`pos==0` win counts below are post-results descriptive extracts via `extract_external_evidence.py`.)",
    ]
    for r in cl_ctx["rows"]:
        lines.append(
            f"  - `seed {r['seed']}`, `home {r['home']}` (`modal_pos0_cue = {r['modal_pos0_cue']}`, `pos==0` wins = `{r['pos0_wins']}` `>= 16`, `abs(δ − π) = {r['near_pi']:.6f} rad`): "
            f"`slow_rel = {r['slow_rel']:.4f}` (`{r['slow_mean']:.4f} / {r['nonband_ctx_slow_med']:.4f}`), `read_rel = {r['read_rel']:.4f}`."
        )
    lines.extend([
        f"  - **Defect guard vs. claim scope:** Passed as a defect guard (`0/{cl_ctx['m_homes']}` failures), but because `m = {cl_ctx['m_homes']} < {cl_ctx['prereg_claim_threshold_m']}`, live closed-loop context rescue is **withheld** as a confirmatory claim and reported descriptively only.",
        f"- **`B1(ii)` (Descriptive `T2` diagnostic) — Live $r_0 = |w_0|$ telemetry (`{r0['n_lives']}` candidate lives, `{r0['total_lit_rows_life']:,}` life lit rows; `{r0['band_n_homes']}` band homes, `{r0['band_total_lit_rows']:,}` band lit rows):**",
        f"  - Life-level (from locked `analyze_partb.py`): `r0_p05` spans `{r0['life_r0_p05_range'][0]:.5f}`–`{r0['life_r0_p05_range'][1]:.5f}`, `r0_min` spans `{r0['life_r0_min_range'][0]:.5f}`–`{r0['life_r0_min_range'][1]:.5f}`, and no lit row had `r0 < 0.25` (`frac_lt_025 = 0.000000` on all `{r0['n_lives']}` lives).",
        f"  - Band-home level *(post-results descriptive extract computed outside the lock via `extract_external_evidence.py`; full table in §4.2)*: `r0_p05` spans `{r0['band_r0_p05_range'][0]:.5f}`–`{r0['band_r0_p05_range'][1]:.5f}`, `r0_min` spans `{r0['band_r0_min_range'][0]:.5f}`–`{r0['band_r0_min_range'][1]:.5f}`, and no band-home lit row had `r0 < 0.25` (`frac_lt_025 = 0.000000` on all `{r0['band_n_homes']}/{r0['band_n_homes']}` band homes).",
        f"- **`B1(iii) / S8` (Defect guard) — Non-band `pos==0` context slow-bell scale guard:**",
        f"  - Pooled definition (`analyze_partb.py` line 1267): `abs(median(u0_per_life_medians) / median(mono_per_life_medians) - 1)` = `abs({s8['pooled_unit0_median']:.4f} / {s8['pooled_mono_median']:.4f} - 1)` = **`{100.0 * s8['pooled_abs_rel_diff']:.2f}%`** (bar `<= 10%`). *(Post-results descriptive extracts via `extract_external_evidence.py`: signed pooled median-of-medians `{100.0 * s8['pooled_signed_rel_diff']:+.2f}%`; pooling all raw non-band context homes directly gives `{100.0 * s8['pooled_all_homes_signed_rel_diff']:+.2f}%`.)*",
        f"  - Per-life `abs(rel diff)` (locked analyzer) spans `{100.0 * s8_min_abs:.2f}%`–`{100.0 * s8_max_abs:.2f}%` (**`0 / {c1_n}`** exceeding `20%`); post-results signed per-life values span `{100.0 * min(r['signed_rel_diff'] for r in s8['per_life']):+.2f}%` to `{100.0 * max(r['signed_rel_diff'] for r in s8['per_life']):+.2f}%` (mixed signs explain why the pooled median difference is smaller than typical per-life magnitudes).",
        "",
        "### 3.2 Confirmatory Paired Endpoint Summary (`B2`, `B3`, `B4`)",
        "",
        "| Endpoint | Prereg Role | `n` | Margin `m` | Mean `Δ` (`unit0 - mono`) | SD `Δ` | 95% t-CI | Exact Sign-Flip `p_ni_1s` | Exact Sign-Flip `p_inf_1s` | Non-prereg Exact Wilcoxon `p_ni_1s` | Outcome |",
        "|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|",
    ])

    ep_rows = [
        ("**`B2` `eval.target`**", "Primary NI", "B2_eval_target", False, "**PASS NI**"),
        ("**`B3` `share_no_filler_lit`**", "Primary NI", "B3_share_no_filler_lit", False, "**PASS NI**"),
        ("`B3` `-share_other_lit_at_end`", "Safety-only (`R3`/`T1`)", "B3_neg_share_other_end_safety", True, "No inferiority detected (safety-only)"),
        ("`B3` `share_certified`", "Safety-only (`R3`/`T1`)", "B3_share_certified_safety", True, "No inferiority detected (safety-only)"),
        ("**`B4` Gate `train_success_B`**", "Primary NI", "B4_gate_train_success_B", False, f"**PASS NI** (`{c2_n}/{c2_n}` R1–R5)"),
        ("**`B4` Gate `-leak_eval`**", "Primary NI", "B4_gate_neg_leak_eval", False, "**PASS NI** (`0` discordant)"),
    ]
    for label, role, key, is_safety, outcome in ep_rows:
        s = st[key]
        ci_str = f"`[{s['ci95_lo']:+.6f}, {s['ci95_hi']:+.6f}]`" + (" *(degenerate, ceiling)*" if s["ci_degenerate"] else "")
        if is_safety:
            p_ni_cell = "n/a (safety-only)"
            w_cell = "n/a (safety-only)"
        else:
            p_ni_cell = f"`{s['p_ni_exact_frac']}` (`{s['p_ni_1s']:.6f}`)"
            w_cell = f"`{s['wilcoxon_nonprereg_exact_frac']}` (`{s['wilcoxon_nonprereg_p_ni_1s']:.6f}`)"
        p_inf_cell = f"`{s['p_inf_exact_frac']}` (`{s['p_inf_1s']:.6f}`)"
        lines.append(
            f"| {label} | {role} | {s['n']} | `{s['margin']:.3f}` | `{s['mean_delta']:+.6f}` | `{s['sd_delta']:.6f}` | "
            f"{ci_str} | {p_ni_cell} | {p_inf_cell} | {w_cell} | {outcome} |"
        )

    lines.extend([
        "",
        f"> **Preregistered `T1` Read-Hygiene Statement (verbatim):** {T1_VERBATIM}",
        "",
        f"**Read-hygiene descriptive context (`H2`/`H3`):** Archived `A32l` monopole reference ranges are `share_other_lit_at_end ∈ [{arch['share_other_lit_at_end_A32l'][0]:.5f}, {arch['share_other_lit_at_end_A32l'][1]:.5f}]` and `share_certified ∈ [{arch['share_certified_A32l'][0]:.5f}, {arch['share_certified_A32l'][1]:.5f}]`. While all `{c1_n}` concurrent `monopole` lives fell inside the archived `share_other_lit_at_end` range, one `unit0_phasor` life — **seed `{out_adv['seed']}`** — both exceeded the archived monopole maximum (`unit0_other_end = {out_adv['unit0_other_end']:.4f} > {arch['share_other_lit_at_end_A32l'][1]:.4f}`) and deteriorated beyond the `-10 pp` safety margin (`Δ = {out_adv['delta_neg_other_end']:+.4f}`). Across all `{c1_n}` seeds, safety-test `p_inf = {st['B3_neg_share_other_end_safety']['p_inf_exact_frac']}` (`{st['B3_neg_share_other_end_safety']['p_inf_1s']:.6f}`); the remaining `{c1_n - 1}` seeds had `Δ ∈ [{rem7_lo:+.4f}, {rem7_hi:+.4f}]`.{fav_note}",
        "",
        "---",
        "",
        "## 4. Per-Home Physical & Band-Level `r0` Tables (`B1(i-OL)`, `B1(i-CL-all)`, `B1(ii)`)",
        "",
        f"### 4.1 `B1(i-OL)` Open-Loop Swap on Monopole-Trained Bodies (`k = {ol['k_homes']}`)",
        "",
        "| Seed | Home | Role | `abs(δ − π)` (rad) | `power_ceiling` | `monopole` | `mono / power` | `unit0_phasor` | `unit0 / power` |",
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
        f"### 4.2 `B1(i-CL-all)` Isolated Probes & Post-Results Band-Level `B1(ii)` `r0` (`k' = {cl_all['k_prime_homes']}`)",
        "",
        "*(Band `r0` columns below are post-results descriptive extracts computed outside the locked analyzer via `extract_external_evidence.py` from hashed `.r0.npz` files.)*",
        "",
        "| Seed | Home | Role | `abs(δ − π)` (rad) | `power_ceiling` | `unit0_phasor` | `unit0 / power` | Band `r0` `n_lit` | Band `r0_p05` | Band `r0_min` | Band `frac<0.25` |",
        "|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for r_cl, r_r0 in zip(ex["cl_all_rows"], r0["per_band_home"]):
        lines.append(
            f"| `{r_cl['seed']}` | `{r_cl['home']}` | `{r_cl['role']}` | `{r_cl['near_pi']:.6f}` | `{r_cl['power_ceiling_slow_abs']:.4f}` | "
            f"`{r_cl['unit0_phasor_slow_abs']:.4f}` | **`{r_cl['unit0_phasor_over_power_rel']:.4f}`** | "
            f"`{r_r0['r0_n_lit']}` | `{r_r0['r0_p05']:.5f}` | `{r_r0['r0_min']:.5f}` | `{r_r0['r0_frac_lt_025']:.6f}` |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 5. Per-Seed Confirmatory Tables",
        "",
        f"### 5.1 Cohort 1 Primary (`d = 32, P = 256`, seeds `2801–2808`, `n = {c1_n}`)",
        "",
        "| Seed | `eval` (mono / unit0 / `Δ`) | Nulls max | `no_filler` (m/u) | `c6/recalls` (m / u) | `other_end` (m / u / `-Δ`) | `certified` (m / u / `Δ`) | `S8` signed diff *(post-results)* | Life `r0_p05` / `r0_min` |",
        "|---:|---|---:|---|---|---|---:|---:|---|",
    ])
    r0_by_s = {int(x["seed"]): x for x in r0["per_life"]}
    s8_by_s = {int(x["seed"]): x for x in s8["per_life"]}
    for row in ex["cohort1_per_seed"]:
        s = row["seed"]
        max_null = max(row["mono_shuf"], row["unit0_shuf"], row["mono_froz"], row["unit0_froz"])
        r0s = r0_by_s[s]
        s8v = s8_by_s[s]["signed_rel_diff"]
        lines.append(
            f"| `{s}` | `{row['mono_eval']:.4f}` / `{row['unit0_eval']:.4f}` / `{row['delta_eval']:+.4f}` | "
            f"`{max_null:.4f}` | `{row['mono_no_filler']:.3f}` / `{row['unit0_no_filler']:.3f}` | "
            f"`{row['mono_c6_count']}/{row['mono_owner_recalls']}` / `{row['unit0_c6_count']}/{row['unit0_owner_recalls']}` | "
            f"`{row['mono_other_end']:.4f}` / `{row['unit0_other_end']:.4f}` / `{row['delta_neg_other_end']:+.4f}` | "
            f"`{row['mono_certified']:.4f}` / `{row['unit0_certified']:.4f}` / `{row['delta_certified']:+.4f}` | "
            f"`{100.0 * s8v:+.2f}%` | `{r0s['r0_p05']:.4f}` / `{r0s['r0_min']:.4f}` |"
        )

    lines.extend([
        "",
        f"### 5.2 Cohort 2 Fresh Gate (`FCXP0KSL`, `R = 64, W = 64`, `per_cue = 96, eval_reps = 24`, seeds `2601–2616`, `n = {c2_n}`)",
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
        "## 6. Non-Confirmatory Post-Lock / Pre-Cohort-1 Dev Check (`R13(b)` Seed `1303`, `d = 32, P = 256`)",
        "",
        f"After `LOCK_SHA = 12e1fb544` froze `R3` and `T1` (`{prov['git_commit_timestamps_utc']['12e1fb544']}`) and before launching Cohort 1 (`{prov['cohort1_utc_window'][0]}`), a single full-scale `unit0_phasor` development life on archived seed `1303` (`P = 256`, `{dev['inproc_elapsed_hours']:.2f}` summed in-process elapsed hours, UTC `{dev['manifest_utc_window'][0]}`–`{dev['manifest_utc_window'][1]}`; **strictly dev-only, excluded from all confirmatory statistics, carries no preregistered stop/go rule, and does NOT count toward the confirmatory `B1(i-CL-ctx)` `m >= {CL_CTX_CLAIM_MIN_M}` threshold**) was checked in an **unpaired cross-version comparison** (launched at `12e1fb544`, with `W2` HEAD at `{dev['runtime_git_head_end_of_run'][:9]}` by end of run, vs. archived `A32l_1303`):",
        f"- **Recall & physical diagnostics:** `eval.target = {dev['eval_unit0']:.4f}` vs `{dev['eval_monopole']:.4f}` (`Δ = {dev['eval_delta']:+.4f}`), `B1(i-CL-all)` ratio = `{dev['b1_cl_all_ratio']:.4f}` on its natural `{dev['band_home_near_pi_deg']:.2f}°` anti-phase context home (`home {dev['band_home_id']}`), live `B1(i-CL-ctx)` `slow_rel = {dev['b1_cl_ctx_slow_rel']:.4f}` / `read_rel = {dev['b1_cl_ctx_read_rel']:.4f}`, `r0_min = {dev['r0_min']:.4f}` across `{dev['r0_n_lit_rows']:,}` lit rows (`0` below `0.25`), and `S8` non-band slow median difference = `{100.0 * dev['s8_abs_rel_diff']:.2f}%`.",
        f"- **Full read-hygiene disclosure (`H4`, including adverse dev metric):** `share_no_filler_lit = {dev['read_cert_unit0']['share_no_filler_lit']:.4f}` vs `{dev['read_cert_monopole']['share_no_filler_lit']:.4f}` (`Δ = {dev['read_cert_deltas']['share_no_filler_lit']:+.4f}`), `share_other_lit_at_end = {dev['read_cert_unit0']['share_other_lit_at_end']:.4f}` vs `{dev['read_cert_monopole']['share_other_lit_at_end']:.4f}` (**adverse `-Δ = {dev['read_cert_deltas']['neg_share_other_lit_at_end']:+.4f}`, above the archived monopole max `{arch['share_other_lit_at_end_A32l'][1]:.4f}`**), `share_certified = {dev['read_cert_unit0']['share_certified']:.4f}` vs `{dev['read_cert_monopole']['share_certified']:.4f}` (`Δ = {dev['read_cert_deltas']['share_certified']:+.4f}`), and `owner_recalls = {dev['read_cert_unit0']['owner_recalls']}` vs `{dev['read_cert_monopole']['owner_recalls']}`.",
        "",
        "---",
        "",
        "## 7. Scope: What Is Shown, Guards/Diagnostics, and What Is Not Shown",
        "",
        "### 7.1 What IS Shown (Confirmatory Permitted Claims, Within Locked Scope)",
        f"1. **Physical anti-phase bell rescue (`B1(i-OL)` and `B1(i-CL-all)`):** In the standing Resonant Organism configuration (`write_keys=\"none\"`, `context_mode=\"gain\"`, `bank_source=\"slots\"`, `write_gate=\"bells\"`, `read_phase=False`, `KERNEL=\"exact\"`, `SPARSE=0`, `NOISE_THREAD=0`, no pacemaker), `unit0_phasor` showed no slow-bell collapse in `{ol['k_homes']}/{ol['k_homes']}` tested open-loop band homes on monopole-trained bodies (including all `{ol['monopole_collapsed_lt065']}` that collapsed under `monopole`; one-sided 95% Clopper-Pearson upper bound `{ol['clopper_pearson_95_onesided_home']:.4f}` by home, `{ol['clopper_pearson_95_onesided_life']:.4f}` by life) and in `{cl_all['k_prime_homes']}/{cl_all['k_prime_homes']}` tested isolated-probe band homes on candidate-trained bodies (`0/{cl_all['k_prime_homes']}` failures; one-sided 95% upper bound `{cl_all['clopper_pearson_95_onesided_home']:.4f}` by home, `{cl_all['clopper_pearson_95_onesided_life']:.4f}` by life).",
        f"2. **Non-inferiority on primary behavioral, filler-isolation, and Gate endpoints (`B2`, `B3`, `B4`):** 32-back sequence recall (`B2`, `m = {st['B2_eval_target']['margin']:.2f}`, `p_ni = {st['B2_eval_target']['p_ni_exact_frac']}`), filler isolation (`B3 share_no_filler_lit = 1.000` on all `{prov['cohort1_n_runs']}` Cohort 1 lives, `m = {st['B3_share_no_filler_lit']['margin']:.2f}`, `p_ni = {st['B3_share_no_filler_lit']['p_ni_exact_frac']}`), and Fresh Gate `FCXP0KSL` (`{c2_n}/{c2_n}` R1–R5 on both arms; `train_success_B` `p_ni = {st['B4_gate_train_success_B']['p_ni_exact_frac']}`, `-leak_eval` `p_ni = {st['B4_gate_neg_leak_eval']['p_ni_exact_frac']}` at `m = {st['B4_gate_train_success_B']['margin']:.2f}`) are non-inferior.",
        f"3. **Read-hygiene safety (`B3` safety-only):** {T1_VERBATIM}",
        "",
        "### 7.2 Guards and Descriptive Diagnostics (Non-Claim Checks)",
        f"1. **Scale guard (`B1(iii) / S8`, defect guard):** Non-band `pos==0` context slow-bell median differed from `monopole` by `{100.0 * s8['pooled_abs_rel_diff']:.2f}%` pooled (bar `<= 10%`; post-results signed `{100.0 * s8['pooled_signed_rel_diff']:+.2f}%`) and `{100.0 * s8_min_abs:.2f}%`–`{100.0 * s8_max_abs:.2f}%` per life (`0/{c1_n}` exceeding `20%`).",
        f"2. **Live `r0 = |w_0|` telemetry (`B1(ii)`, descriptive `T2` diagnostic):** Across `{r0['total_lit_rows_life']:,}` life-level lit rows (`{r0['n_lives']}` candidate lives) and `{r0['band_total_lit_rows']:,}` band-home lit rows (`{r0['band_n_homes']}` band homes, post-results extract), no lit row had `r0 < 0.25` (life-level minimum `{r0['life_r0_min_range'][0]:.4f}`; band-home minimum `{r0['band_r0_min_range'][0]:.4f}`).",
        f"3. **Live closed-loop `pos==0` band context guard (`B1(i-CL-ctx)`):** Defect guard passed (`0/{cl_ctx['m_homes']}` failures on {cl_ctx_pairs_str}); confirmatory claim withheld (`m = {cl_ctx['m_homes']} < {cl_ctx['prereg_claim_threshold_m']}`).",
        "",
        "### 7.3 What Is NOT Shown (Explicit Boundaries)",
        f"1. **Live closed-loop `pos==0` band context rescue (`B1(i-CL-ctx)`):** Only `m = {cl_ctx['m_homes']}` natural candidate `pos==0` band context homes occurred in the `{c1_n}` primary lives (`0/{cl_ctx['m_homes']}` failures), below the preregistered `m >= {cl_ctx['prereg_claim_threshold_m']}` threshold for a confirmatory closed-loop claim.",
        "2. **No superiority claim** on sequence recall, read-cert hygiene, or Gate behavior.",
        "3. **No separation of `unit0_phasor` complex phase from phase-discarding `power_ceiling`** (since `read_phase=False` in the standing configuration).",
        "4. **Does not extend outside locked scope:** excludes `write_keys=\"all\"`, `read_phase=True` / `phase_bells` / `phase_tick` / `gate_phase` / `bell_omega`, pacemaker (deferred to reserved seeds `2701–2708`), and fastmath/sparse kernels.",
        "5. **Does not claim that mute homes affect aggregate task behavior** (the test establishes physical rescue in tested homes plus behavioral non-inferiority).",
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
    with open(os.path.join(here, "manifest_sha256.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=2, sort_keys=True)
        f.write("\n")
    return out


def main() -> None:
    ex = verify_and_extract()
    audit_path = os.path.join(HERE, "audit_extract.json")
    with open(audit_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(ex, f, indent=2, sort_keys=True)
        f.write("\n")
    report_path = os.path.join(HERE, "REPORT.md")
    with open(report_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(render_report(ex))
    mf = write_manifest_sha256(HERE)
    print(f"GENERATED_OK verdict={ex['verdict']} files_hashed={mf['file_count']} optimize={sys.flags.optimize}")
    print(f"  REPORT.md sha256        = {sha256_file(report_path)}")
    print(f"  audit_extract.json sha  = {sha256_file(audit_path)}")
    print(f"  manifest_sha256.json    = {sha256_file(os.path.join(HERE, 'manifest_sha256.json'))}")


if __name__ == "__main__":
    main()
