#!/usr/bin/env python3
"""
Frozen Confirmatory Analysis Script for Mute-Home Part B (`unit0_phasor` vs `monopole`).

Staged inside `experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py`
to be committed in the single lock commit alongside `PREREG_LOCK.json`, `run_partb_launcher.py`,
`run_joint_oc.py`, and `joint_oc_decide.json`.

Implements ALL Opus 5.5 Round-1, Round-2, & Round-3 requirements (`A1-A8`, `R1-R14`, `N1-N8`, `M1-M4`, `T1-T4`):
  - M4 + R9 + N5: Sets `sys.dont_write_bytecode = True`, pops ALL inherited
    `ORGANISM_*`/`PROBE_*`/`HISTORY_*`/`NUMBA_*`/`PYTHONOPTIMIZE` by prefix, and assigns
    exact locked env + study-private exact-only `NUMBA_CACHE_DIR` outside repo BEFORE any imports.
  - Pure `decide(...)` shared verbatim with committed `run_joint_oc.py` (M3/R5).
  - R1: Standard three-way rule (PASS: `p_ni <= 0.05`; FAIL_INFERIOR: `p_inf <= 0.05 / 6`
    Bonferroni across all `k=6` NI+safety endpoints; INCONCLUSIVE otherwise).
  - R2/R3/T1: No zero-tolerance per-life `c6`/`certified` caps; `share_no_filler_lit` (`m=0.02`)
    is B3 NI endpoint; `share_other_lit_at_end` (`m=0.10`) & `share_certified` (`m=0.10`) are
    safety-only endpoints reported with point estimates and 95% CIs.
  - R4/M2/T2: S8 fails only if pooled > 10% OR >= 2 lives exceed 20% (with `n_valid == 0` -> INCONCLUSIVE);
    B1(ii) is descriptive (implied by CL-all); Gate zero-tolerance discordance locked by M2
    (all 12 R1-R5 sub-conditions across 24 reference Gate lives clear thresholds by >= 4.23 SD).
  - R6/M4: Descendant-commit git lock with exact allowlist
    `{"experiments/lm_core/organism/LEDGER.md", "experiments/lm_core/organism/studies/d402_mute_home_partB/exposure_only.json"}`
    (no `extra_allowlist` override; locked `--exposure-json` path enforced; dev verdicts stamped `DEV_*`).
  - R7/R8/R10/R11/T3: Closed analyst choices (`--gate-discordance-mode` locked, `--extension-active`
    allowed only if committed exposure JSON at HEAD shows `exposure_met == False` and `target_n == 8`),
    contiguous replacement seeds, `manifest.jsonl` cross-check, `git_head`/`git_commit` descendant check,
    literal `96`/`24` Gate checks, candidate wrong law trace / probe exception / E9 identical arms -> `FAIL_DEFECT`,
    monopole missing/invalid cert/non-finite S8 median -> `BASELINE_INVALID` (replace seed),
    non-finite fingerprint values serialized as `None`.
  - C4: Zero runtime `assert` statements; safe under `python3 -O`.
"""
from __future__ import annotations

import os
import sys

# M4 + R9 + N5: Prevent any repo __pycache__ / .nbi/.nbc writes and sanitize inherited env BEFORE imports!
sys.dont_write_bytecode = True
for _k in list(os.environ.keys()):
    if _k.startswith(("ORGANISM_", "PROBE_", "HISTORY_", "NUMBA_")) or _k == "PYTHONOPTIMIZE":
        os.environ.pop(_k, None)

DEFAULT_NUMBA_CACHE = "/Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/.numba_cache_exact"
os.makedirs(DEFAULT_NUMBA_CACHE, exist_ok=True)
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["ORGANISM_KERNEL"] = "exact"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"
os.environ["PROBE_REQUIRE_EXACT_KERNEL"] = "1"
os.environ["ORGANISM_REQUIRE_EXACT_KERNEL"] = "1"
os.environ["HISTORY_VOCAB"] = "16"
os.environ["NUMBA_CACHE_DIR"] = DEFAULT_NUMBA_CACHE

import argparse  # noqa: E402
import collections  # noqa: E402
import copy  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import pickle  # noqa: E402
import subprocess  # noqa: E402

import numpy as np  # noqa: E402
from scipy import stats as sp_stats  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
EXP_ROOT = os.path.join(REPO_ROOT, "experiments")
if EXP_ROOT not in sys.path:
    sys.path.insert(0, EXP_ROOT)

from lm_core.organism import dynamics, gate  # noqa: E402

dynamics.enforce_exact_kernel_if_required()

# Locked constants
BAND_RAD = 0.0633
MUTE_RAD = 0.0316
MIN_PRES = 64
POS0_CTX_MIN_WINS = 16
SLOW_REL_BAR = 0.65
READ_REL_BAR = 0.65
R0_SAFETY_BAR = 0.25
ALPHA = 0.05
K_FAMILY_ENDPOINTS = 6
ALPHA_INF = ALPHA / K_FAMILY_ENDPOINTS
NULL_MAX_BAR = 0.35
BASELINE_CONVERGE_BAR = 0.85
CANDIDATE_CONVERGE_BAR = 0.85
MAX_COLUMN_BAR = 2.0001
ABS_GUARD_POOLED = 0.10
ABS_GUARD_PER_LIFE = 0.20
ABS_GUARD_MAX_EXCEEDING = 1

# Locked NI & Safety margins
MARGIN_B2_EVAL = 0.020
MARGIN_B3_NO_FILLER = 0.020
MARGIN_B3_OTHER_END = 0.100
MARGIN_B3_CERTIFIED = 0.100
MARGIN_B4_GATE_TB = 0.020
MARGIN_B4_GATE_LEAK = 0.020

# Locked Gate literal parameters (R10: never compare circularly to gate.PER_CUE / gate.EVAL_REPS)
LOCKED_GATE_PER_CUE = 96
LOCKED_GATE_EVAL_REPS = 24
LOCKED_GATE_DISCORDANCE_MODE = "zero_tolerance"

# Locked S4 exposure thresholds (N6: monopole-side trigger ONLY)
EXP_MIN_OL_HOMES = 4
EXP_MIN_OL_LIVES = 3
EXP_MIN_OL_COLLAPSED = 2

# Locked seed blocks
COHORT1_PRIMARY = [2801, 2802, 2803, 2804, 2805, 2806, 2807, 2808]
COHORT1_EXTENSION = [2809, 2810, 2811, 2812, 2813, 2814, 2815, 2816]
COHORT1_REPLACEMENT = [2817, 2818, 2819, 2820, 2821, 2822, 2823, 2824]
COHORT2_PRIMARY = list(range(2601, 2617))
COHORT2_REPLACEMENT = list(range(2617, 2625))

LOCKED_EXPOSURE_RELPATH = "experiments/lm_core/organism/studies/d402_mute_home_partB/exposure_only.json"
LOCKED_LEDGER_RELPATH = "experiments/lm_core/organism/LEDGER.md"  # M4 verified via git ls-files '*LEDGER*'

LOCKED_COHORT1_EXTRA = {
    "context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit",
    "split_recency": "unit", "split_records": False, "split_inherit": False, "merge": False,
    "context_mode": "gain", "gain_split": "sibling", "gain_rule": "bar", "imprint": "recruited",
    "context_gain": 0.4, "context_leak": 0.7, "gain_dead": 0.4, "gain_up": 0.4, "fit_dead": 0.3,
    "failure_home": "gate", "row_rule": "delta", "gain_bar": 0.15, "gain_ramp": 0.15,
    "row_fail": "sure", "sibling_recency": True, "recruit_exclude": "marked", "born_open": True,
    "first_sure": True, "surprise_tau": 8.0, "recency_period": 6, "read_pool": 2.0,
    "read_floor": 3.0, "read_floor_source": "thermal", "read_value": "hard", "read_pool_prior": 0.0,
    "write_gate": "bells", "gate_sharpness": 4.0, "recency_break": "clip", "drift_step": "rate",
    "family_credit": "answer", "count_births": True, "adapt_clock": 1.0 / 3.0,
    "registers": 128, "bank": 768, "in_use_source": "trace",
    "answer_bound": 2.0, "answer_bound_form": "gain", "answer_bound_power": 2,
    "write_keys": "none",
}

LOCKED_COHORT2_FCXP0KSL_CFG = {
    "selection": "physical", "registers": 64, "width": 64, "gap": "decoupled",
    "gap_every_competition": True, "encoding_feedback": 0.0, "tuning": "hebbian",
    "familiarity": "race", "maturity": "trace", "write_target": "lit",
    "evidence": "physical", "protect": "chance", "failure_write": "directional",
    "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3,
    "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count",
    "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
    "bank": 384, "bank_source": "slots", "context_weight": 5.0,
    "context_split_bar": -0.3, "context_consistency": 0.0,
    "context_learning": "eligibility", "context_depression": 0.5,
    "evidence_address": "lit", "split_recency": "unit", "split_records": False,
    "split_inherit": False, "merge": False, "context_mode": "gain",
    "gain_split": "sibling", "gain_rule": "bar", "imprint": "recruited",
    "context_gain": 0.4, "context_leak": 0.7, "gain_dead": 0.4, "gain_up": 0.4,
    "fit_dead": 0.3, "failure_home": "gate", "row_rule": "delta",
    "gain_bar": 0.15, "gain_ramp": 0.15, "row_fail": "sure",
    "sibling_recency": True, "recruit_exclude": "marked", "born_open": True,
    "first_sure": True, "surprise_tau": 8.0, "recency_period": 6,
    "read_pool": 2.0, "read_floor": 3.0, "read_floor_source": "thermal",
    "read_value": "hard", "read_pool_prior": 0.0, "write_gate": "bells",
    "gate_sharpness": 4.0, "recency_break": "clip", "drift_step": "rate",
    "family_credit": "answer", "adapt_clock": 1.0 / 3.0, "count_births": True,
    "in_use_source": "trace", "answer_bound": 2.0, "answer_bound_form": "gain",
    "answer_bound_power": 2, "write_keys": "none",
}

LOCKED_REPO_FILES = [
    "experiments/lm_core/organism/dynamics.py",
    "experiments/lm_core/organism/substrate.py",
    "experiments/lm_core/organism/organism.py",
    "experiments/lm_core/organism/gate.py",
    "experiments/lm_core/organism/run_experiments.py",
    "experiments/lm_core/organism/studies/d1213_law/run_probe.py",
    "experiments/lm_core/organism/studies/d1215_homeostasis/read_cert.py",
    "experiments/lm_core/organism/studies/d402_mute_home_partB/analyze_partb.py",
    "experiments/lm_core/organism/studies/d402_mute_home_partB/run_partb_launcher.py",
    "experiments/lm_core/organism/studies/d402_mute_home_partB/run_joint_oc.py",
    "experiments/lm_core/organism/studies/d402_mute_home_partB/PREREG_LOCK.json",
]

DESCENDANT_ALLOWLIST = frozenset({
    LOCKED_LEDGER_RELPATH,
    LOCKED_EXPOSURE_RELPATH,
})


class HarnessError(RuntimeError):
    """R11: Configuration, provenance, environment, manifest, or git-lock mismatch (exit code 2)."""


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_commit_is_allowlisted_descendant(
    commit_sha: str, lock_commit: str, *, repo_root: str = REPO_ROOT
) -> None:
    """R6/R10: Verify `commit_sha` equals `lock_commit` OR is a descendant whose diff from
    `lock_commit` touches ONLY `DESCENDANT_ALLOWLIST` and leaves all `LOCKED_REPO_FILES` identical."""
    if not commit_sha:
        raise HarnessError("R10: missing recorded git commit SHA")
    anc = subprocess.run(["git", "-C", repo_root, "merge-base", "--is-ancestor", lock_commit, commit_sha])
    if anc.returncode != 0:
        raise HarnessError(f"R6/R10: lock commit {lock_commit!r} is NOT an ancestor of {commit_sha!r}")
    changed = [
        ln.strip() for ln in subprocess.check_output(
            ["git", "-C", repo_root, "diff", "--name-only", lock_commit, commit_sha], text=True
        ).splitlines() if ln.strip()
    ]
    disallowed = [f for f in changed if f not in DESCENDANT_ALLOWLIST]
    if disallowed:
        raise HarnessError(f"R6/R10: commits between {lock_commit} and {commit_sha} touched non-allowlisted files: {disallowed}")
    existing_locked = [f for f in LOCKED_REPO_FILES if os.path.exists(os.path.join(repo_root, f))]
    if existing_locked:
        dq = subprocess.run(["git", "-C", repo_root, "diff", "--quiet", lock_commit, commit_sha, "--"] + existing_locked)
        if dq.returncode != 0:
            raise HarnessError("R6/R10: locked code/analyzer/launcher/prereg changed since lock commit!")


def verify_git_lock(lock_commit: str | None, *, dev_dryrun: bool, repo_root: str = REPO_ROOT) -> dict:
    """R6/M4 descendant-commit git lock (no extra_allowlist bypass!)."""
    head = subprocess.check_output(["git", "-C", repo_root, "rev-parse", "HEAD"], text=True).strip()
    dirty = subprocess.check_output(["git", "-C", repo_root, "status", "--porcelain"], text=True).strip()
    if not dev_dryrun:
        if not lock_commit:
            raise HarnessError("R6: --lock-commit is required for confirmatory analysis (or pass --dev-dryrun)")
        if dirty:
            raise HarnessError(f"R6: repository {repo_root} has uncommitted or untracked changes:\n{dirty}")
        verify_commit_is_allowlisted_descendant(head, lock_commit, repo_root=repo_root)
    return {"repo_root": repo_root, "git_head": head, "lock_commit": lock_commit, "dirty": bool(dirty), "dev_dryrun": dev_dryrun}


_SIGN_MATRIX_CACHE: dict[int, np.ndarray] = {}


def _sign_matrix(n: int) -> np.ndarray:
    """Cached exact (2^n, n) matrix of all {-1, +1}^n sign vectors (exact enumeration, fast vectorized dot)."""
    mat = _SIGN_MATRIX_CACHE.get(n)
    if mat is None:
        idx = np.arange(1 << n, dtype=np.uint32)[:, None]
        bits = (idx >> np.arange(n, dtype=np.uint32)[None, :]) & 1
        mat = np.where(bits == 1, 1.0, -1.0).astype(np.float64)
        _SIGN_MATRIX_CACHE[n] = mat
    return mat


def exact_onesided_signflip_threeway(
    deltas: list[float], margin: float, *, alpha_ni: float = ALPHA, alpha_inf: float = ALPHA_INF
) -> dict:
    """R1 + A1 standard three-way exact one-sided sign-flip test:
      - Any NaN/inf -> `has_nonfinite=True`, `pass_ni=False`, `fail_inferior=True` (`FAIL_DEFECT`).
      - PASS NI: `p_ni = P_sign(sum s_i (d_i + m) >= sum (d_i + m)) <= alpha_ni`.
      - FAIL_INFERIOR: `p_inf = P_sign(sum s_i (-(d_i + m)) >= sum (-(d_i + m))) <= alpha_inf`.
      - INCONCLUSIVE otherwise (PASS and FAIL_INFERIOR are mutually exclusive)."""
    n = len(deltas)
    if n == 0:
        return {
            "n": 0, "has_nonfinite": False, "margin": margin,
            "p_ni_1s": 1.0, "p_inf_1s": 1.0, "alpha_ni": alpha_ni, "alpha_inf": alpha_inf,
            "pass_ni": False, "fail_inferior": False, "mean_delta": None, "sd_delta": None,
            "ci95_lo": None, "ci95_hi": None,
        }
    d = np.asarray(deltas, dtype=np.float64)
    if not bool(np.all(np.isfinite(d))):
        return {
            "n": n, "has_nonfinite": True, "margin": margin,
            "deltas": [None if not math.isfinite(float(x)) else round(float(x), 6) for x in d.tolist()],
            "p_ni_1s": 1.0, "p_inf_1s": 0.0, "alpha_ni": alpha_ni, "alpha_inf": alpha_inf,
            "pass_ni": False, "fail_inferior": True, "mean_delta": None, "sd_delta": None,
            "ci95_lo": None, "ci95_hi": None,
        }
    if n > 20:
        raise ValueError(f"n={n} exceeds exact 2^n enumeration limit (20)")

    S = _sign_matrix(n)
    total = 1 << n

    def _signflip_p(vec: np.ndarray) -> float:
        obs = float(np.sum(vec))
        tol = 1e-12 * max(1.0, abs(obs), float(np.sum(np.abs(vec))))
        dots = S @ vec
        ge = int(np.count_nonzero(dots >= obs - tol))
        if ge < 1:
            raise RuntimeError(f"A1 invariant violated: sign-flip count ge={ge} < 1")
        return ge / total

    shifted = d + margin
    p_ni = _signflip_p(shifted)
    p_inf = _signflip_p(-shifted)
    mean_d = float(np.mean(d))
    sd_d = float(np.std(d, ddof=1)) if n >= 2 else float("nan")
    if n >= 2 and sd_d > 0.0:
        tcrit2 = float(sp_stats.t.ppf(0.975, df=n - 1))
        half = tcrit2 * sd_d / math.sqrt(n)
        ci_lo, ci_hi = mean_d - half, mean_d + half
    else:
        ci_lo, ci_hi = mean_d, mean_d
    return {
        "n": n,
        "has_nonfinite": False,
        "deltas": [round(float(x), 6) for x in d.tolist()],
        "mean_delta": round(mean_d, 6),
        "sd_delta": round(sd_d, 6) if math.isfinite(sd_d) else None,
        "ci95_lo": round(float(ci_lo), 6) if math.isfinite(ci_lo) else None,
        "ci95_hi": round(float(ci_hi), 6) if math.isfinite(ci_hi) else None,
        "margin": margin,
        "alpha_ni": alpha_ni,
        "alpha_inf": round(alpha_inf, 6),
        "p_ni_1s": round(float(p_ni), 6),
        "p_inf_1s": round(float(p_inf), 6),
        "min_achievable_p_1s": round(1.0 / (1 << n), 6),
        "pass_ni": bool(p_ni <= alpha_ni),
        "fail_inferior": bool(p_inf <= alpha_inf),
    }


def exact_onesided_mcnemar_p(n_u0_fail_mono_pass: int, n_mono_fail_u0_pass: int) -> float:
    b, c = int(n_u0_fail_mono_pass), int(n_mono_fail_u0_pass)
    tot = b + c
    if tot == 0:
        return 1.0
    return float(sp_stats.binomtest(b, tot, 0.5, alternative="greater").pvalue)


# =====================================================================================================================
# PURE DETERMINISTIC DECISION FUNCTION (R5/M3: shared verbatim by live analyzer AND committed run_joint_oc.py!)
# =====================================================================================================================
def decide(
    cohort1: dict | None = None,
    cohort2: dict | None = None,
    *,
    gate_only: bool = False,
    dev_dryrun: bool = False,
    gate_discordance_mode: str = LOCKED_GATE_DISCORDANCE_MODE,
    gate_discordance_min_b: int = 1,
) -> dict:
    """Pure, deterministic decision logic implementing Opus 5.5 R1-R5, R7, R11, M2, T2, T3."""
    defect_reasons: list[str] = []
    inferior_reasons: list[str] = []
    inconc_reasons: list[str] = []

    c2_out = None
    if cohort2 is not None:
        ni_tb = exact_onesided_signflip_threeway(cohort2["deltas_train_b"], MARGIN_B4_GATE_TB)
        ni_lk = exact_onesided_signflip_threeway(cohort2["deltas_neg_leak"], MARGIN_B4_GATE_LEAK)
        if cohort2.get("n_missing_unit0", 0) > 0:
            defect_reasons.append("B4_candidate_missing")
        if cohort2.get("n_candidate_law_trace_fail", 0) > 0:
            defect_reasons.append("B4_candidate_law_trace_mismatch")
        if cohort2.get("n_e9_identical_arms", 0) > 0:
            defect_reasons.append("B4_E9_identical_arms")
        if ni_tb["has_nonfinite"] or ni_lk["has_nonfinite"]:
            defect_reasons.append("B4_nonfinite")
        n_disc_u0 = int(cohort2.get("n_discordant_u0_fail", 0))
        n_disc_m = int(cohort2.get("n_discordant_mono_fail", 0))
        mcnemar_p = exact_onesided_mcnemar_p(n_disc_u0, n_disc_m)
        if gate_discordance_mode == "zero_tolerance":
            if n_disc_u0 >= gate_discordance_min_b:
                defect_reasons.append("B4_gate_discordant_failure")
        elif gate_discordance_mode == "mcnemar":
            if mcnemar_p <= ALPHA_INF:
                inferior_reasons.append("B4_gate_mcnemar_inferior")
        else:
            raise ValueError(f"Unknown gate_discordance_mode {gate_discordance_mode!r}")
        if ni_tb["fail_inferior"]:
            inferior_reasons.append("B4_train_success_B_inferior")
        if ni_lk["fail_inferior"]:
            inferior_reasons.append("B4_leak_eval_inferior")
        c2_n_ok = (cohort2["n_valid_seeds"] == cohort2["target_n"]
                   and ni_tb["n"] == cohort2["target_n"] and ni_lk["n"] == cohort2["target_n"])
        if not c2_n_ok:
            inconc_reasons.append("B4_insufficient_valid_seeds")
        if not ni_tb["pass_ni"]:
            inconc_reasons.append("B4_train_success_B_NI_unmet")
        if not ni_lk["pass_ni"]:
            inconc_reasons.append("B4_leak_eval_NI_unmet")
        c2_pass = bool(c2_n_ok and ni_tb["pass_ni"] and ni_lk["pass_ni"]
                       and not any(r.startswith("B4_") for r in defect_reasons + inferior_reasons))
        c2_out = {
            "pass": c2_pass,
            "ni_train_success_B": ni_tb,
            "ni_neg_leak_eval": ni_lk,
            "mcnemar_p_1s": round(mcnemar_p, 6),
            "gate_discordance_mode": gate_discordance_mode,
        }

    c1_out = None
    if (not gate_only) and (cohort1 is not None):
        target_n = int(cohort1["target_n"])
        n_valid = int(cohort1["n_valid_pairs"])
        if cohort1.get("n_candidate_missing_or_crashed", 0) > 0:
            defect_reasons.append("A2_candidate_missing_or_crashed")
        if cohort1.get("n_candidate_law_trace_fail", 0) > 0:
            defect_reasons.append("R11_candidate_law_trace_mismatch")
        if cohort1.get("n_e9_identical_arms", 0) > 0:
            defect_reasons.append("E9_identical_arms")
        if cohort1.get("n_candidate_probe_errors", 0) > 0:
            defect_reasons.append("R11_candidate_probe_exception")
        if cohort1.get("n_candidate_discordant_converge", 0) > 0:
            defect_reasons.append("S2_candidate_discordant_converge")
        if cohort1.get("s3_n_null_fails", 0) > 0:
            defect_reasons.append("S3_candidate_null_gt_035")
        if cohort1.get("b1_ol_n_fails", 0) > 0:
            defect_reasons.append("B1_ol_swap_fail")
        if cohort1.get("b1_cl_all_n_fails", 0) > 0:
            defect_reasons.append("B1_cl_all_fail")
        if cohort1.get("b1_cl_ctx_n_fails", 0) > 0:
            defect_reasons.append("B1_cl_ctx_fail")
        if cohort1.get("b1_r0_missing", 0) > 0:
            defect_reasons.append("B1_r0_missing_or_empty")
        # T2: B1(ii) is descriptive (implied by CL-all on the same homes) — reported, not an extra FAIL trigger!

        # R4 + R11(b) S8: When n_valid == 0, S8 does NOT trigger FAIL_DEFECT (n_valid != target_n yields INCONCLUSIVE!)
        pooled = cohort1.get("s8_pooled_rel_diff")
        per_life = cohort1.get("s8_per_life_rel_diffs") or []
        n_exceed_20 = sum(1 for x in per_life if (not math.isfinite(x)) or x > ABS_GUARD_PER_LIFE)
        if n_valid == 0:
            s8_ok = False
        else:
            s8_ok = bool(
                pooled is not None and math.isfinite(pooled) and pooled <= ABS_GUARD_POOLED
                and len(per_life) == n_valid and n_exceed_20 <= ABS_GUARD_MAX_EXCEEDING
            )
            if not s8_ok:
                defect_reasons.append("B1_s8_scale_guard_fail")

        if cohort1.get("b3_n_hard_fails", 0) > 0:
            defect_reasons.append("B3_cert_hard_fail")

        ni_eval = exact_onesided_signflip_threeway(cohort1["deltas_eval"], MARGIN_B2_EVAL)
        ni_nf = exact_onesided_signflip_threeway(cohort1["deltas_no_filler"], MARGIN_B3_NO_FILLER)
        sf_oe = exact_onesided_signflip_threeway(cohort1["deltas_neg_other_end"], MARGIN_B3_OTHER_END)
        sf_ct = exact_onesided_signflip_threeway(cohort1["deltas_certified"], MARGIN_B3_CERTIFIED)

        for tag, res in (("B2_eval", ni_eval), ("B3_no_filler", ni_nf), ("B3_other_end", sf_oe), ("B3_certified", sf_ct)):
            if res["has_nonfinite"]:
                defect_reasons.append(f"{tag}_nonfinite")
            elif res["fail_inferior"]:
                inferior_reasons.append(f"{tag}_inferior")

        exposure_met = bool(
            int(cohort1["exposure_ol_homes"]) >= EXP_MIN_OL_HOMES
            and int(cohort1["exposure_ol_lives"]) >= EXP_MIN_OL_LIVES
            and int(cohort1["exposure_ol_collapsed"]) >= EXP_MIN_OL_COLLAPSED
        )
        if not exposure_met:
            inconc_reasons.append("S4_exposure_unmet")
        if n_valid != target_n:
            inconc_reasons.append(f"R8_n_valid_{n_valid}_ne_{target_n}")
        if not ni_eval["pass_ni"]:
            inconc_reasons.append("B2_eval_NI_unmet")
        if not ni_nf["pass_ni"]:
            inconc_reasons.append("B3_no_filler_NI_unmet")

        c1_out = {
            "exposure_met": exposure_met,
            "s8_ok": s8_ok,
            "s8_n_exceed_20pct": n_exceed_20,
            "ni_eval": ni_eval,
            "ni_no_filler": ni_nf,
            "safety_neg_other_end": sf_oe,
            "safety_certified": sf_ct,
        }

    if defect_reasons:
        raw_verdict = "FAIL_DEFECT"
    elif inferior_reasons:
        raw_verdict = "FAIL_INFERIOR"
    elif inconc_reasons:
        raw_verdict = "INCONCLUSIVE"
    elif gate_only:
        raw_verdict = "GATE_PASS_PROCEED_TO_COHORT1"
    elif cohort2 is None:
        raw_verdict = "COHORT1_PASS_PENDING_COHORT2"
    else:
        raw_verdict = "PASS"

    verdict = f"DEV_{raw_verdict}" if dev_dryrun else raw_verdict
    stop_before_cohort1 = bool(gate_only and raw_verdict != "GATE_PASS_PROCEED_TO_COHORT1")
    return {
        "verdict": verdict,
        "raw_verdict": raw_verdict,
        "stop_before_cohort1": stop_before_cohort1,
        "defect_reasons": defect_reasons,
        "inferior_reasons": inferior_reasons,
        "inconclusive_reasons": inconc_reasons,
        "cohort1_decision": c1_out,
        "cohort2_decision": c2_out,
    }


# =====================================================================================================================
# MANIFEST, PROVENANCE, CONTIGUITY, AND PROBING HELPERS
# =====================================================================================================================
def _load_json_strict(path: str) -> dict:
    with open(path) as f:
        obj = json.load(f)
    if not isinstance(obj, dict):
        raise ValueError(f"Expected JSON object in {path}")
    return obj


def _check_contiguous_replacements(present_seeds: set[int], replacement_block: list[int], label: str) -> None:
    """R8: Require contiguous replacement seeds (no skipping gaps like 2817 absent while 2818 present)."""
    seen_gap = False
    for s in replacement_block:
        if s in present_seeds:
            if seen_gap:
                raise HarnessError(f"R8: non-contiguous {label} replacement seed {s} present after skipped earlier replacement seed!")
        else:
            seen_gap = True


def _verify_manifest_consistency(run_dir: str, used_files: list[str], cohort: str) -> None:
    """R8: Cross-check manifest.jsonl in confirmatory mode:
      (1) every `launch` event has either a corresponding file on disk or a logged `failed` event,
      (2) every file used in analysis has a `completed` event in manifest.jsonl."""
    mf_path = os.path.join(run_dir, "manifest.jsonl")
    if not os.path.exists(mf_path):
        raise HarnessError(f"R8: missing required manifest.jsonl in {run_dir}")
    launches, completed, failed = [], set(), set()
    with open(mf_path) as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            ev = json.loads(ln)
            if ev.get("cohort") != cohort:
                continue
            key = (ev.get("seed"), ev.get("arm"), ev.get("part"))
            et = ev.get("event")
            if et == "launch":
                launches.append((key, ev.get("out_json")))
            elif et == "completed":
                completed.add(key)
            elif et == "failed":
                failed.add(key)
    for key, out_p in launches:
        if out_p and (not os.path.exists(out_p)) and (key not in failed):
            raise HarnessError(f"R8 manifest mismatch: launched {key} ({out_p}) has neither file on disk nor failed event")
    used_basenames = {os.path.basename(p) for p in used_files}
    launched_paths_by_key = {os.path.basename(out_p): key for key, out_p in launches if out_p}
    for bn in used_basenames:
        key = launched_paths_by_key.get(bn)
        if key is None or key not in completed:
            raise HarnessError(f"R8 manifest mismatch: used file {bn} has no `completed` event in {mf_path}")


def _verify_c1_config_and_env(
    j: dict, expected_arm: str, lock_commit: str | None, *, dev_dryrun: bool
) -> tuple[bool, str | None]:
    """R9/R10/R11(a): Check config/env (HarnessError) separately from candidate law trace (FAIL_DEFECT!).
    Returns `(law_trace_ok, law_trace_err_msg)`."""
    ex = j.get("extra")
    if not isinstance(ex, dict):
        raise HarnessError(f"R10: run seed={j.get('seed')} missing dict 'extra'")
    bt = ex.get("bank_target", "monopole")
    if bt != expected_arm:
        raise HarnessError(f"R10: bank_target {bt!r} != expected {expected_arm!r}")
    if dev_dryrun:
        return True, None
    if (j.get("K"), j.get("depth"), j.get("per_combo")) != (8, 32, 256):
        raise HarnessError(f"R10: unexpected (K,depth,P)={(j.get('K'), j.get('depth'), j.get('per_combo'))}")
    ex_no_bt = {k: v for k, v in ex.items() if k != "bank_target"}
    if ex_no_bt != LOCKED_COHORT1_EXTRA:
        diffs = sorted(k for k in set(ex_no_bt) | set(LOCKED_COHORT1_EXTRA) if ex_no_bt.get(k) != LOCKED_COHORT1_EXTRA.get(k))
        raise HarnessError(f"R10: Cohort 1 extra differs from LOCKED_COHORT1_EXTRA on keys {diffs}")
    rr = j.get("runtime_record")
    if not isinstance(rr, dict):
        raise HarnessError(f"R10: missing required runtime_record in Cohort 1 run seed={j.get('seed')} arm={expected_arm}")
    if rr.get("resolved_kernel") != "exact" or rr.get("sparse") is not False or rr.get("noise_thread") is not False:
        raise HarnessError(f"R9/R10: invalid runtime kernel/sparse/noise_thread: {rr}")
    if str(rr.get("history_vocab")) != "16":
        raise HarnessError(f"R9/R10: history_vocab={rr.get('history_vocab')!r} != '16'")
    if lock_commit:
        verify_commit_is_allowlisted_descendant(rr.get("git_head", ""), lock_commit)
    exp_code = str(dynamics.resolve_bank_target(expected_arm))
    ltc = rr.get("law_trace_codes_incl_cert") or rr.get("law_trace_codes")
    if not isinstance(ltc, dict) or set(ltc.keys()) != {exp_code} or int(ltc.get(exp_code, 0)) <= 0:
        # R11(a): Wrong law trace on candidate arm -> FAIL_DEFECT (miswiring); on monopole -> HarnessError!
        if expected_arm == "unit0_phasor":
            return False, f"R11(a): candidate Cohort 1 law_trace_codes mismatch: {ltc!r} != {{{exp_code!r}: >0}}"
        raise HarnessError(f"R10: monopole Cohort 1 law_trace_codes mismatch: {ltc!r}")
    return True, None


def _verify_c1_pair_parity(jm: dict, ju: dict, seed: int) -> None:
    for k in ("seed", "K", "depth", "per_combo"):
        if jm.get(k) != ju.get(k):
            raise HarnessError(f"A2 config mismatch on seed {seed} field {k}: {jm.get(k)!r} vs {ju.get(k)!r}")
    ex_m = {k: v for k, v in (jm.get("extra") or {}).items() if k != "bank_target"}
    ex_u = {k: v for k, v in (ju.get("extra") or {}).items() if k != "bank_target"}
    if ex_m != ex_u:
        diffs = sorted(k for k in set(ex_m) | set(ex_u) if ex_m.get(k) != ex_u.get(k))
        raise HarnessError(f"A2 extra diff beyond bank_target on seed {seed}: {diffs}")
    if jm.get("noise_tag", 0) != ju.get("noise_tag", 0):
        raise HarnessError(f"A2 noise_tag mismatch on seed {seed}")


def extract_homes_from_life(run_json_path: str) -> dict:
    """Extract carved homes (>= MIN_PRES), |delta-pi|, R12/A6 pos==0 context role & modal pos==0 cue,
    live r0 p05/min/frac<0.25 (A7/T2), slow_rel, read_rel, and read_cert."""
    j = _load_json_strict(run_json_path)
    pkl_path = run_json_path[:-len(".json")] + ".final.pkl"
    trace_path = run_json_path + ".trace.npz"
    r0_path = run_json_path + ".r0.npz"
    cert_path = run_json_path + ".cert.json"

    for req in (pkl_path, trace_path):
        if not os.path.exists(req):
            raise RuntimeError(f"Missing required artifact: {req}")

    org = pickle.load(open(pkl_path, "rb"))
    if "bank_target" not in getattr(org.substrate, "__dict__", {}):
        raise RuntimeError(f"E5: {pkl_path} missing explicit substrate.bank_target")
    bt = org.substrate.bank_target
    expected_bt = (j.get("extra") or {}).get("bank_target", "monopole")
    if bt != expected_bt:
        raise RuntimeError(f"E2: {pkl_path} bank_target={bt!r} != extra={expected_bt!r}")

    tz = np.load(trace_path, allow_pickle=True)
    pres = np.asarray(tz["pres"])
    depth = int(j["depth"])
    K = int(j["K"])
    body = org.body
    R, W = body.registers, body.width

    pres_cnt = collections.Counter()
    pos0_cnt = collections.Counter()
    posd_cnt = collections.Counter()
    cue_cnt = collections.defaultdict(collections.Counter)
    pos0_cue_cnt = collections.defaultdict(collections.Counter)
    for row in pres:
        h, q, pos = int(row[3]), int(row[2]), int(row[1])
        pres_cnt[h] += 1
        cue_cnt[h][q] += 1
        if pos == 0:
            pos0_cnt[h] += 1
            pos0_cue_cnt[h][q] += 1
        elif pos == depth:
            posd_cnt[h] += 1

    nb = len(org.bank_rates)
    amp_mean = np.asarray(org.substrate.amp_mean, float).reshape(nb, R)
    slow_amp = amp_mean[-1]

    train_rd = np.asarray(tz["train_reading"], float)
    train_tgt = np.asarray(tz["train_tgt"])
    ctx_rd_energy = {}
    if train_rd.size and train_rd.shape[1] == nb * R:
        rd_sq = (train_rd ** 2).reshape(len(train_rd), nb, R).sum(axis=1)
        for c_id in range(K):
            mask = train_tgt[:, 1] == c_id
            if np.any(mask):
                ctx_rd_energy[c_id] = rd_sq[mask].mean(axis=0)
    if len(train_tgt) > 0 and not ctx_rd_energy:
        raise RuntimeError(f"R12: ctx_rd_energy empty despite {len(train_tgt)} train_tgt rows")

    r0_present = os.path.exists(r0_path)
    r0_n_total = 0
    r0_life_min = float("nan")
    r0_life_p05 = float("nan")
    r0_life_frac_lt_bar = float("nan")
    live_r0_by_home = {}
    if r0_present:
        r0_rows = np.asarray(np.load(r0_path)["r0_rows"], float)
        r0_n_total = int(r0_rows.shape[0]) if r0_rows.ndim == 2 else 0
        if r0_n_total > 0:
            all_r0 = r0_rows[:, 3] / np.maximum(r0_rows[:, 3] + r0_rows[:, 4], 1e-300)
            r0_life_min = float(np.min(all_r0))
            r0_life_p05 = float(np.percentile(all_r0, 5))
            r0_life_frac_lt_bar = float(np.mean(all_r0 < R0_SAFETY_BAR))
            by_h = collections.defaultdict(list)
            for row, rv in zip(r0_rows, all_r0):
                by_h[int(row[2])].append(float(rv))
            for h_id, vs in by_h.items():
                arr = np.asarray(vs, float)
                live_r0_by_home[h_id] = {
                    "mean": float(np.mean(arr)), "p05": float(np.percentile(arr, 5)),
                    "min": float(np.min(arr)), "frac_lt_025": float(np.mean(arr < R0_SAFETY_BAR)), "n": len(vs),
                }

    homes = []
    for h in range(R):
        cnt = pres_cnt.get(h, 0)
        if cnt < MIN_PRES:
            continue
        u0, u1 = body.register_units(h)[:2]
        k0, k1 = body.C[u0, :W], body.C[u1, :W]
        ip = complex(np.vdot(k0, k1))
        coh = abs(ip) / max(float(np.linalg.norm(k0) * np.linalg.norm(k1)), 1e-300)
        delta = math.atan2(ip.imag, ip.real)
        near_pi = abs(abs(delta) - math.pi)
        if pos0_cnt.get(h, 0) >= POS0_CTX_MIN_WINS:
            role = "context"
            modal_cue = pos0_cue_cnt[h].most_common(1)[0][0]
        elif posd_cnt.get(h, 0) >= POS0_CTX_MIN_WINS:
            role = "target"
            modal_cue = cue_cnt[h].most_common(1)[0][0]
        else:
            role = "filler"
            modal_cue = cue_cnt[h].most_common(1)[0][0]
        rd_val = float(ctx_rd_energy[modal_cue][h]) if (role == "context" and modal_cue in ctx_rd_energy) else float("nan")
        homes.append({
            "home": h, "pres_count": int(cnt), "pos0_wins": int(pos0_cnt.get(h, 0)),
            "role": role, "modal_cue": int(modal_cue), "coh": float(coh),
            "near_pi": float(near_pi), "in_band": bool(near_pi <= BAND_RAD),
            "slow_mean": float(slow_amp[h]), "read_share": rd_val, "live_r0": live_r0_by_home.get(h),
        })

    nb_ctx_slow = [hm["slow_mean"] for hm in homes if hm["role"] == "context" and not hm["in_band"]]
    nb_ctx_rd = [hm["read_share"] for hm in homes if hm["role"] == "context" and not hm["in_band"] and math.isfinite(hm["read_share"])]
    med_ctx_slow = float(np.median(nb_ctx_slow)) if nb_ctx_slow else float("nan")
    med_ctx_rd = float(np.median(nb_ctx_rd)) if nb_ctx_rd else float("nan")
    for hm in homes:
        hm["slow_rel"] = float(hm["slow_mean"] / med_ctx_slow) if (math.isfinite(med_ctx_slow) and med_ctx_slow > 0) else float("nan")
        hm["read_rel"] = float(hm["read_share"] / med_ctx_rd) if (math.isfinite(med_ctx_rd) and med_ctx_rd > 0 and math.isfinite(hm["read_share"])) else float("nan")

    cert = _load_json_strict(cert_path) if os.path.exists(cert_path) else None
    return {
        "run_json": run_json_path, "raw_json": j, "seed": int(j["seed"]),
        "depth": depth, "per_combo": int(j["per_combo"]), "bank_target": bt,
        "eval_target": float((j.get("eval") or {}).get("target", float("nan"))),
        "shuffled_target": float((j.get("shuffled") or {}).get("target", float("nan"))),
        "frozen_target": float((j.get("frozen") or {}).get("target", float("nan"))),
        "nonband_ctx_slow_median": med_ctx_slow,
        "r0_present": r0_present, "r0_n_total": r0_n_total,
        "r0_life_min": r0_life_min, "r0_life_p05": r0_life_p05, "r0_life_frac_lt_025": r0_life_frac_lt_bar,
        "homes": homes, "cert": cert, "bank_state": org.substrate.bank_state.copy(),
    }


def _probe_band_homes_isolated(run_json_path: str, homes: list[dict], modes: tuple[str, ...]) -> list[dict]:
    """Isolated probe on EVERY carved band home (all roles), setting write_gate=None,
    bank_resource=None, bank_open=None, zeroing bank_state & amp_mean, normalized against
    the SAME home's `power_ceiling` probe (`slow_abs(mode) / slow_abs(power_ceiling)`)."""
    for sub in ("d388_vocab", "d369_history", "d378_long"):
        p = os.path.join(EXP_ROOT, "lm_core", "organism", "studies", sub)
        if p not in sys.path:
            sys.path.insert(0, p)
    import history_world_vocab  # noqa: F401
    import history_world as hw

    j = _load_json_strict(run_json_path)
    seed, K, depth = int(j["seed"]), int(j["K"]), int(j["depth"])
    world, _ = hw.make_history_world(seed, K, depth, 2, width=64)
    org_base = pickle.load(open(run_json_path[:-len(".json")] + ".final.pkl", "rb"))
    band_homes = [hm for hm in homes if hm["in_band"]]
    if not band_homes:
        return []

    def probe_iso(h_idx: int, cue_idx: int, mode: str) -> float:
        ev = copy.deepcopy(org_base)
        ev.substrate.bank_target = mode
        ev.substrate._allow_legacy_bank_target = False
        ev.write_gate = None
        ev.substrate.bank_resource = None
        ev.substrate.bank_open = None
        ev.substrate.bank_state = np.zeros_like(ev.substrate.bank_state)
        if ev.substrate.amp_mean is not None:
            ev.substrate.amp_mean = np.zeros_like(ev.substrate.amp_mean)
        prng = np.random.default_rng([seed, 99106, cue_idx, h_idx])
        drng = np.random.default_rng([seed, 99206, cue_idx, h_idx])
        noisy, mask = world.present(cue_idx, prng, 1)
        ev.substrate.active_registers = np.array([h_idx], dtype=np.int64)
        tm = ev.timing
        cue2, mask2 = np.atleast_2d(noisy[0]), np.atleast_2d(mask[0])
        ev.substrate.mouth_hidden_scale = 0.0
        ev.substrate.run(tm.gap, rng=drng)
        ev.substrate.run(tm.race, cue2, mask2, rng=drng)
        ev.substrate.mouth_hidden_scale = 1.0
        ev.substrate.run(tm.recall, cue2, mask2, rng=drng)
        z_slow = complex(ev.substrate.bank_state[0].reshape(len(ev.bank_rates), ev.body.registers)[-1, h_idx])
        return abs(z_slow)

    out = []
    for hm in band_homes:
        h, q = hm["home"], hm["modal_cue"]
        pc_ref = probe_iso(h, q, "power_ceiling")
        rec = {
            "seed": seed, "home": h, "role": hm["role"], "near_pi": round(hm["near_pi"], 6),
            "power_ceiling_slow_abs": round(pc_ref, 6) if math.isfinite(pc_ref) else None,
        }
        for m in modes:
            v = probe_iso(h, q, m)
            rec[f"{m}_slow_abs"] = round(v, 6) if math.isfinite(v) else None
            rel = v / pc_ref if (math.isfinite(v) and math.isfinite(pc_ref) and pc_ref > 1e-12) else None
            rec[f"{m}_over_power_rel"] = round(rel, 6) if (rel is not None and math.isfinite(rel)) else None
        out.append(rec)
    return out


def _safe_gate_leak(life_rec: dict, seed: int, arm: str) -> float:
    routing = life_rec.get("routing")
    if not isinstance(routing, dict):
        raise HarnessError(f"N4 Gate seed={seed} arm={arm}: missing dict 'routing'")
    leak = routing.get("leak")
    if not isinstance(leak, dict) or not isinstance(leak.get("eval"), dict) or "leak" not in leak["eval"]:
        raise HarnessError(f"N4 Gate seed={seed} arm={arm}: malformed routing.leak.eval schema")
    return float(leak["eval"]["leak"])


def load_cohort2_gate(
    cohort2_dir: str, *, target_n: int = 16, lock_commit: str | None = None, dev_dryrun: bool = False
) -> dict:
    """A4 + R7 + R8 + R10 + R11(a/d) + N4: Load Cohort 2 Fresh Gate strictly in locked seed order."""
    if not os.path.isdir(cohort2_dir):
        raise HarnessError(f"R7: Cohort 2 directory does not exist: {cohort2_dir}")
    if (not dev_dryrun) and target_n != 16:
        raise HarnessError(f"R7: confirmatory mode refuses --cohort2-target-n={target_n} (must be 16)")

    locked_primary = ([101, 102, 103, 104] + COHORT2_PRIMARY) if dev_dryrun else COHORT2_PRIMARY
    locked_order = locked_primary + COHORT2_REPLACEMENT
    by_mode = collections.defaultdict(dict)
    paths_by_mode = collections.defaultdict(dict)
    u0_law_trace_fails = []
    n_files = 0
    for mode in ("monopole", "unit0_phasor", "power_ceiling"):
        mdir = os.path.join(cohort2_dir, mode)
        if not os.path.isdir(mdir):
            continue
        for fn in sorted(os.listdir(mdir)):
            if not fn.endswith(".json") or fn.endswith(".manifest.json"):
                continue
            n_files += 1
            p = os.path.join(mdir, fn)
            j = _load_json_strict(p)
            bt = j.get("bank_target") or (j.get("config") or {}).get("bank_target", "monopole")
            if bt != mode:
                raise HarnessError(f"A4 Cohort 2 law mismatch: {p} in {mode}/ declares bank_target={bt!r}")
            exp_code = str(dynamics.resolve_bank_target(mode))
            if not dev_dryrun:
                cfg = j.get("config")
                if not isinstance(cfg, dict):
                    raise HarnessError(f"R10: missing config in {p}")
                cfg_no_bt = {k: v for k, v in cfg.items() if k != "bank_target"}
                if cfg_no_bt != LOCKED_COHORT2_FCXP0KSL_CFG:
                    raise HarnessError(f"R10: Gate config mismatch vs LOCKED_COHORT2_FCXP0KSL_CFG in {p}")
                if j.get("per_cue") != LOCKED_GATE_PER_CUE or j.get("eval_reps") != LOCKED_GATE_EVAL_REPS:
                    raise HarnessError(f"R10: Gate per_cue/eval_reps != (96, 24) in {p}: {(j.get('per_cue'), j.get('eval_reps'))}")
                env_rec = j.get("partb_env") or {}
                if env_rec.get("ORGANISM_KERNEL") != "exact" or str(env_rec.get("ORGANISM_SPARSE")) != "0" or str(env_rec.get("ORGANISM_NOISE_THREAD")) != "0":
                    raise HarnessError(f"R9/R10: Gate env mismatch in {p}: {env_rec}")
                if lock_commit:
                    verify_commit_is_allowlisted_descendant(env_rec.get("git_commit", ""), lock_commit)
                ltc = j.get("law_trace_codes")
                ok_ltc = (
                    (isinstance(ltc, dict) and set(ltc.keys()) == {exp_code} and int(ltc[exp_code]) > 0)
                    or (isinstance(ltc, list) and ltc == [int(exp_code)])
                )
                if not ok_ltc:
                    if mode == "unit0_phasor":
                        u0_law_trace_fails.append({"file": p, "seed": j.get("seed"), "law_trace_codes": ltc})
                    else:
                        raise HarnessError(f"R10/A4: Gate {mode} law_trace_codes invalid in {p}: {ltc!r}")
            part = j.get("part") or ("life" if "_life_" in fn else "controls")
            seed = int(j["seed"])
            if seed not in locked_order:
                raise HarnessError(f"R7: unexpected non-locked Gate seed {seed} in {p}")
            if (part, seed) in by_mode[mode]:
                raise HarnessError(f"A4: duplicate Cohort 2 file for mode={mode}, part={part}, seed={seed}")
            by_mode[mode][(part, seed)] = j
            paths_by_mode[mode][(part, seed)] = p

    if n_files == 0:
        raise HarnessError(f"R7: Cohort 2 directory is empty: {cohort2_dir}")

    if not dev_dryrun:
        missing_prim = [s for s in COHORT2_PRIMARY if ("life", s) not in by_mode["monopole"] or ("controls", s) not in by_mode["monopole"]]
        if missing_prim:
            raise HarnessError(f"R7: missing monopole attempt on primary Gate seeds: {missing_prim}")
        mono_seeds_present = {s for (_, s) in by_mode["monopole"]}
        _check_contiguous_replacements(mono_seeds_present, COHORT2_REPLACEMENT, "Cohort 2")

    valid_seeds, invalid_seeds = [], []
    missing_u0, disc_u0, disc_mono = [], [], []
    identical_e9 = []
    used_files = []
    d_train_b, d_neg_leak = [], []
    ig_e9 = {"seconds", "name", "config", "bank_target", "part", "cues", "seed", "per_cue", "eval_reps",
             "law_trace_codes", "law_trace_calls", "partb_env", "runtime_record"}

    for s in locked_order:
        if len(valid_seeds) >= target_n:
            break
        has_m = ("life", s) in by_mode["monopole"] and ("controls", s) in by_mode["monopole"]
        has_u = ("life", s) in by_mode["unit0_phasor"] and ("controls", s) in by_mode["unit0_phasor"]
        if not has_m and not has_u:
            continue
        if not has_m:
            invalid_seeds.append({"seed": s, "reason": "monopole_missing"})
            continue
        used_files.extend([paths_by_mode["monopole"][("life", s)], paths_by_mode["monopole"][("controls", s)]])
        r_m = gate.seed_rungs(by_mode["monopole"], s)
        if not all(r_m.values()):
            invalid_seeds.append({"seed": s, "monopole_rungs": r_m})
            if has_u and all(gate.seed_rungs(by_mode["unit0_phasor"], s).values()):
                disc_mono.append(s)
            continue
        valid_seeds.append(s)
        if not has_u:
            missing_u0.append(s)
            continue
        used_files.extend([paths_by_mode["unit0_phasor"][("life", s)], paths_by_mode["unit0_phasor"][("controls", s)]])
        r_u = gate.seed_rungs(by_mode["unit0_phasor"], s)
        if not all(r_u.values()):
            disc_u0.append({"seed": s, "unit0_rungs": r_u})
        lm, lu = by_mode["monopole"][("life", s)], by_mode["unit0_phasor"][("life", s)]
        diffs = [k for k in set(lm) | set(lu) if k not in ig_e9 and lm.get(k) != lu.get(k)]
        if not diffs:
            # R11(d)/T3: E9 identical arms classified as FAIL_DEFECT (NOT uncaught RuntimeError!)
            identical_e9.append(s)
        tb_m, tb_u = float(lm.get("train_success_B", float("nan"))), float(lu.get("train_success_B", float("nan")))
        lk_m, lk_u = _safe_gate_leak(lm, s, "monopole"), _safe_gate_leak(lu, s, "unit0_phasor")
        d_train_b.append(tb_u - tb_m)
        d_neg_leak.append(-(lk_u - lk_m))

    if not dev_dryrun:
        _verify_manifest_consistency(cohort2_dir, used_files, "cohort2")

    expl_power = None
    if "power_ceiling" in by_mode:
        p_r15 = {
            s: sum(int(v) for v in gate.seed_rungs(by_mode["power_ceiling"], s).values())
            for s in valid_seeds
            if ("life", s) in by_mode["power_ceiling"] and ("controls", s) in by_mode["power_ceiling"]
        }
        expl_power = {"note": "EXPLORATORY ONLY (outside confirmatory family, S9)", "r15_by_seed": p_r15}

    return {
        "summary_for_decide": {
            "target_n": target_n,
            "n_valid_seeds": len(valid_seeds),
            "n_missing_unit0": len(missing_u0),
            "n_candidate_law_trace_fail": len(u0_law_trace_fails),
            "n_e9_identical_arms": len(identical_e9),
            "n_discordant_u0_fail": len(disc_u0),
            "n_discordant_mono_fail": len(disc_mono),
            "deltas_train_b": d_train_b,
            "deltas_neg_leak": d_neg_leak,
        },
        "valid_seeds": valid_seeds,
        "baseline_invalid_seeds": invalid_seeds,
        "missing_unit0_seeds": missing_u0,
        "u0_law_trace_fails": u0_law_trace_fails,
        "e9_identical_arms_seeds": identical_e9,
        "discordant_unit0_failures": disc_u0,
        "exploratory_power_ceiling": expl_power,
    }


def discover_cohort1_locked(cohort1_dir: str, *, dev_dryrun: bool, extension_active: bool) -> dict:
    if not os.path.isdir(cohort1_dir):
        raise HarnessError(f"Cohort 1 directory does not exist: {cohort1_dir}")
    if dev_dryrun:
        allowed_seeds = [1303, 105, 106] + COHORT1_PRIMARY + COHORT1_EXTENSION + COHORT1_REPLACEMENT
    else:
        allowed_seeds = (COHORT1_PRIMARY + COHORT1_EXTENSION + COHORT1_REPLACEMENT) if extension_active else (COHORT1_PRIMARY + COHORT1_REPLACEMENT)

    by_seed_arm = collections.defaultdict(list)
    for fn in sorted(os.listdir(cohort1_dir)):
        if not fn.endswith(".json") or fn.endswith((".law.json", ".cert.json", ".manifest.json")):
            continue
        p = os.path.join(cohort1_dir, fn)
        try:
            j = _load_json_strict(p)
        except Exception as exc:
            raise HarnessError(f"A2 corrupt JSON {p}: {exc}") from exc
        if "seed" not in j or "eval" not in j:
            continue
        s = int(j["seed"])
        if s not in allowed_seeds:
            raise HarnessError(f"R8: unexpected/extraneous seed {s} in {p} (extension_active={extension_active})")
        ex = j.get("extra") or {}
        bt = ex.get("bank_target", "monopole")
        by_seed_arm[(s, bt)].append(p)

    for (s, bt), paths in sorted(by_seed_arm.items()):
        if len(paths) > 1:
            raise HarnessError(f"A2 duplicate files for seed={s}, arm={bt}: {paths}")

    if not dev_dryrun:
        req_prim = COHORT1_PRIMARY + (COHORT1_EXTENSION if extension_active else [])
        missing_m = [s for s in req_prim if (s, "monopole") not in by_seed_arm]
        if missing_m:
            raise HarnessError(f"R8: missing monopole attempt on required Cohort 1 seeds: {missing_m}")
        present_m_seeds = {s for (s, bt) in by_seed_arm if bt == "monopole"}
        _check_contiguous_replacements(present_m_seeds, COHORT1_REPLACEMENT, "Cohort 1")

    records = []
    for s in allowed_seeds:
        pm = by_seed_arm.get((s, "monopole"), [None])[0]
        pu = by_seed_arm.get((s, "unit0_phasor"), [None])[0]
        if pm is None and pu is None:
            continue
        records.append({"seed": s, "monopole_json": pm, "unit0_json": pu})
    return {"records": records, "target_n": 16 if extension_active else 8}


def main():
    ap = argparse.ArgumentParser(description="Frozen Mute-Home Part B Confirmatory Analyzer (v4, M1-M4)")
    ap.add_argument("--cohort1-dir", default=None, help="Directory containing paired Cohort 1 runs (optional in --gate-only)")
    ap.add_argument("--cohort2-dir", default=None, help="Directory containing Cohort 2 Gate runs")
    ap.add_argument("--gate-only", action="store_true", help="R7 Stage 2 Gate-only scoring")
    ap.add_argument("--cohort2-target-n", type=int, default=16, help="Cohort 2 seed count (locked to 16 unless --dev-dryrun)")
    ap.add_argument("--gate-discordance-mode", choices=("zero_tolerance", "mcnemar"), default=LOCKED_GATE_DISCORDANCE_MODE)
    ap.add_argument("--exposure-only", action="store_true", help="E10/N6 blinded exposure check ONLY")
    ap.add_argument("--extension-active", action="store_true", help="R8: 16-seed extension mode (allowed ONLY if committed exposure JSON at HEAD shows exposure_met==False & target_n==8)")
    ap.add_argument("--exposure-json", default=None, help="Locked exposure-only JSON path required before unblinded full mode")
    ap.add_argument("--exposure-sha256", default=None, help="Expected SHA-256 of committed exposure-only JSON")
    ap.add_argument("--lock-commit", default=None, help="Locked git commit SHA")
    ap.add_argument("--dev-dryrun", action="store_true", help="Dev dry-run mode (stamps verdicts DEV_*)")
    ap.add_argument("--out", default=None, help="Optional JSON output path")
    args = ap.parse_args()

    try:
        # Close analyst choices in confirmatory mode (§3)
        if not args.dev_dryrun:
            if args.gate_discordance_mode != LOCKED_GATE_DISCORDANCE_MODE:
                raise HarnessError(f"Confirmatory mode refuses --gate-discordance-mode={args.gate_discordance_mode!r} (locked to {LOCKED_GATE_DISCORDANCE_MODE!r})")

        git_info = verify_git_lock(args.lock_commit, dev_dryrun=args.dev_dryrun)
        locked_exp_abs = os.path.join(REPO_ROOT, LOCKED_EXPOSURE_RELPATH)

        if args.gate_only:
            if not args.cohort2_dir:
                raise HarnessError("R7: --gate-only requires --cohort2-dir")
            c2 = load_cohort2_gate(args.cohort2_dir, target_n=args.cohort2_target_n,
                                   lock_commit=args.lock_commit, dev_dryrun=args.dev_dryrun)
            dec = decide(None, c2["summary_for_decide"], gate_only=True, dev_dryrun=args.dev_dryrun,
                         gate_discordance_mode=args.gate_discordance_mode)
            out = {"mode": "GATE_ONLY_R7", "git": git_info, **dec, "cohort2_details": c2}
            txt = json.dumps(out, indent=2)
            if args.out:
                with open(args.out, "w") as f:
                    f.write(txt + "\n")
            print(txt)
            return

        if not args.cohort1_dir:
            raise HarnessError("--cohort1-dir is required unless --gate-only is set")

        # Close analyst choice on --extension-active & --exposure-json path (§3)
        exp_committed = None
        extension_active = bool(args.extension_active)
        if args.exposure_only and extension_active and (not args.dev_dryrun):
            if not os.path.exists(locked_exp_abs):
                raise HarnessError(f"R8: --extension-active requires prior committed {LOCKED_EXPOSURE_RELPATH} at HEAD")
            prev_exp = _load_json_strict(locked_exp_abs)
            if not (prev_exp.get("exposure_met") is False and prev_exp.get("target_n") == 8):
                raise HarnessError(f"R8: --extension-active refused because committed exposure_only.json has exposure_met={prev_exp.get('exposure_met')!r}, target_n={prev_exp.get('target_n')!r}")

        if (not args.exposure_only) and (not args.dev_dryrun):
            if not args.exposure_json or not args.exposure_sha256:
                raise HarnessError("E10/R8 blinding lock: full mode requires --exposure-json and --exposure-sha256")
            if os.path.abspath(args.exposure_json) != os.path.abspath(locked_exp_abs):
                raise HarnessError(f"R6/E10: --exposure-json must be the locked path {locked_exp_abs!r}, got {args.exposure_json!r}")
            actual_sha = sha256_file(args.exposure_json)
            if actual_sha != args.exposure_sha256:
                raise HarnessError(f"E10 blinding lock: {args.exposure_json} SHA {actual_sha} != {args.exposure_sha256}")
            exp_committed = _load_json_strict(args.exposure_json)
            extension_active = bool(exp_committed.get("target_n") == 16)

        disc = discover_cohort1_locked(args.cohort1_dir, dev_dryrun=args.dev_dryrun, extension_active=extension_active)
        target_c1_n = len(disc["records"]) if args.dev_dryrun else disc["target_n"]

        valid_pairs = []
        used_c1_files = []
        baseline_invalid = []
        candidate_missing_or_crashed = []
        candidate_law_trace_fails = []
        e9_identical_arms = []
        candidate_discordant_converge = []

        for rec in disc["records"]:
            if (not args.dev_dryrun) and len(valid_pairs) >= target_c1_n:
                break
            s, pm, pu = rec["seed"], rec["monopole_json"], rec["unit0_json"]
            if pm is None:
                baseline_invalid.append({"seed": s, "reasons": ["monopole_missing"]})
                continue
            jm = _load_json_strict(pm)
            _verify_c1_config_and_env(jm, "monopole", args.lock_commit, dev_dryrun=args.dev_dryrun)
            used_c1_files.append(pm)
            try:
                lm = extract_homes_from_life(pm)
            except Exception as exc:
                baseline_invalid.append({"seed": s, "reasons": [f"monopole_artifact_error: {exc}"]})
                continue
            b_reasons = []
            if (not args.dev_dryrun) and (not math.isfinite(lm["eval_target"]) or lm["eval_target"] < BASELINE_CONVERGE_BAR):
                b_reasons.append("monopole_eval_lt_0.85_or_nan")
            if not math.isfinite(lm["shuffled_target"]) or lm["shuffled_target"] > NULL_MAX_BAR:
                b_reasons.append("monopole_shuffled_gt_0.35_or_nan")
            if not math.isfinite(lm["frozen_target"]) or lm["frozen_target"] > NULL_MAX_BAR:
                b_reasons.append("monopole_frozen_gt_0.35_or_nan")
            if (not args.dev_dryrun) and (not math.isfinite(lm["nonband_ctx_slow_median"]) or lm["nonband_ctx_slow_median"] <= 0):
                # R11(b): Monopole life with no finite non-band context median -> BASELINE_INVALID (replace seed)!
                b_reasons.append("monopole_nonband_ctx_slow_median_nonfinite")
            cm = lm["cert"]
            if (cm is None or cm.get("replay_identical") is not True
                    or not (cm.get("bound") or {}).get("holds", False)
                    or float((cm.get("bound") or {}).get("max_column", float("inf"))) > MAX_COLUMN_BAR
                    or int(cm.get("owner_recalls") or 0) <= 0):
                b_reasons.append("monopole_cert_invalid")
            if b_reasons:
                baseline_invalid.append({"seed": s, "monopole_eval": lm["eval_target"], "reasons": b_reasons})
                continue

            if pu is None:
                candidate_missing_or_crashed.append({"seed": s, "reason": "candidate_unit0_missing"})
                continue
            ju = _load_json_strict(pu)
            lt_ok, lt_err = _verify_c1_config_and_env(ju, "unit0_phasor", args.lock_commit, dev_dryrun=args.dev_dryrun)
            _verify_c1_pair_parity(jm, ju, s)
            used_c1_files.append(pu)
            if not lt_ok:
                candidate_law_trace_fails.append({"seed": s, "reason": lt_err})
            try:
                lu = extract_homes_from_life(pu)
            except Exception as exc:
                candidate_missing_or_crashed.append({"seed": s, "reason": f"candidate_artifact_error: {exc}"})
                continue
            if np.array_equal(lm["bank_state"], lu["bank_state"]):
                # R11(d)/T3: E9 identical arms -> FAIL_DEFECT (NOT uncaught RuntimeError!)
                e9_identical_arms.append(s)
            if (not args.dev_dryrun) and (not math.isfinite(lu["eval_target"]) or lu["eval_target"] < CANDIDATE_CONVERGE_BAR):
                candidate_discordant_converge.append({"seed": s, "mono_eval": lm["eval_target"], "unit0_eval": lu["eval_target"]})
            valid_pairs.append((lm, lu))

        if not args.dev_dryrun:
            _verify_manifest_consistency(args.cohort1_dir, used_c1_files, "cohort1")

        # Monopole open-loop probe (in --exposure-only mode, unit0 efficacy is NEVER computed!)
        ol_rows = []
        candidate_probe_errors = []
        for lm, _ in valid_pairs:
            if args.exposure_only:
                ol_rows.extend(_probe_band_homes_isolated(lm["run_json"], lm["homes"], ("monopole",)))
            else:
                # Separate monopole probe from unit0 probe so candidate probe errors blame candidate (R11(c))!
                m_rows = _probe_band_homes_isolated(lm["run_json"], lm["homes"], ("monopole",))
                try:
                    u_rows = _probe_band_homes_isolated(lm["run_json"], lm["homes"], ("unit0_phasor",))
                    for mr, ur in zip(m_rows, u_rows):
                        mr["unit0_phasor_slow_abs"] = ur["unit0_phasor_slow_abs"]
                        mr["unit0_phasor_over_power_rel"] = ur["unit0_phasor_over_power_rel"]
                except Exception as exc:
                    candidate_probe_errors.append({"seed": lm["seed"], "probe": "B1_i_OL_unit0", "error": repr(exc)})
                ol_rows.extend(m_rows)

        n_ol_homes = len(ol_rows)
        n_ol_lives = len({r["seed"] for r in ol_rows})
        n_ol_collapsed_mono = sum(
            1 for r in ol_rows
            if r["monopole_over_power_rel"] is not None and math.isfinite(r["monopole_over_power_rel"]) and r["monopole_over_power_rel"] < SLOW_REL_BAR
        )
        exposure_met = bool(
            n_ol_homes >= EXP_MIN_OL_HOMES
            and n_ol_lives >= EXP_MIN_OL_LIVES
            and n_ol_collapsed_mono >= EXP_MIN_OL_COLLAPSED
        )
        valid_seeds = [lm["seed"] for lm, _ in valid_pairs]
        # Store non-finite fingerprint values as None so JSON round-trip never fails NaN != NaN!
        ol_fp = [
            {
                "seed": r["seed"], "home": r["home"],
                "monopole_over_power_rel": None if (r["monopole_over_power_rel"] is None or not math.isfinite(r["monopole_over_power_rel"])) else r["monopole_over_power_rel"],
            }
            for r in ol_rows
        ]

        if args.exposure_only:
            out = {
                "mode": "EXPOSURE_ONLY_BLINDED_E10_N6",
                "git": git_info,
                "target_n": target_c1_n,
                "n_valid_pairs": len(valid_pairs),
                "valid_seeds": valid_seeds,
                "baseline_invalid_seeds": baseline_invalid,
                "n_candidate_missing_or_crashed": len(candidate_missing_or_crashed),
                "s4_open_loop_monopole_band_homes": n_ol_homes,
                "s4_open_loop_monopole_band_lives": n_ol_lives,
                "s4_open_loop_monopole_collapsed_lt065": n_ol_collapsed_mono,
                "monopole_ol_fingerprint": ol_fp,
                "exposure_met": exposure_met,
                "action": "EXPOSURE_MET_COMMIT_JSON_AND_UNBLIND" if exposure_met else "EXTENSION_NEEDED_RUN_2809_2816",
            }
            txt = json.dumps(out, indent=2)
            if args.out:
                with open(args.out, "w") as f:
                    f.write(txt + "\n")
            print(txt)
            return

        if exp_committed is not None:
            if valid_seeds != exp_committed.get("valid_seeds"):
                raise HarnessError(f"R8 blinding lock: full valid_seeds {valid_seeds} != committed {exp_committed.get('valid_seeds')}")
            if ol_fp != exp_committed.get("monopole_ol_fingerprint"):
                raise HarnessError("E10 blinding lock: full-mode monopole open-loop fingerprint != committed exposure JSON")
            exp_head = (exp_committed.get("git") or {}).get("git_head")
            if exp_head:
                anc = subprocess.run(["git", "-C", REPO_ROOT, "merge-base", "--is-ancestor", exp_head, git_info["git_head"]])
                if anc.returncode != 0:
                    raise HarnessError(f"R8: committed exposure git_head {exp_head!r} is not an ancestor of {git_info['git_head']!r}")

        b1_ol_fails = [
            r for r in ol_rows
            if (r.get("unit0_phasor_over_power_rel") is None or not math.isfinite(r["unit0_phasor_over_power_rel"]) or r["unit0_phasor_over_power_rel"] < SLOW_REL_BAR)
        ]
        cl_all_rows = []
        for _, lu in valid_pairs:
            try:
                cl_all_rows.extend(_probe_band_homes_isolated(lu["run_json"], lu["homes"], ("unit0_phasor",)))
            except Exception as exc:
                candidate_probe_errors.append({"seed": lu["seed"], "probe": "B1_i_CL_all", "error": repr(exc)})
        b1_cl_all_fails = [
            r for r in cl_all_rows
            if (r.get("unit0_phasor_over_power_rel") is None or not math.isfinite(r["unit0_phasor_over_power_rel"]) or r["unit0_phasor_over_power_rel"] < SLOW_REL_BAR)
        ]
        cl_all_by_key = {(r["seed"], r["home"]): r.get("unit0_phasor_over_power_rel") for r in cl_all_rows}

        b1_cl_ctx = [
            {"seed": lu["seed"], "home": hm["home"], "modal_pos0_cue": hm["modal_cue"],
             "near_pi": round(hm["near_pi"], 6), "slow_rel": hm["slow_rel"], "read_rel": hm["read_rel"]}
            for _, lu in valid_pairs for hm in lu["homes"]
            if hm["role"] == "context" and hm["in_band"]
        ]
        b1_cl_ctx_fails = [
            x for x in b1_cl_ctx
            if (not math.isfinite(x["slow_rel"]) or x["slow_rel"] < SLOW_REL_BAR)
            or (not math.isfinite(x["read_rel"]) or x["read_rel"] < READ_REL_BAR)
        ]

        # T2: B1(ii) descriptive (implied by CL-all on the same homes); r0 presence still required!
        b1_r0_missing = [lu["seed"] for _, lu in valid_pairs if (not lu["r0_present"]) or lu["r0_n_total"] == 0]
        b1_r0_life_stats = [
            {"seed": lu["seed"], "n_lit_rows": lu["r0_n_total"],
             "r0_p05": None if not math.isfinite(lu["r0_life_p05"]) else round(lu["r0_life_p05"], 6),
             "r0_min": None if not math.isfinite(lu["r0_life_min"]) else round(lu["r0_life_min"], 6),
             "frac_lt_025": None if not math.isfinite(lu["r0_life_frac_lt_025"]) else round(lu["r0_life_frac_lt_025"], 6)}
            for _, lu in valid_pairs
        ]
        b1_r0_descriptive_flags = []
        for _, lu in valid_pairs:
            for hm in lu["homes"]:
                if not hm["in_band"]:
                    continue
                lr0 = hm.get("live_r0")
                pc_rel = cl_all_by_key.get((lu["seed"], hm["home"]))
                if lr0 is not None and lr0["p05"] < R0_SAFETY_BAR and (pc_rel is None or not math.isfinite(pc_rel) or pc_rel < SLOW_REL_BAR):
                    b1_r0_descriptive_flags.append({"seed": lu["seed"], "home": hm["home"], "r0_p05": lr0["p05"], "over_power_rel": pc_rel})

        m_meds = [lm["nonband_ctx_slow_median"] for lm, _ in valid_pairs]
        u_meds = [lu["nonband_ctx_slow_median"] for _, lu in valid_pairs]
        valid_med_pairs = [(u, m) for u, m in zip(u_meds, m_meds) if math.isfinite(u) and math.isfinite(m) and m > 0]
        if len(valid_med_pairs) == len(valid_pairs) and valid_med_pairs:
            pooled_rel_diff = abs(float(np.median([u for u, _ in valid_med_pairs])) / float(np.median([m for _, m in valid_med_pairs])) - 1.0)
            per_life_rel_diffs = [abs(u / m - 1.0) for u, m in valid_med_pairs]
        else:
            pooled_rel_diff = None
            per_life_rel_diffs = []

        s3_null_fails = [
            {"seed": lu["seed"], "shuffled": lu["shuffled_target"], "frozen": lu["frozen_target"]}
            for _, lu in valid_pairs
            if (not math.isfinite(lu["shuffled_target"]) or lu["shuffled_target"] > NULL_MAX_BAR
                or not math.isfinite(lu["frozen_target"]) or lu["frozen_target"] > NULL_MAX_BAR)
        ]

        b3_hard_fails = []
        d_no_filler, d_neg_other_end, d_certified = [], [], []
        b3_per_seed = []
        for lm, lu in valid_pairs:
            cm, cu = lm["cert"], lu["cert"]
            if (cu is None or cu.get("replay_identical") is not True
                    or not (cu.get("bound") or {}).get("holds", False)
                    or float((cu.get("bound") or {}).get("max_column", float("inf"))) > MAX_COLUMN_BAR
                    or int(cu.get("owner_recalls") or 0) <= 0):
                b3_hard_fails.append({
                    "seed": lu["seed"], "arm": "unit0_phasor", "cert_present": cu is not None,
                    "cert_error": lu["raw_json"].get("cert_error"),
                    "replay_identical": None if cu is None else cu.get("replay_identical"),
                    "bound_holds": None if cu is None else (cu.get("bound") or {}).get("holds"),
                    "max_column": None if cu is None else (cu.get("bound") or {}).get("max_column"),
                    "owner_recalls": None if cu is None else cu.get("owner_recalls"),
                })
                d_no_filler.append(float("nan"))
                d_neg_other_end.append(float("nan"))
                d_certified.append(float("nan"))
            else:
                m_nf = float(cm["share_no_filler_lit"]) if cm.get("share_no_filler_lit") is not None else float("nan")
                u_nf = float(cu["share_no_filler_lit"]) if cu.get("share_no_filler_lit") is not None else float("nan")
                m_oe = float(cm["share_other_lit_at_end"]) if cm.get("share_other_lit_at_end") is not None else float("nan")
                u_oe = float(cu["share_other_lit_at_end"]) if cu.get("share_other_lit_at_end") is not None else float("nan")
                m_ct = float(cm["share_certified"]) if cm.get("share_certified") is not None else float("nan")
                u_ct = float(cu["share_certified"]) if cu.get("share_certified") is not None else float("nan")
                d_no_filler.append(u_nf - m_nf)
                d_neg_other_end.append(-(u_oe - m_oe))
                d_certified.append(u_ct - m_ct)
                b3_per_seed.append({
                    "seed": lm["seed"],
                    "mono_owner_recalls": cm.get("owner_recalls"),
                    "unit0_owner_recalls": cu.get("owner_recalls"),
                    "mono_c6_count": cm.get("c6_other_lit_at_end_count"),
                    "unit0_c6_count": cu.get("c6_other_lit_at_end_count"),
                    "mono_share_other_end": cm.get("share_other_lit_at_end"),
                    "unit0_share_other_end": cu.get("share_other_lit_at_end"),
                    "mono_share_no_filler_lit": cm.get("share_no_filler_lit"),
                    "unit0_share_no_filler_lit": cu.get("share_no_filler_lit"),
                    "mono_share_certified": cm.get("share_certified"),
                    "unit0_share_certified": cu.get("share_certified"),
                })

        c1_summary = {
            "target_n": target_c1_n,
            "n_valid_pairs": len(valid_pairs),
            "n_candidate_missing_or_crashed": len(candidate_missing_or_crashed),
            "n_candidate_law_trace_fail": len(candidate_law_trace_fails),
            "n_e9_identical_arms": len(e9_identical_arms),
            "n_candidate_probe_errors": len(candidate_probe_errors),
            "n_candidate_discordant_converge": len(candidate_discordant_converge),
            "exposure_ol_homes": n_ol_homes,
            "exposure_ol_lives": n_ol_lives,
            "exposure_ol_collapsed": n_ol_collapsed_mono,
            "b1_ol_n_fails": len(b1_ol_fails),
            "b1_cl_all_n_fails": len(b1_cl_all_fails),
            "b1_cl_ctx_n_fails": len(b1_cl_ctx_fails),
            "b1_r0_missing": len(b1_r0_missing),
            "s8_pooled_rel_diff": pooled_rel_diff,
            "s8_per_life_rel_diffs": per_life_rel_diffs,
            "s3_n_null_fails": len(s3_null_fails),
            "b3_n_hard_fails": len(b3_hard_fails),
            "deltas_eval": [lu["eval_target"] - lm["eval_target"] for lm, lu in valid_pairs],
            "deltas_no_filler": d_no_filler,
            "deltas_neg_other_end": d_neg_other_end,
            "deltas_certified": d_certified,
        }

        c2 = load_cohort2_gate(args.cohort2_dir, target_n=args.cohort2_target_n,
                               lock_commit=args.lock_commit, dev_dryrun=args.dev_dryrun) if args.cohort2_dir else None
        dec = decide(c1_summary, c2["summary_for_decide"] if c2 else None, gate_only=False,
                     dev_dryrun=args.dev_dryrun, gate_discordance_mode=args.gate_discordance_mode)

        out = {
            "mode": "FULL_CONFIRMATORY_V4",
            "git": git_info,
            **dec,
            "valid_seeds": valid_seeds,
            "baseline_invalid_seeds": baseline_invalid,
            "candidate_missing_or_crashed": candidate_missing_or_crashed,
            "candidate_law_trace_fails": candidate_law_trace_fails,
            "e9_identical_arms": e9_identical_arms,
            "candidate_probe_errors": candidate_probe_errors,
            "candidate_discordant_converge": candidate_discordant_converge,
            "B1_details": {
                "ol_swap_rows": ol_rows, "ol_fails": b1_ol_fails,
                "cl_all_rows": cl_all_rows, "cl_all_fails": b1_cl_all_fails,
                "cl_ctx_rows": b1_cl_ctx, "cl_ctx_fails": b1_cl_ctx_fails,
                "r0_missing_seeds": b1_r0_missing, "r0_life_stats": b1_r0_life_stats,
                "b1_ii_r0_descriptive_flags": b1_r0_descriptive_flags,
                "s8_pooled_rel_diff": None if pooled_rel_diff is None else round(pooled_rel_diff, 5),
                "s8_per_life_rel_diffs": [round(x, 5) for x in per_life_rel_diffs],
            },
            "B2_details": {"s3_null_fails": s3_null_fails},
            "B3_details": {
                "hard_fails": b3_hard_fails, "per_seed": b3_per_seed,
                "archived_reference_ranges": {"share_other_lit_at_end_A32l": [0.00935, 0.17617], "share_certified_A32l": [0.79793, 0.99497]},
            },
            "B4_details": c2,
        }
        txt = json.dumps(out, indent=2)
        if args.out:
            with open(args.out, "w") as f:
                f.write(txt + "\n")
        print(txt)
    except HarnessError as exc:
        print(f"HARNESS_ERROR: {exc}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
