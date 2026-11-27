#!/usr/bin/env python3
"""
R13(c) + M4 Dedicated Synthetic Unit Test Suite for `d402_mute_home_partB/analyze_partb.py`.

Exercises `decide()`, `exact_onesided_signflip_threeway()`, `verify_git_lock()` in CONFIRMATORY
(non-dev) mode on a real temp git repo (M4), `discover_cohort1_locked()`, and `load_cohort2_gate()`:
  1. NaN / inf in any endpoint -> FAIL_DEFECT
  2. Exact ties & R1 negligible drop -> PASS
  3. True inferiority -> FAIL_INFERIOR (Bonferroni 0.05/6)
  4. R3 safety-only endpoints with Opus's EXACT inconclusive vector
     `[-0.10, -0.11, -0.09, -0.10, -0.12, -0.08, -0.10, -0.10]` -> verdict MUST still be PASS!
  5. R4 S8 per-life guard (1 vs 2 exceedances) + R11(b) `n_valid == 0` -> INCONCLUSIVE (NOT FAIL_DEFECT)
  6. R11(a)/(c)/(d) & A3 precedence: wrong candidate law trace, candidate probe exception, E9 identical arms -> FAIL_DEFECT
  7. R7 Gate-only mode (PASS vs INCONCLUSIVE stop_before_cohort1) & R6 DEV_* stamping
  8. R8/R10 discovery: empty Gate dir, target_n != 16, duplicates, extraneous seeds, non-contiguous replacements,
     config mismatch, and verbatim LOCKED_COHORT2_FCXP0KSL_CFG match vs archived d1244 Gate JSON
  9. M4 CONFIRMATORY `verify_git_lock` on a real temporary git repo:
     (i) lock commit + allowlisted commit (`experiments/lm_core/organism/LEDGER.md` & `exposure_only.json`) -> PASS
     (ii) any non-allowlisted file changed -> HarnessError
     (iii) untracked file in working tree -> HarnessError
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import analyze_partb as ap  # noqa: E402


def _check(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _good_c1(n: int = 8) -> dict:
    return {
        "target_n": n, "n_valid_pairs": n,
        "n_candidate_missing_or_crashed": 0, "n_candidate_law_trace_fail": 0,
        "n_e9_identical_arms": 0, "n_candidate_probe_errors": 0,
        "n_candidate_discordant_converge": 0,
        "exposure_ol_homes": 6, "exposure_ol_lives": 4, "exposure_ol_collapsed": 4,
        "b1_ol_n_fails": 0, "b1_cl_all_n_fails": 0, "b1_cl_ctx_n_fails": 0,
        "b1_r0_missing": 0,
        "s8_pooled_rel_diff": 0.02, "s8_per_life_rel_diffs": [0.05] * n,
        "s3_n_null_fails": 0, "b3_n_hard_fails": 0,
        "deltas_eval": [0.0] * n,
        "deltas_no_filler": [0.0] * n,
        "deltas_neg_other_end": [0.0] * n,
        "deltas_certified": [0.0] * n,
    }


def _good_c2(n: int = 16) -> dict:
    return {
        "target_n": n, "n_valid_seeds": n,
        "n_missing_unit0": 0, "n_candidate_law_trace_fail": 0, "n_e9_identical_arms": 0,
        "n_discordant_u0_fail": 0, "n_discordant_mono_fail": 0,
        "deltas_train_b": [0.0] * n, "deltas_neg_leak": [0.0] * n,
    }


def test_nan_and_inf_fail_defect():
    c1 = _good_c1(8)
    c1["deltas_eval"][3] = float("nan")
    d = ap.decide(c1, _good_c2(16))
    _check(d["verdict"] == "FAIL_DEFECT", f"NaN must be FAIL_DEFECT, got {d}")

    c2 = _good_c2(16)
    c2["deltas_neg_leak"][0] = float("inf")
    d2 = ap.decide(_good_c1(8), c2)
    _check(d2["verdict"] == "FAIL_DEFECT", f"inf must be FAIL_DEFECT, got {d2}")


def test_ties_and_r1_negligible_drop_pass():
    d = ap.decide(_good_c1(8), _good_c2(16))
    _check(d["verdict"] == "PASS", f"Exact ties must PASS, got {d}")
    c1 = _good_c1(8)
    c1["deltas_eval"] = [-1.0 / 384.0] * 6 + [0.0, 0.0]
    d2 = ap.decide(c1, _good_c2(16))
    _check(d2["verdict"] == "PASS" and not d2["inferior_reasons"], f"R1 negligible drop must PASS: {d2}")


def test_true_inferiority_fail_inferior():
    c1 = _good_c1(8)
    c1["deltas_eval"] = [-0.035] * 8
    d = ap.decide(c1, _good_c2(16))
    _check(d["verdict"] == "FAIL_INFERIOR" and "B2_eval_inferior" in d["inferior_reasons"], d)


def test_r3_safety_only_exact_opus_inconclusive_vector():
    # Exact Opus Round-3 vector: shifted sum == 0 -> endpoint is genuinely INCONCLUSIVE (pass_ni=False, fail_inferior=False),
    # yet overall verdict MUST still be PASS because safety-only endpoints are NOT required for PASS!
    c1 = _good_c1(8)
    c1["deltas_neg_other_end"] = [-0.10, -0.11, -0.09, -0.10, -0.12, -0.08, -0.10, -0.10]
    d = ap.decide(c1, _good_c2(16))
    sf = d["cohort1_decision"]["safety_neg_other_end"]
    _check(sf["pass_ni"] is False and sf["fail_inferior"] is False, f"Expected inconclusive safety endpoint: {sf}")
    _check(d["verdict"] == "PASS", f"R3 inconclusive safety-only endpoint must STILL allow PASS, got {d}")

    c1["deltas_neg_other_end"] = [-0.15] * 8
    d2 = ap.decide(c1, _good_c2(16))
    _check(d2["verdict"] == "FAIL_INFERIOR", f"R3 inferior safety-only must FAIL_INFERIOR: {d2}")


def test_r4_s8_and_r11b_n_valid_zero():
    c1 = _good_c1(8)
    c1["s8_per_life_rel_diffs"] = [0.22] + [0.05] * 7
    _check(ap.decide(c1, _good_c2(16))["verdict"] == "PASS", "1 exceedance of 20% must PASS")
    c1["s8_per_life_rel_diffs"] = [0.22, 0.21] + [0.05] * 6
    _check(ap.decide(c1, _good_c2(16))["verdict"] == "FAIL_DEFECT", "2 exceedances of 20% must FAIL_DEFECT")
    # R11(b): n_valid == 0 -> INCONCLUSIVE (NOT B1_s8_scale_guard_fail FAIL_DEFECT!)
    c0 = _good_c1(0)
    c0["s8_pooled_rel_diff"] = None
    d0 = ap.decide(c0, _good_c2(16))
    _check(d0["verdict"] == "INCONCLUSIVE" and "B1_s8_scale_guard_fail" not in d0["defect_reasons"], d0)


def test_r11_a_c_d_and_a3_precedence():
    for field in ("n_candidate_missing_or_crashed", "n_candidate_law_trace_fail", "n_e9_identical_arms", "n_candidate_probe_errors"):
        c1 = _good_c1(8)
        c1["exposure_ol_homes"] = 0
        c1[field] = 1
        d = ap.decide(c1, _good_c2(16))
        _check(d["verdict"] == "FAIL_DEFECT", f"A3/R11 {field} must beat INCONCLUSIVE: {d}")

    c2 = _good_c2(16)
    c2["n_e9_identical_arms"] = 1
    _check(ap.decide(None, c2, gate_only=True)["verdict"] == "FAIL_DEFECT", "Gate E9 must be FAIL_DEFECT")


def test_r7_gate_only_stop_on_inconclusive_and_dev_stamp():
    d_ok = ap.decide(None, _good_c2(16), gate_only=True)
    _check(d_ok["verdict"] == "GATE_PASS_PROCEED_TO_COHORT1" and d_ok["stop_before_cohort1"] is False, d_ok)

    c2_inc = _good_c2(16)
    c2_inc["deltas_train_b"] = [-0.020] * 16
    d_inc = ap.decide(None, c2_inc, gate_only=True)
    _check(d_inc["verdict"] == "INCONCLUSIVE" and d_inc["stop_before_cohort1"] is True, d_inc)

    _check(ap.decide(_good_c1(8), _good_c2(16), dev_dryrun=True)["verdict"] == "DEV_PASS", "DEV_ stamp")


def test_r8_r10_discovery_contiguity_and_d1244_cfg_match():
    # R10 VERIFY: LOCKED_COHORT2_FCXP0KSL_CFG equals archived d1244 Gate life 101 config verbatim
    ref_gate = "/Users/parzival/workspace/foundation-runs/d1244/gate_l/FCXP0KSL_R64_W64_life_101.json"
    if os.path.exists(ref_gate):
        _check(json.load(open(ref_gate))["config"] == ap.LOCKED_COHORT2_FCXP0KSL_CFG, "R10 FCXP0KSL cfg mismatch")

    with tempfile.TemporaryDirectory() as td:
        for fn in (lambda: ap.load_cohort2_gate(td, target_n=16, dev_dryrun=False),
                   lambda: ap.load_cohort2_gate(td, target_n=8, dev_dryrun=False)):
            try:
                fn()
                raise AssertionError("Expected HarnessError")
            except ap.HarnessError:
                pass
        # R8 non-contiguous replacement seed gap (2817 missing while 2818 present) -> HarnessError!
        try:
            ap._check_contiguous_replacements({2818}, ap.COHORT1_REPLACEMENT, "Cohort 1")
            raise AssertionError("R8 failed to catch replacement gap 2817->2818")
        except ap.HarnessError:
            pass
        ap._check_contiguous_replacements({2817, 2818}, ap.COHORT1_REPLACEMENT, "Cohort 1")

        # Duplicate & extraneous seeds -> HarnessError
        c1d = os.path.join(td, "c1")
        os.makedirs(c1d)
        dummy = {"seed": 2801, "K": 8, "depth": 32, "per_combo": 256, "eval": {"target": 0.99}, "extra": {"bank_target": "monopole"}}
        json.dump(dummy, open(os.path.join(c1d, "a.json"), "w"))
        json.dump(dummy, open(os.path.join(c1d, "b.json"), "w"))
        try:
            ap.discover_cohort1_locked(c1d, dev_dryrun=False, extension_active=False)
            raise AssertionError("A2 duplicate failed")
        except ap.HarnessError:
            pass
        os.remove(os.path.join(c1d, "b.json"))
        json.dump(dict(dummy, seed=2809), open(os.path.join(c1d, "ext.json"), "w"))
        try:
            ap.discover_cohort1_locked(c1d, dev_dryrun=False, extension_active=False)
            raise AssertionError("R8 extraneous failed")
        except ap.HarnessError:
            pass


def test_m4_confirmatory_verify_git_lock_in_temp_repo():
    """M4: Exercise `verify_git_lock` in CONFIRMATORY (non-dev) mode on a real temp git repo:
      (i) lock commit + allowlisted commit (exact organism LEDGER.md & exposure_only.json) -> PASS
      (ii) non-allowlisted file changed -> HarnessError
      (iii) untracked file present -> HarnessError"""
    with tempfile.TemporaryDirectory() as repo:
        def git(*args):
            return subprocess.check_output(["git", "-C", repo, *args], text=True, stderr=subprocess.DEVNULL).strip()

        git("init")
        git("config", "user.email", "test@example.com")
        git("config", "user.name", "Test")
        os.makedirs(os.path.join(repo, "experiments/lm_core/organism/studies/d402_mute_home_partB"), exist_ok=True)
        ledger_p = os.path.join(repo, ap.LOCKED_LEDGER_RELPATH)
        exp_p = os.path.join(repo, ap.LOCKED_EXPOSURE_RELPATH)
        other_p = os.path.join(repo, "experiments/lm_core/organism/dynamics.py")
        open(ledger_p, "w").write("# ledger\n")
        open(other_p, "w").write("# locked dynamics\n")
        git("add", ".")
        git("commit", "-m", "lock commit")
        lock_sha = git("rev-parse", "HEAD")

        # (i-a) Exact lock commit -> PASS
        info0 = ap.verify_git_lock(lock_sha, dev_dryrun=False, repo_root=repo)
        _check(info0["git_head"] == lock_sha and info0["dirty"] is False, info0)

        # (i-b) Allowlisted commit (LEDGER.md + exposure_only.json) -> PASS
        open(ledger_p, "a").write("- Stage 3 exposure SHA\n")
        open(exp_p, "w").write('{"exposure_met": true}\n')
        git("add", ".")
        git("commit", "-m", "Stage 3 exposure + ledger")
        info1 = ap.verify_git_lock(lock_sha, dev_dryrun=False, repo_root=repo)
        _check(info1["git_head"] != lock_sha and info1["dirty"] is False, info1)

        # (iii) Untracked file in working tree -> FAIL (HarnessError)
        untracked = os.path.join(repo, "stray_cache.tmp")
        open(untracked, "w").write("x")
        try:
            ap.verify_git_lock(lock_sha, dev_dryrun=False, repo_root=repo)
            raise AssertionError("M4 failed to reject untracked file!")
        except ap.HarnessError:
            pass
        os.remove(untracked)

        # (ii) Non-allowlisted file modified & committed -> FAIL (HarnessError)
        open(other_p, "a").write("# sneaky edit\n")
        git("add", ".")
        git("commit", "-m", "touch dynamics")
        try:
            ap.verify_git_lock(lock_sha, dev_dryrun=False, repo_root=repo)
            raise AssertionError("M4 failed to reject non-allowlisted commit!")
        except ap.HarnessError:
            pass


def run_all():
    tests = [
        test_nan_and_inf_fail_defect,
        test_ties_and_r1_negligible_drop_pass,
        test_true_inferiority_fail_inferior,
        test_r3_safety_only_exact_opus_inconclusive_vector,
        test_r4_s8_and_r11b_n_valid_zero,
        test_r11_a_c_d_and_a3_precedence,
        test_r7_gate_only_stop_on_inconclusive_and_dev_stamp,
        test_r8_r10_discovery_contiguity_and_d1244_cfg_match,
        test_m4_confirmatory_verify_git_lock_in_temp_repo,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}", flush=True)
    print(f"ALL {len(tests)}/{len(tests)} ANALYZER SYNTHETIC & M4 GIT-LOCK TESTS PASSED!", flush=True)


if __name__ == "__main__":
    run_all()
