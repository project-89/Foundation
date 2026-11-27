"""
Deterministic Report Generator & Independent Verification Suite for Stage 1B (d413_self_gated_ode_credit_context)
================================================================================================================

Zero bare `assert` statements (`_require` raising RuntimeError, immune to `python3 -O`).
Produces byte-exact identical `REPORT.md` under `python3` and `python3 -O`.
Independently cross-checks:
  1. Exact two-sided Wilcoxon signed-rank via DP AND meet-in-the-middle 2^m subset-sum enumeration (`scipy.stats.rankdata`
     on 12-decimal rounded diffs matching locked `run_d413.py`), PLUS genuinely independent exact `2^m` sign-flip mean-difference
     permutation test (no ranks), PLUS Pratt zero-handling Wilcoxon, PLUS exact two-sided `scipy.stats.binomtest`.
  2. Holm-Bonferroni adjusted p-values within both declared families (`PRIMARY_SG1_SG3` m=4, `SECONDARY_ISOLATION` m=5).
  3. Complete seed freshness scan across dev scripts, all prior `W_seq` studies, neighboring studies, and all `studies/*`.
  4. AST zero-assert verification across all study Python files (noting read-only `lm_core` modules are outside scope).
  5. Lock-hash interlock (verifying `seq_organism_v2_5.py` and `run_d413.py` directly against `PREREG_LOCK.json`,
     and verifying `generate_report_locked_backup.py` against the locked `generate_report.py` hash), isolated subprocess
     runtime import trace (`P2` after `__main__` -> `run_d413` key normalization), git status on all 10 `lm_core/organism` files,
     and bit-exact determinism comparison (`determinism_s361_py.json` vs `determinism_s361_pyO.json` vs `results_fresh.json`).
  6. Markdown table column lint (0 errors).
"""

from __future__ import annotations

import ast
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

import numpy as np
from scipy.stats import binomtest, rankdata, wilcoxon

OUT_DIR = Path(
    "/Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/"
    "studies/d413_self_gated_ode_credit_context"
)
FRONTIER_ROOT = Path("/Users/parzival/workspace/foundation-frontier")
FRESH_SEEDS = list(range(361, 381))


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def exact_wilcoxon_dp(diffs: np.ndarray) -> tuple[float, int, int]:
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0, 0, 1
    ranks = rankdata(np.round(np.abs(nz), 12), method="average")
    r2 = [int(round(2.0 * float(r))) for r in ranks]
    s_tot = sum(r2)
    w_obs2 = sum(r2[i] for i in range(m) if nz[i] > 0)
    dist_obs2 = abs(2 * w_obs2 - s_tot)

    dp = [0] * (s_tot + 1)
    dp[0] = 1
    cur = 0
    for w in r2:
        cur += w
        for s in range(cur, w - 1, -1):
            dp[s] += dp[s - w]
    ext = sum(cnt for s, cnt in enumerate(dp) if cnt and abs(2 * s - s_tot) >= dist_obs2)
    return float(ext) / float(1 << m), int(ext), int(1 << m)


def exact_wilcoxon_pratt_dp(diffs: np.ndarray) -> tuple[float, int, int]:
    """Exact two-sided Wilcoxon with Pratt zero-handling (zeros ranked, dropped after ranking)."""
    ad = np.round(np.abs(diffs), 12)
    ranks = rankdata(ad, method="average")
    nz_mask = np.abs(diffs) > 1e-12
    nz = diffs[nz_mask]
    m = len(nz)
    if m == 0:
        return 1.0, 0, 1
    r2 = [int(round(2.0 * float(r))) for r in ranks[nz_mask]]
    s_tot = sum(r2)
    w_obs2 = sum(r2[i] for i in range(m) if nz[i] > 0)
    dist_obs2 = abs(2 * w_obs2 - s_tot)
    dp = [0] * (s_tot + 1)
    dp[0] = 1
    cur = 0
    for w in r2:
        cur += w
        for s in range(cur, w - 1, -1):
            dp[s] += dp[s - w]
    ext = sum(cnt for s, cnt in enumerate(dp) if cnt and abs(2 * s - s_tot) >= dist_obs2)
    return float(ext) / float(1 << m), int(ext), int(1 << m)


def exact_wilcoxon_mitm(diffs: np.ndarray) -> float:
    """Meet-in-the-middle 2^m subset-sum enumeration on rounded ranks."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    ranks = rankdata(np.round(np.abs(nz), 12), method="average")
    r2 = [int(round(2.0 * float(r))) for r in ranks]
    s_tot = sum(r2)
    w_obs2 = sum(r2[i] for i in range(m) if nz[i] > 0)
    dist_obs2 = abs(2 * w_obs2 - s_tot)

    half = m // 2
    left = r2[:half]
    right = r2[half:]

    def _subset_counts(arr: list[int]) -> Counter:
        c = Counter({0: 1})
        for w in arr:
            nc = Counter(c)
            for k, v in c.items():
                nc[k + w] += v
            c = nc
        return c

    cl = _subset_counts(left)
    cr = _subset_counts(right)
    ext = 0
    for sl, cnt_l in cl.items():
        for sr, cnt_r in cr.items():
            if abs(2 * (sl + sr) - s_tot) >= dist_obs2:
                ext += cnt_l * cnt_r
    return float(ext) / float(1 << m)


def exact_signflip_permutation_p(diffs: np.ndarray) -> float:
    """Genuinely independent exact two-sided paired sign-flip permutation test on raw mean differences (no ranks)."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    obs = abs(float(np.sum(nz)))
    tol = obs - 1e-12
    # Exact 2^m enumeration via vectorized half-split (m <= 20 -> <= 1024 x 1024)
    half = m // 2
    left = nz[:half]
    right = nz[half:]

    def _all_signed_sums(arr: np.ndarray) -> np.ndarray:
        k = len(arr)
        if k == 0:
            return np.array([0.0], dtype=np.float64)
        signs = np.array([1.0, -1.0], dtype=np.float64)
        grid = np.meshgrid(*([signs] * k), indexing="ij")
        mat = np.stack([g.ravel() for g in grid], axis=1)
        return mat @ arr

    sl = _all_signed_sums(left)
    sr = np.sort(_all_signed_sums(right))
    # For each sl_i, count sr_j with |sl_i + sr_j| >= tol -> sr_j >= tol - sl_i OR sr_j <= -tol - sl_i
    hi = len(sr) - np.searchsorted(sr, tol - sl, side="left")
    lo = np.searchsorted(sr, -tol - sl, side="right")
    ext = int(np.sum(hi + lo))
    return float(ext) / float(1 << m)


def holm_bonferroni(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict]:
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    out = {}
    running_max = 0.0
    rejected_so_far = True
    for rank, (name, raw_p) in enumerate(items):
        mult = m - rank
        adj = min(1.0, raw_p * mult)
        if adj < running_max:
            adj = running_max
        running_max = adj
        thresh = alpha / mult
        sig = rejected_so_far and (raw_p <= thresh)
        if not sig:
            rejected_so_far = False
        out[name] = {
            "raw_p": raw_p,
            "holm_adj_p": adj,
            "step_rank": rank + 1,
            "step_alpha_thresh": thresh,
            "significant_at_0_05": bool(sig),
        }
    return out


def ast_count_bare_asserts(py_paths: list[Path]) -> dict[str, int]:
    out = {}
    for p in py_paths:
        tree = ast.parse(p.read_text(), filename=str(p))
        cnt = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Assert))
        out[p.name] = cnt
    return out


def strip_wall_clock(obj):
    if isinstance(obj, dict):
        return {k: strip_wall_clock(v) for k, v in obj.items() if k != "seed_runtime_seconds"}
    if isinstance(obj, list):
        return [strip_wall_clock(v) for v in obj]
    return obj


def scan_all_studies_seed_freshness() -> dict:
    studies_dir = FRONTIER_ROOT / "experiments" / "lm_core" / "organism" / "studies"
    fresh_set = set(FRESH_SEEDS)

    # (a) Inspect dev scripts in d413: BOTH AST executable integer literals AND raw text regex hits (for full transparency)
    dev_int_literals = {}
    dev_regex_hits = {}
    for p in sorted(OUT_DIR.glob("dev_*.py")):
        txt = p.read_text()
        tree = ast.parse(txt, filename=str(p))
        int_lits = {
            node.value for node in ast.walk(tree)
            if isinstance(node, ast.Constant) and type(node.value) is int and node.value in fresh_set
        }
        dev_int_literals[p.name] = sorted(int_lits)
        dev_regex_hits[p.name] = [s for s in FRESH_SEEDS if re.search(rf"\b{s}\b", txt)]

    def _collect_seeds(x, out_set: set[int]) -> None:
        if isinstance(x, dict):
            if "seeds" in x and isinstance(x["seeds"], list):
                for s in x["seeds"]:
                    if isinstance(s, int):
                        out_set.add(s)
            if "seed" in x and isinstance(x["seed"], int):
                out_set.add(x["seed"])
            for v in x.values():
                _collect_seeds(v, out_set)
        elif isinstance(x, list):
            for v in x:
                _collect_seeds(v, out_set)

    # (b) Prior W_seq studies
    wseq_dirs = [
        d for d in sorted(studies_dir.iterdir())
        if d.is_dir() and d.name != OUT_DIR.name
        and any(k in d.name for k in ("wseq", "directed_seq", "d394", "d399", "d405", "d410"))
    ]
    wseq_used: set[int] = set()
    wseq_jsons = 0
    for d in wseq_dirs:
        for jf in sorted(d.rglob("*.json")):
            wseq_jsons += 1
            try:
                _collect_seeds(json.loads(jf.read_text()), wseq_used)
            except Exception:
                continue

    # (c) Neighboring d406-d412 studies
    neigh_dirs = [
        d for d in sorted(studies_dir.iterdir())
        if d.is_dir() and d.name != OUT_DIR.name
        and any(d.name.startswith(p) for p in ("d406", "d407", "d408", "d409", "d411", "d412"))
    ]
    neigh_overlaps = {}
    for d in neigh_dirs:
        u: set[int] = set()
        jfs = sorted(d.rglob("*.json"))
        for jf in jfs:
            try:
                _collect_seeds(json.loads(jf.read_text()), u)
            except Exception:
                continue
        neigh_overlaps[d.name] = {"n_json": len(jfs), "overlap": sorted(u & fresh_set)}

    # (d) Full scan of all other studies/*
    all_other_reuses = {}
    total_other_dirs = 0
    total_other_jsons = 0
    for d in sorted(studies_dir.iterdir()):
        if not d.is_dir() or d.name == OUT_DIR.name:
            continue
        total_other_dirs += 1
        u = set()
        for jf in sorted(d.rglob("*.json")):
            total_other_jsons += 1
            try:
                _collect_seeds(json.loads(jf.read_text()), u)
            except Exception:
                continue
        ov = sorted(u & fresh_set)
        if ov:
            all_other_reuses[d.name] = len(ov)

    return {
        "dev_script_int_literals": dev_int_literals,
        "dev_script_regex_hits": dev_regex_hits,
        "wseq_dirs": [d.name for d in wseq_dirs],
        "wseq_n_jsons": wseq_jsons,
        "wseq_n_seeds": len(wseq_used),
        "wseq_overlap": sorted(wseq_used & fresh_set),
        "neighbor_overlaps": neigh_overlaps,
        "all_other_dirs_scanned": total_other_dirs,
        "all_other_jsons_scanned": total_other_jsons,
        "all_other_reuses": all_other_reuses,
    }


def isolated_subprocess_import_trace() -> dict:
    cmd = [
        sys.executable, "-c",
        (
            "import json, sys; sys.path.insert(0, "
            + repr(str(OUT_DIR))
            + "); import run_d413; print(json.dumps(run_d413.collect_runtime_import_trace()))"
        ),
    ]
    cp = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(cp.stdout)


def check_git_core_clean() -> tuple[str, str]:
    head = subprocess.run(
        ["git", "-C", str(FRONTIER_ROOT), "rev-parse", "HEAD"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    st = subprocess.run(
        ["git", "-C", str(FRONTIER_ROOT), "status", "--short", "--",
         "experiments/lm_core/__init__.py",
         "experiments/lm_core/organism/__init__.py",
         "experiments/lm_core/organism/body.py",
         "experiments/lm_core/organism/dynamics.py",
         "experiments/lm_core/organism/filing.py",
         "experiments/lm_core/organism/keys.py",
         "experiments/lm_core/organism/measurements.py",
         "experiments/lm_core/organism/organism.py",
         "experiments/lm_core/organism/pacemaker.py",
         "experiments/lm_core/organism/substrate.py"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    return head, st


def lint_markdown_tables(md: str) -> list[str]:
    errs = []
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("|"):
            j = i
            cols = len([c for c in lines[i].split("|")[1:-1]])
            while j < len(lines) and lines[j].startswith("|"):
                c = len([x for x in lines[j].split("|")[1:-1]])
                if c != cols:
                    errs.append(f"Line {j+1}: expected {cols} cols, got {c}")
                j += 1
            i = j
        else:
            i += 1
    return errs


def fmt_pct(x: float) -> str:
    return f"{100.0 * x:.2f}%"


def fmt_pp(x: float) -> str:
    return f"{100.0 * x:+.2f} pp"


def main() -> None:
    lock_p = OUT_DIR / "PREREG_LOCK.json"
    fresh_p = OUT_DIR / "results_fresh.json"
    dev_p = OUT_DIR / "results_dev.json"
    det0_p = OUT_DIR / "determinism_s361_py.json"
    det1_p = OUT_DIR / "determinism_s361_pyO.json"
    diag_p = OUT_DIR / "exploratory_seed371_diag.json"
    diag_py_p = OUT_DIR / "exploratory_seed371_diag.py"
    bkp_p = OUT_DIR / "generate_report_locked_backup.py"
    diff_p = OUT_DIR / "generate_report_patch.diff"

    for p in (lock_p, fresh_p, dev_p, diag_p, diag_py_p, bkp_p):
        _require(p.exists(), f"Missing required artifact: {p}")

    lock = json.loads(lock_p.read_text())
    fresh = json.loads(fresh_p.read_text())
    dev = json.loads(dev_p.read_text())
    diag = json.loads(diag_p.read_text())

    # 1. Verify PREREG_LOCK hashes & timestamp precedence
    lock_sha = sha256_file(lock_p)
    _require(fresh["prereg_lock_sha256"] == lock_sha, "results_fresh.json prereg_lock_sha256 mismatch!")
    _require(lock["fresh_files_present_at_lock"] == [], "Fresh files present at lock time!")
    _require(lock["locked_at_utc"] < fresh["started_at_utc"], "Lock timestamp does not precede fresh execution!")
    _require(dev["code_sha256"] == lock["frozen_code_sha256"], "Dev code_sha256 != locked frozen_code_sha256!")
    locked_gen_sha = lock["frozen_code_sha256"]["generate_report.py"]
    for fname, locked_h in lock["frozen_code_sha256"].items():
        if fname == "generate_report.py":
            _require(sha256_file(bkp_p) == locked_h, "Locked generate_report_locked_backup.py SHA mismatch!")
            continue
        cur_h = sha256_file(OUT_DIR / fname)
        _require(cur_h == locked_h, f"Post-lock file drift on {fname}: {cur_h} != {locked_h}")

    # 2. Verify AST zero bare asserts across all study python files
    py_files = sorted(OUT_DIR.glob("*.py"))
    assert_counts = ast_count_bare_asserts(py_files)
    _require(all(v == 0 for v in assert_counts.values()), f"Bare asserts detected: {assert_counts}")

    # 3. Verify P2 runtime import trace (after __main__ -> run_d413 key normalization) & clean v1 organism core
    live_trace = isolated_subprocess_import_trace()
    _require(live_trace["all_loaded_lm_core_from_frontier"], "lm_core not loaded from foundation-frontier!")

    def _norm_loaded(mods: dict) -> dict:
        return {("run_d413" if k == "__main__" else k): v for k, v in mods.items()}

    _require(
        _norm_loaded(lock["p2_runtime_import_trace"]["loaded_modules"])
        == _norm_loaded(fresh["runtime_import_trace"]["loaded_modules"]),
        "Lock vs fresh loaded_modules mismatch!",
    )
    _require(
        _norm_loaded(live_trace["loaded_modules"])
        == _norm_loaded(fresh["runtime_import_trace"]["loaded_modules"]),
        "Live subprocess vs fresh loaded_modules mismatch!",
    )
    head_sha, core_git_status = check_git_core_clean()
    _require(core_git_status == "", f"Dirty core files: {core_git_status}")

    # 4. Verify determinism checks on fresh seed 361
    det_summary = {}
    fresh_s361 = [r for r in fresh["results"]["per_seed"] if r["seed"] == 361][0]
    fresh_s361_clean = strip_wall_clock(fresh_s361)
    for label, dp in [("python3", det0_p), ("python3_O", det1_p)]:
        _require(dp.exists(), f"Missing determinism file: {dp}")
        dd = json.loads(dp.read_text())
        _require(dd["prereg_lock_sha256"] == lock_sha, f"{dp.name} lock hash mismatch!")
        match = (strip_wall_clock(dd["seed_record"]) == fresh_s361_clean)
        _require(match, f"Determinism mismatch on {dp.name}!")
        det_summary[label] = {
            "file": dp.name,
            "sha256": sha256_file(dp),
            "python_optimize_flag": dd["python_optimize_flag"],
            "bit_exact_match": match,
        }

    # 5. Seed freshness scan
    freshness = scan_all_studies_seed_freshness()
    _require(len(freshness["wseq_overlap"]) == 0, f"W_seq overlap: {freshness['wseq_overlap']}")
    _require(
        all(len(v) == 0 for v in freshness["dev_script_int_literals"].values()),
        f"Dev script executable integer literals in 361-380: {freshness['dev_script_int_literals']}",
    )

    # 6. Independent recomputation of ALL 9 paired tests (4 primary + 5 secondary)
    rows = sorted(fresh["results"]["per_seed"], key=lambda r: r["seed"])
    _require([r["seed"] for r in rows] == FRESH_SEEDS, "Fresh seeds mismatch!")

    vectors = {
        "SG1::T2_J12::OnsetON_vs_OnsetOFF": (
            [r["sg1"]["SG1_OnsetON_T2"]["joint_exact_12tu"] for r in rows],
            [r["sg1"]["SG1_OnsetOFF_T2"]["joint_exact_12tu"] for r in rows],
            "positive", "pp",
        ),
        "SG2::delayed_branch_joint::SelfGated_vs_NoElig": (
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["NoElig_Passive"]["eval"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
        "SG3a::delayed_branch_joint::SelfGated_vs_ShuffledOutcome": (
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["ShuffledOutcome_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
        "SG3b::delayed_branch_joint::SelfGated_Intact_vs_MidDelayWCReset": (
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["SelfGated_ODE_Elig"]["eval_mid_wc_reset"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
        "S1::delayed_branch_joint::SelfGated_vs_Ungated": (
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["Ungated_Continuous_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
        "S2::delayed_branch_joint::SelfGated_vs_PreLearningBase": (
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["PreLearning_Base"]["eval"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
        "S3::delayed_branch_acc_given_exit::Intact_vs_MidDelayWCReset": (
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["acc_given_exit"] for r in rows],
            [r["sg23"]["SelfGated_ODE_Elig"]["eval_mid_wc_reset"]["acc_given_exit"] for r in rows],
            "positive", "pp",
        ),
        "S4::T4_80tu_last_lit_tu::OnsetON_M6_vs_OnsetON_M5": (
            [r["sg1"]["SG1_OnsetON_T4_M6"]["t4_80tu_last_lit_tu"] for r in rows],
            [r["sg1"]["SG1_OnsetON_T4_M5"]["t4_80tu_last_lit_tu"] for r in rows],
            "positive", "tu",
        ),
        "S5::silent50_joint::SelfGated_Intact_vs_MidDelayWCReset": (
            [r["sg23"]["SelfGated_ODE_Elig"]["eval_silent50"]["joint_acc"] for r in rows],
            [r["sg23"]["SelfGated_ODE_Elig"]["eval_silent50_mid_wc_reset"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
    }

    recomp = {}
    n_scipy_tiefree = 0
    for name, (t_vec, c_vec, exp_dir, unit) in vectors.items():
        diffs = np.asarray(t_vec, dtype=np.float64) - np.asarray(c_vec, dtype=np.float64)
        p_dp, ext_cnt, denom = exact_wilcoxon_dp(diffs)
        p_pratt, ext_pratt, denom_pratt = exact_wilcoxon_pratt_dp(diffs)
        p_mitm = exact_wilcoxon_mitm(diffs)
        p_perm = exact_signflip_permutation_p(diffs)
        _require(abs(p_dp - p_mitm) <= 1e-12, f"DP vs MITM mismatch on {name}: {p_dp} vs {p_mitm}")
        stored = fresh["results"]["paired_tests"][name]
        _require(
            abs(p_dp - stored["exact_wilcoxon_p_two_sided"]) <= 1e-7,
            f"Stored vs recomputed Wilcoxon p mismatch on {name}: {stored['exact_wilcoxon_p_two_sided']} vs {p_dp}",
        )
        nz = diffs[np.abs(diffs) > 1e-12]
        wins = int(np.sum(diffs > 1e-12))
        losses = int(np.sum(diffs < -1e-12))
        ties = int(len(diffs) - wins - losses)
        sign_p = float(binomtest(max(wins, losses), wins + losses, 0.5, alternative="two-sided").pvalue) if (wins + losses) > 0 else 1.0
        _require(
            abs(sign_p - stored["exact_sign_p_two_sided"]) <= 1e-7,
            f"Stored vs scipy binomtest mismatch on {name}: {stored['exact_sign_p_two_sided']} vs {sign_p}",
        )
        abs_nz_r = np.round(np.abs(nz), 12)
        is_tie_free = (len(nz) > 0 and len(np.unique(abs_nz_r)) == len(abs_nz_r))
        scipy_w_p = None
        if is_tie_free:
            n_scipy_tiefree += 1
            scipy_w_p = float(wilcoxon(nz, method="exact").pvalue)
            _require(abs(scipy_w_p - p_dp) <= 1e-12, f"scipy exact wilcoxon mismatch on {name}")
        recomp[name] = {
            "unit": unit,
            "expected_direction": exp_dir,
            "direction_matched": stored["direction_matched"],
            "mean_diff": stored["mean_diff"],
            "ci95_low": stored["ci95_diff_low"],
            "ci95_high": stored["ci95_diff_high"],
            "median_diff": stored["median_diff"],
            "q25_diff": stored["q25_diff"],
            "q75_diff": stored["q75_diff"],
            "wins": wins,
            "ties": ties,
            "losses": losses,
            "p_dp": p_dp,
            "p_pratt": p_pratt,
            "ext_pratt": ext_pratt,
            "denom_pratt": denom_pratt,
            "p_mitm": p_mitm,
            "p_signflip_perm": p_perm,
            "ext_cnt": ext_cnt,
            "denom": denom,
            "sign_p": sign_p,
            "scipy_tiefree_p": scipy_w_p,
        }

    fam_spec = lock["declared_holm_families"]
    holm_primary_w = holm_bonferroni({k: recomp[k]["p_dp"] for k in fam_spec["PRIMARY_SG1_SG3"]["members"]})
    holm_primary_s = holm_bonferroni({k: recomp[k]["sign_p"] for k in fam_spec["PRIMARY_SG1_SG3"]["members"]})
    holm_sec_w = holm_bonferroni({k: recomp[k]["p_dp"] for k in fam_spec["SECONDARY_ISOLATION"]["members"]})
    holm_sec_s = holm_bonferroni({k: recomp[k]["sign_p"] for k in fam_spec["SECONDARY_ISOLATION"]["members"]})

    for fam_name, hw in [("PRIMARY_SG1_SG3", holm_primary_w), ("SECONDARY_ISOLATION", holm_sec_w)]:
        st_fam = fresh["results"]["holm_families"][fam_name]["holm_wilcoxon_primary"]
        for k, v in hw.items():
            _require(abs(v["holm_adj_p"] - st_fam[k]["holm_adj_p"]) <= 1e-6, f"Holm mismatch on {k}")

    sg1 = fresh["results"]["sg1_summary"]
    sg23 = fresh["results"]["sg23_summary"]
    sg4 = fresh["results"]["sg4_invariants"]
    n_delayed_ep = int(fresh["n_delayed_episodes"])
    post_branch_delay_tu = float(fresh["post_branch_delay_tu"])

    prim_sig_w = sum(
        1 for k in fam_spec["PRIMARY_SG1_SG3"]["members"]
        if holm_primary_w[k]["significant_at_0_05"] and recomp[k]["direction_matched"]
    )
    prim_sig_s = sum(
        1 for k in fam_spec["PRIMARY_SG1_SG3"]["members"]
        if holm_primary_s[k]["significant_at_0_05"] and recomp[k]["direction_matched"]
    )
    sec_sig_w = sum(
        1 for k in fam_spec["SECONDARY_ISOLATION"]["members"]
        if holm_sec_w[k]["significant_at_0_05"] and recomp[k]["direction_matched"]
    )
    sec_sig_s = sum(
        1 for k in fam_spec["SECONDARY_ISOLATION"]["members"]
        if holm_sec_s[k]["significant_at_0_05"] and recomp[k]["direction_matched"]
    )

    # Preregistered verdict logic UNCHANGED from locked generate_report.py
    verdict = (
        "CONFIRMED"
        if (prim_sig_w == 4 and sg4["all_invariants_pass"])
        else "PARTIAL (SG4 FAIL)"
    )

    def _fmt_diff_plain(name: str) -> str:
        r = recomp[name]
        if r["unit"] == "pp":
            return (
                f"{fmt_pp(r['mean_diff'])} "
                f"(95% CI [{fmt_pp(r['ci95_low'])}, {fmt_pp(r['ci95_high'])}], "
                f"median {fmt_pp(r['median_diff'])} [{fmt_pp(r['q25_diff'])}, {fmt_pp(r['q75_diff'])}])"
            )
        return (
            f"{r['mean_diff']:+.2f} tu "
            f"(95% CI [{r['ci95_low']:+.2f}, {r['ci95_high']:+.2f}] tu, "
            f"median {r['median_diff']:+.2f} tu)"
        )

    s371 = diag["seed371_ep_probe_diagnosis"]
    m7d = diag["m7_phase1_probe_mismatch_scan"]
    m1d = diag["m1_shuffled_agreement_exploratory"]
    m26d = diag["m2_m6_extra_diagnostics"]

    # Build REPORT.md deterministically (byte-exact identical under python3 and python3 -O)
    lines = []
    lines.append("# Stage 1B (`d413_self_gated_ode_credit_context`): Zero-`-8`-Offset Sensory-Onset Pulse, Working-Context Latch & Self-Gated Continuous ODE Delayed Credit Report")
    lines.append("")
    lines.append(
        f"> ## Pre-Registered Outcome — NOT PROMOTABLE (Verdict: `{verdict}`; `SG4` FAIL: `ep_grad_rel_err = {sg4['max_ep_grad_rel_err']:.3e} > 0` on seed `371`; `{prim_sig_w}/4` Primary & `{sec_sig_w}/5` Secondary Holm-Sig)"
    )
    lines.append(
        f"> **`d413_self_gated_ode_credit_context` (`W_seq` v2.5).** Pure coupled continuous-time oscillator body (explicit Euler, `dt = 0.01`, no artificial-NN function approximators) "
        f"unifying **(i)** sensory-onset fast refractory pulse (`onset_mode = 1`, removing the external `-8` excitability offset from all gaps), "
        f"**(ii)** flux-gated FHN homeostat (`refrac_mode = 6`), **(iii)** bistable Landau-Ginzburg working-context latch (`wc_mode = 1`), "
        f"and **(iv)** internal bistable branch-commit latch (`bc_mode = 1`) self-gating a continuous-time leaky bond-eligibility ODE "
        f"(`elig_mode = 1`, `tau_e = 38.0 tu`) — with `ext_-8 = 0/0/0/0` and `match_retries = 0` (by configuration), no harness `g_commit` flag, "
        f"no reverse-time traversal, and no trajectory tape. "
        f"Fresh seeds `361–380` (`n = 20`, fresh within the `W_seq` lineage: `0` overlap against all `75` prior `W_seq` seeds `{{101–105, 201–210, 301–360}}` across `33` JSON files; `1` fresh execution). "
        f"Self-attested local lock `{lock_sha[:12]}…` (`{lock['locked_at_utc']}`, uncommitted); simulation (`seq_organism_v2_5.py`) and runner (`run_d413.py`) remain 100% locked; `generate_report.py` received a documented post-run reporting-only patch (`PATCH_ADDENDUM.json`). "
        f"**Primary Holm-Bonferroni family (`SG1–SG3`, `m = 4`):** **`{prim_sig_w}/4` Holm-significant on exact Wilcoxon (`{prim_sig_s}/4` on exact sign test; `SG3a` fails secondary sign test at Holm `p = 0.0574`, `W/T/L = 11/6/3`)**; "
        f"**Secondary isolating family (`S1–S5`, `m = 5`):** **`{sec_sig_w}/5` Holm-significant on both Wilcoxon and sign tests**; "
        f"**Deterministic invariant gate (`SG4`):** **FAILED** (`all_invariants_pass = False`: `1/20` seed — seed `371` — had `ep_grad_rel_err = 6.495e-06 > 0` in the end-of-training `SG23` EP audit probe, while all other `SG4` checks passed on `20/20` seeds)."
    )
    lines.append(">")
    lines.append(
        f"> - **`SG1` (Sensory-Onset Pulse Rescues `d405 A4c`-Style Collapse Without External `-8` Offsets):** With `0/0/0/0` external `-8` steps and `0` match-retries (by configuration), "
        f"`SensoryOnsetPulse_ON` rescued `T2 J12` from **`{fmt_pct(sg1['SG1_OnsetOFF_T2']['joint_exact_12tu']['mean'])}`** (`OnsetOFF`, bimodal: `4/20` seeds `≥ 60%`) "
        f"to **`{fmt_pct(sg1['SG1_OnsetON_T2']['joint_exact_12tu']['mean'])}`** ({_fmt_diff_plain('SG1::T2_J12::OnsetON_vs_OnsetOFF')}, "
        f"`W/T/L = {recomp['SG1::T2_J12::OnsetON_vs_OnsetOFF']['wins']}/{recomp['SG1::T2_J12::OnsetON_vs_OnsetOFF']['ties']}/{recomp['SG1::T2_J12::OnsetON_vs_OnsetOFF']['losses']}`, "
        f"Holm `p = {holm_primary_w['SG1::T2_J12::OnsetON_vs_OnsetOFF']['holm_adj_p']:.2e}`), while preserving `D→A = {sg1['SG1_OnsetON_T2']['cross_ep_D_to_A_norm']['mean']:.4f}` "
        f"(`{sg1['SG1_OnsetON_T2']['D_to_A_exact_zero_count']}/20` exact zero). Under `onset = 1`, `refrac_mode = 6` also replicated `d410`'s `80-tu` free-roll vs `refrac_mode = 5` "
        f"(**`{sg1['SG1_OnsetON_T4_M6']['t4_80tu_last_lit_tu']['mean']:.2f} tu`** right-censored at `80-tu` ceiling, `{sg1['SG1_OnsetON_T4_M6']['t4_80tu_coherent_reg_hops']['mean']:.2f}` reg hops vs `M5` `{sg1['SG1_OnsetON_T4_M5']['t4_80tu_last_lit_tu']['mean']:.2f} tu`, `S4` Holm `p = {holm_sec_w['S4::T4_80tu_last_lit_tu::OnsetON_M6_vs_OnsetON_M5']['holm_adj_p']:.2e}`)."
    )
    lines.append(
        f"> - **`SG2` (Self-Gated Continuous ODE Delayed Credit vs `tau_e = 0` Traceless Control):** Trained strictly by delayed scalar outcome `R ∈ {{+1, 0, -1}}` arriving "
        f"`{post_branch_delay_tu:.0f}+ tu` after autonomous branching (a delay chosen so FHN quenches fast registers before `t_outcome`, defeating the traceless rule), "
        f"`SelfGated_ODE_Elig` reached **`{fmt_pct(sg23['SelfGated_ODE_Elig']['eval']['joint_acc']['mean'])}`** strict joint (`{fmt_pct(sg23['SelfGated_ODE_Elig']['eval']['acc_given_exit']['mean'])}` acc given exit; `W_ctx == 0` base `{fmt_pct(sg23['PreLearning_Base']['eval']['joint_acc']['mean'])}`) "
        f"vs `NoElig_Passive` **`{fmt_pct(sg23['NoElig_Passive']['eval']['joint_acc']['mean'])}`** ({_fmt_diff_plain('SG2::delayed_branch_joint::SelfGated_vs_NoElig')}, "
        f"`W/T/L = {recomp['SG2::delayed_branch_joint::SelfGated_vs_NoElig']['wins']}/{recomp['SG2::delayed_branch_joint::SelfGated_vs_NoElig']['ties']}/{recomp['SG2::delayed_branch_joint::SelfGated_vs_NoElig']['losses']}`, "
        f"Holm `p = {holm_primary_w['SG2::delayed_branch_joint::SelfGated_vs_NoElig']['holm_adj_p']:.2e}`)."
    )
    lines.append(
        f"> - **`SG3` (Causal Credit Alignment, Working-Context Pathway Confirmation & Self-Gate Isolation):** "
        f"`SelfGated_ODE_Elig` beat `ShuffledOutcome_ODE_Elig` (**`{fmt_pct(sg23['ShuffledOutcome_ODE_Elig']['eval']['joint_acc']['mean'])}`**, which permutes context labels `shuf_contexts` rather than `R`, producing a bimodal conservative control with `51%` larger updates `0.332` vs `0.220`; "
        f"`SG3a` `{fmt_pp(recomp['SG3a::delayed_branch_joint::SelfGated_vs_ShuffledOutcome']['mean_diff'])}`, `W/T/L = 11/6/3`, primary Wilcoxon Holm **`p = 4.39e-03`** [Pratt `9.40e-03`], **secondary sign test fails at Holm `p = 0.0574`**). "
        f"Mid-delay `org.wc[:] = 0.0` reset during obs-OFF collapsed `SelfGated_ODE_Elig` to **`{fmt_pct(sg23['SelfGated_ODE_Elig']['eval_mid_wc_reset']['joint_acc']['mean'])}`** "
        f"(acc given exit `{fmt_pct(sg23['SelfGated_ODE_Elig']['eval']['acc_given_exit']['mean'])} → {fmt_pct(sg23['SelfGated_ODE_Elig']['eval_mid_wc_reset']['acc_given_exit']['mean'])}`, confirming the designed `wc → W_ctx` channel is the sole context carrier; "
        f"`SG3b` `{fmt_pp(recomp['SG3b::delayed_branch_joint::SelfGated_Intact_vs_MidDelayWCReset']['mean_diff'])}`, `20/0/0`, Holm `p = 7.63e-06`). "
        f"Secondary `S1` (`SelfGated` vs `Ungated` `g_self ≡ 1`, which also differs in trace normalization and faces a targeted post-branch `{{B, C}}` distractor): **`{fmt_pct(sg23['SelfGated_ODE_Elig']['eval']['joint_acc']['mean'])}`** vs **`{fmt_pct(sg23['Ungated_Continuous_ODE_Elig']['eval']['joint_acc']['mean'])}`** (`+37.92 pp`, `20/0/0`, Holm `p = 9.54e-06`)."
    )
    lines.append(
        f"> - **`SG4` (FAILED Deterministic Zero-EP-Perturbation Gate — `19/20` Seeds Exact `0.0`, Seed `371` `6.495e-06 > 0`):** "
        f"Preregistered gate `ep_grad_rel_err_active_vs_frozen == 0.0 on 20/20 seeds` **FAILED** on seed `371` (`6.495e-06` in the end-of-training `SG23` EP audit probe; `0.0` on `19/20` `SG23` seeds and `20/20` `T2`/`T4` seeds). "
        f"Over training EP windows (`present_cue → ep_measure_and_write`, separate from the audit probe window), `max_refrac_inh_during_ep = 0.0`, `max_onset_pulse_during_ep = 0.0`, and `max_gate_during_encode_ep = 0.0` across `20/20` seeds; "
        f"other `SG4` checks passed (`ext_minus8_total = 0`, `match_retries = 0`, `max_e2e_C_diff = {sg4['max_e2e_C_diff_vs_zero']:.3e}`, `max_herm_err = 0.0`, `phase_teleports = 0` on continuous-clock arms, `hidden_rail_hits = 0`)."
    )
    lines.append(
        f"> - **Remaining Protocol Scaffold Summary:** `60`-step silent gaps (`sensory↔hidden = 0`, `mouth = 0`, `seq_scale = 0`) remain and supply the off→on edge for the internal `-22`-cap onset pulse (measured peak `16.79`); "
        f"`-10` initial carving suppression (`750 / 500 / 1500` steps); Phase-1 EP familiarization precedes Phase-2 delayed-reward `W_ctx` learning; harness-aligned trial start angle (`target_start_angle`) choreographs gate opening after Probe `A`; "
        f"scoring reads internal `first_gate_open_sample`; isolated home-labelling probes (`cl_p`, `cl_p4`) use `21` phase sets/seed (`420` total) with `onset=1`; per-window coupling/mouth/fatigue switches remain."
    )
    lines.append("")
    lines.append(
        f"*Generated deterministically by patched [`generate_report.py`](file://{OUT_DIR}/generate_report.py) "
        f"(`0` bare `assert`s across `{len(py_files)}` study Python files; read-only `lm_core` core not re-audited by AST; byte-exact invariant under `python3` and `python3 -O`, verified in `PATCH_ADDENDUM.json`). "
        f"Statistical verification: `9` exact Wilcoxon DP + `9` MITM enumerations (shared rounded-rank pipeline matching locked `run_d413.py`) + `9` Pratt-zero DP checks + "
        f"`9` independent exact `2^m` sign-flip mean-difference permutation tests (no ranks) + `{n_scipy_tiefree}` tie-free `scipy.stats.wilcoxon` checks + `9` `scipy.stats.binomtest` checks + "
        f"`2` bit-exact deterministic re-executions of seed `361` (`python3` & `python3 -O`, `MATCH = YES`) + `0` markdown table lint errors.*"
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 1: Provenance & Complete Patch Accounting (C2, M8, M9)
    lines.append("## 1. Provenance, Lock Interlock, Post-Run Reporting Patch Accounting, Seed Freshness & Determinism (`361–380`, `n = 20`)")
    lines.append("")
    lines.append(
        f"- **Self-attested local preregistration lock & execution ledger (`M9`):** [`PREREG_LOCK.json`](file://{lock_p}) "
        f"(`locked_at_utc = {lock['locked_at_utc']}`, SHA-256 `{lock_sha}`) recorded `fresh_files_present_at_lock = []` "
        f"and hashed `seq_organism_v2_5.py`, `run_d413.py`, and `generate_report.py` strictly before fresh execution "
        f"(`{fresh['started_at_utc']}` → `{fresh['finished_at_utc']}`, runtime `{fresh['results']['runtime_seconds']:.1f}s` on 1 single-threaded CPU; "
        f"`sys.flags.optimize = {fresh['python_optimize_flag']}`). **Exactly `1` fresh execution** of seeds `361–380` was run (plus `2` deterministic seed-`361` re-executions). "
        f"`seq_organism_v2_5.py` and `run_d413.py` remain 100% byte-identical to `PREREG_LOCK.json`. Lock, timestamps, and run count are locally self-attested until committed (`git commit` is prohibited by workspace guardrails)."
    )
    lines.append(
        f"- **Complete accounting of post-run reporting-only patch to `generate_report.py` (`C2`, `M8`):** "
        f"Because locked `generate_report.py` (`{locked_gen_sha}`, preserved verbatim at [`generate_report_locked_backup.py`](file://{bkp_p})) required `results_fresh.json` and determinism outputs to run, it had not been executed before locking and failed on four reporting-script defects. "
        f"**The authoritative preregistered p-values are the locked `run_d413.py` values in `results_fresh.json`** (matched by the patched verifier within `1e-7`), and **the verdict logic (`prim_sig_w == 4 and sg4['all_invariants_pass']`) is 100% unchanged.** "
        f"Every hunk in [`generate_report_patch.diff`](file://{diff_p}) (recorded with hashes and UTC timestamp in [`PATCH_ADDENDUM.json`](file://{OUT_DIR}/PATCH_ADDENDUM.json)) is itemized below:"
    )
    lines.append(
        "  1. **Wilcoxon tie rounding in verifier (`exact_wilcoxon_dp`, `exact_wilcoxon_mitm`):** Changed `rankdata(np.abs(nz))` to `rankdata(np.round(np.abs(nz), 12))` to match locked `run_d413.py`'s `1e-12` tie tolerance; without rounding, IEEE-754 float64 jitter (`1.1e-16`) split exact `1/12` and `5/12` ties on `SG3a`, yielding `78/16384 = 4.76e-3` instead of locked `run_d413.py`'s `72/16384 = 4.39e-3` (which failed the verifier's own `≤ 1e-7` cross-check). Added independent exact `2^m` sign-flip permutation and Pratt-zero DP checks."
    )
    lines.append(
        "  2. **Dev-script freshness check (`scan_all_studies_seed_freshness`):** Replaced raw regex `\\b{s}\\b` gate with an AST executable integer-literal check while still logging raw regex hits. **Original regex hit (quoted verbatim):** `dev_proto_d413.py` line 3 docstring `\"STRICTLY on dev seeds [101, 102, 103, 104, 105] — NEVER touches fresh seeds 361-380.\"` produced `[361, 380]` (and `dev_diag_onset_bc.py` produced `[]`). Note: an AST integer-literal scan cannot catch string arguments or out-of-range `range(360, 381)` endpoints; manual inspection confirmed `dev_*.py` run only `101–105`."
    )
    lines.append(
        f"  3. **Self-hash interlock:** Verifies `seq_organism_v2_5.py` and `run_d413.py` directly against `PREREG_LOCK.json`, and verifies `generate_report_locked_backup.py` against locked `generate_report.py` SHA `{locked_gen_sha}` (since the patched generator no longer equals its pre-run lock hash; current patched SHA is recorded in `PATCH_ADDENDUM.json`)."
    )
    lines.append(
        "  4. **`P2` subprocess `__main__` key normalization:** Normalizes `'__main__'` → `'run_d413'` before comparing `(module, resolved_path, sha256)` dicts between lock-time/fresh-run (`python3 run_d413.py`) and isolated subprocess (`import run_d413`)."
    )
    lines.append(
        "  5. **Markdown table headers:** Replaced raw pipe characters `||ΔW||` → `L2(ΔW)` and `|ΔC|` → `ΔC` that broke `lint_markdown_tables` column counts."
    )
    lines.append(
        "  6. **Round-2 audit repairs & disclosure prose:** Expanded claim calibration, `SG4` failure prominence, `M1`/`M7` exploratory tables, `MidDelay_WC_Reset` table fix, nested-backtick cleanup, and complete artifact manifest."
    )
    lines.append(
        f"- **Dev calibration provenance:** [`results_dev.json`](file://{dev_p}) (`seeds = {dev['results']['seeds']}`, "
        f"runtime `{dev['results']['runtime_seconds']:.1f}s`) ran on byte-exact identical locked code (`code_sha256` match = `True`). "
        f"Caveat (`n = 5` dev sample): `5` dev seeds were too small to catch a ~1-in-20 `SG4` probe edge case, and dev `ShuffledOutcome` (`33.3%`) was substantially lower than fresh (`57.5%`)."
    )
    neigh_txt = ", ".join(f"{k} ({v['n_json']} JSONs, overlap={len(v['overlap'])})" for k, v in freshness["neighbor_overlaps"].items())
    reuse_txt = ", ".join(f"{k}: {v}" for k, v in freshness["all_other_reuses"].items()) or "none"
    lines.append(
        f"- **Comprehensive seed freshness (fresh within the `W_seq` lineage):** (a) Dev scripts (`dev_diag_onset_bc.py, dev_proto_d413.py`) have `0` executable integer literals in `361–380` (raw regex hit only the docstring `'361-380'` in `dev_proto_d413.py`). "
        f"(b) Prior `W_seq` studies (`{', '.join(freshness['wseq_dirs'])}`, `{freshness['wseq_n_jsons']}` JSONs, `{freshness['wseq_n_seeds']}` seeds `{{101–105, 201–210, 301–360}}`) have **`0` overlaps** with `361–380`. "
        f"(c) Neighboring studies ({neigh_txt}) have **`0` overlaps**. "
        f"(d) Full scan of all `{freshness['all_other_dirs_scanned']}` other `studies/*` directories (`{freshness['all_other_jsons_scanned']}` JSONs, scanning `seed`/`seeds` keys) found integer reuse in `4` non-`W_seq` studies (`{reuse_txt}`); if any grew same-size `Body` instances with `structure_seed = seed`, those initial body draws were previously seen outside `W_seq`, so freshness is scoped specifically to the `W_seq` lineage."
    )
    lines.append(
        f"- **Runtime import trace & core integrity (`P2`):** After normalizing `'__main__'` → `'run_d413'`, lock-time, fresh-run, and isolated subprocess `loaded_modules` match identically "
        f"(`{len(live_trace['loaded_modules'])}/{len(live_trace['loaded_modules'])}` paths & SHA-256 digests); `HEAD = {head_sha}`; "
        f"`git status` across all `10` core `lm_core/organism` files is empty (`''`)."
    )
    lines.append(
        f"- **Determinism & zero-assert guard:** AST audit found `0` bare `assert`s across the `{len(py_files)}` study Python files (`{', '.join(sorted(assert_counts.keys()))}`; imported read-only `lm_core` modules were not AST-scanned). "
        f"Fresh seed `361` (`1/20` seeds; warm Numba cache) re-executed bit-identically against `results_fresh.json` (excluding wall-clock `seed_runtime_seconds`) under BOTH "
        f"`python3` (`optimize={det_summary['python3']['python_optimize_flag']}`, [`{det_summary['python3']['file']}`](file://{det0_p}), `MATCH=YES`) AND "
        f"`python3 -O` (`optimize={det_summary['python3_O']['python_optimize_flag']}`, [`{det_summary['python3_O']['file']}`](file://{det1_p}), `MATCH=YES`)."
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 2: Pre-Registered Holm-Bonferroni Summary Tables
    lines.append("## 2. Pre-Registered Primary (`SG1–SG3`, `m = 4`) & Secondary (`S1–S5`, `m = 5`) Holm-Bonferroni Tests (`361–380`, `n = 20`)")
    lines.append("")
    lines.append("All held-out `SG23` accuracies use `12` trials/arm/seed (`8.33%` step granularity, producing frequent ties); `T2` uses `10` trials/seed (`10%` steps); `Sil50` uses `8` trials/seed (`12.5%` steps). Authoritative preregistered Wilcoxon p-values come from locked `run_d413.py` (`results_fresh.json`), corroborated independently by exact `2^m` sign-flip mean-difference permutation tests (no ranks) and Pratt-zero DP checks.")
    lines.append("")
    lines.append("### 2.1 Primary Holm-Bonferroni Family (`PRIMARY_SG1_SG3`, `m = 4`, `α = 0.05`)")
    lines.append("")
    lines.append("| Test ID | Contrast | Mean Diff | Student-t 95% CI | Median [IQR] | `W/T/L` | Exact Wilc `p` (`ext/2^m`) | Holm Wilc `p` | Pratt Wilc `p` | Sign-Flip Perm `p` | Holm Sign `p` | Verdict |")
    lines.append("|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|:---:|")
    for name in fam_spec["PRIMARY_SG1_SG3"]["members"]:
        r = recomp[name]
        hw = holm_primary_w[name]
        hs = holm_primary_s[name]
        md_s = fmt_pp(r["mean_diff"]) if r["unit"] == "pp" else f"{r['mean_diff']:+.2f} tu"
        ci_s = (
            f"`[{fmt_pp(r['ci95_low'])}, {fmt_pp(r['ci95_high'])}]`"
            if r["unit"] == "pp" else f"`[{r['ci95_low']:+.2f}, {r['ci95_high']:+.2f}] tu`"
        )
        med_s = (
            f"`{fmt_pp(r['median_diff'])}` `[{fmt_pp(r['q25_diff'])}, {fmt_pp(r['q75_diff'])}]`"
            if r["unit"] == "pp" else f"`{r['median_diff']:+.2f} tu`"
        )
        sign_note = f"`{hs['holm_adj_p']:.2e}`" + (" (ns)" if not hs["significant_at_0_05"] else "")
        ver = "**SIG (+)**" if (hw["significant_at_0_05"] and r["direction_matched"]) else "ns"
        lines.append(
            f"| `{name.split('::')[0]}` | `{name}` | `{md_s}` | {ci_s} | {med_s} | "
            f"`{r['wins']}/{r['ties']}/{r['losses']}` | `{r['p_dp']:.2e}` (`{r['ext_cnt']}/{r['denom']}`) | "
            f"`{hw['holm_adj_p']:.2e}` | `{r['p_pratt']:.2e}` | `{r['p_signflip_perm']:.2e}` | {sign_note} | {ver} |"
        )
    lines.append("")
    lines.append("### 2.2 Secondary Isolating Family (`SECONDARY_ISOLATION`, `m = 5`, `α = 0.05`)")
    lines.append("")
    lines.append("| Test ID | Contrast | Mean Diff | Student-t 95% CI | Median [IQR] | `W/T/L` | Exact Wilc `p` (`ext/2^m`) | Holm Wilc `p` | Pratt Wilc `p` | Sign-Flip Perm `p` | Holm Sign `p` | Verdict |")
    lines.append("|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|:---:|")
    for name in fam_spec["SECONDARY_ISOLATION"]["members"]:
        r = recomp[name]
        hw = holm_sec_w[name]
        hs = holm_sec_s[name]
        md_s = fmt_pp(r["mean_diff"]) if r["unit"] == "pp" else f"{r['mean_diff']:+.2f} tu"
        ci_s = (
            f"`[{fmt_pp(r['ci95_low'])}, {fmt_pp(r['ci95_high'])}]`"
            if r["unit"] == "pp" else f"`[{r['ci95_low']:+.2f}, {r['ci95_high']:+.2f}] tu`"
        )
        med_s = (
            f"`{fmt_pp(r['median_diff'])}` `[{fmt_pp(r['q25_diff'])}, {fmt_pp(r['q75_diff'])}]`"
            if r["unit"] == "pp" else f"`{r['median_diff']:+.2f}` `[{r['q25_diff']:+.2f}, {r['q75_diff']:+.2f}] tu`"
        )
        ver = "**SIG (+)**" if (hw["significant_at_0_05"] and r["direction_matched"]) else "ns"
        lines.append(
            f"| `{name.split('::')[0]}` | `{name}` | `{md_s}` | {ci_s} | {med_s} | "
            f"`{r['wins']}/{r['ties']}/{r['losses']}` | `{r['p_dp']:.2e}` (`{r['ext_cnt']}/{r['denom']}`) | "
            f"`{hw['holm_adj_p']:.2e}` | `{r['p_pratt']:.2e}` | `{r['p_signflip_perm']:.2e}` | `{hs['holm_adj_p']:.2e}` | {ver} |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 3: SG1
    lines.append("## 3. `SG1`: Zero-`-8`-Offset Sensory-Onset Pulse (`T2 A4c`-Style Rescue + `T4 80-tu` Continuous Free-Roll)")
    lines.append("")
    lines.append(
        "**Physics & scope (`M2`, `M5`, `M11`):** Purely body-state rising-edge transient `(E_sens_ema, r_onset)` (`onset_ema_tau = 0.30`, "
        "`onset_edge_thresh = 0.45`, `onset_charge = 20.0`, `onset_decay = 4.5`, `onset_inh_thresh = 0.15`, `onset_strength = 22.0`) "
        "driven ONLY by `max(0, E_sens(t) - E_sens_ema(t) - 0.45)`. External `-8` offsets are disabled by configuration (`0/0/0/0`), while `60`-step silent gaps "
        "(`sensory↔hidden = 0`, `mouth = 0`, `seq_scale = 0`) remain and provide the off→on sensory energy edge. Measured peak internal onset depression during race: "
        f"T2 mean `{m26d['onset_race_peak_t2_mean']:.2f}` (max `{m26d['onset_race_peak_t2_max']:.2f}`), SG23 mean `{m26d['onset_race_peak_sg23_mean']:.2f}` (max `{m26d['onset_race_peak_sg23_max']:.2f}`). "
        "With `allow_rerace_match_retry = False`, `match_retries = 0` by configuration and silent misfiling is not separately logged (`OnsetOFF`'s `762.5` mean `-10` filing steps reflect `1` extra unused-register carving across `20` seeds). "
        "`OnsetOFF` is bimodal (`4/20` seeds `≥ 60%`: `361, 369, 370, 374`), and parity with `d405`'s `A4c` config was not programmatically re-verified. "
        "`S4` (`OnsetON_M6` vs `OnsetON_M5`) replicates `d410`'s flux-vs-static FHN contrast under `onset = 1` (it does not directly test `onset = 1` vs `onset = 0` on `T4`), and `M6` is right-censored at the `80-tu` window ceiling on `19/20` seeds (`79.58 tu` is a lower bound). "
        "All `±` values denote across-seed SD (`ddof = 1`); all `20` fresh seeds included."
    )
    lines.append("")
    lines.append("| Arm (`361–380`, `n = 20`) | Distinct | Ext `-8` (`ITI/Pre/Re/FR`) | `-10` Filing Steps | Match Retries (cfg) | `T2 D→A` (`== 0`) | `T2 J12` (`Mean ± SD`) | `T2 Jpg7.5` (`Mean ± SD`) | `T4 80-tu` Last-Lit (`tu`, cap `80`) | `T4 ≥ 60 tu` | `T4` Reg / Mouth Hops |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    s1_off = sg1["SG1_OnsetOFF_T2"]
    s1_on = sg1["SG1_OnsetON_T2"]
    s1_t4m5 = sg1["SG1_OnsetON_T4_M5"]
    s1_t4m6 = sg1["SG1_OnsetON_T4_M6"]
    lines.append(
        f"| `SG1_OnsetOFF_T2` (`A4c`-style, `onset=0`) | `{s1_off['n_distinct_homes']}/20` | "
        f"`{s1_off['ext_minus8_iti_total']}/{s1_off['ext_minus8_precue_total']}/{s1_off['ext_minus8_rerace_total']}/{s1_off['ext_minus8_freeroll_total']}` | "
        f"`{s1_off['mean_ext_filing_suppress_steps']:.1f}` | `{s1_off['match_retries_total']}` | "
        f"`{s1_off['cross_ep_D_to_A_norm']['mean']:.4f}` (`{s1_off['D_to_A_exact_zero_count']}/20`) | "
        f"`{fmt_pct(s1_off['joint_exact_12tu']['mean'])} ± {fmt_pct(s1_off['joint_exact_12tu']['sd_ddof1'])}` | "
        f"`{fmt_pct(s1_off['joint_exact_post_gate_7_5tu']['mean'])} ± {fmt_pct(s1_off['joint_exact_post_gate_7_5tu']['sd_ddof1'])}` | — | — | — |"
    )
    lines.append(
        f"| `SG1_OnsetON_T2` (`onset=1, refrac=6`) | `{s1_on['n_distinct_homes']}/20` | "
        f"`{s1_on['ext_minus8_iti_total']}/{s1_on['ext_minus8_precue_total']}/{s1_on['ext_minus8_rerace_total']}/{s1_on['ext_minus8_freeroll_total']}` | "
        f"`{s1_on['mean_ext_filing_suppress_steps']:.1f}` | `{s1_on['match_retries_total']}` | "
        f"`{s1_on['cross_ep_D_to_A_norm']['mean']:.4f}` (`{s1_on['D_to_A_exact_zero_count']}/20`) | "
        f"`{fmt_pct(s1_on['joint_exact_12tu']['mean'])} ± {fmt_pct(s1_on['joint_exact_12tu']['sd_ddof1'])}` | "
        f"`{fmt_pct(s1_on['joint_exact_post_gate_7_5tu']['mean'])} ± {fmt_pct(s1_on['joint_exact_post_gate_7_5tu']['sd_ddof1'])}` | — | — | — |"
    )
    lines.append(
        f"| `SG1_OnsetON_T4_M5` (`onset=1, refrac=5`) | `{s1_t4m5['n_distinct_homes']}/20` | "
        f"`0/0/0/0` (`tot={s1_t4m5['ext_minus8_total']}`) | `{s1_t4m5['mean_ext_filing_suppress_steps']:.1f}` | `{s1_t4m5['match_retries_total']}` | — | — | — | "
        f"`{s1_t4m5['t4_80tu_last_lit_tu']['mean']:.2f} ± {s1_t4m5['t4_80tu_last_lit_tu']['sd_ddof1']:.2f}` | "
        f"`{fmt_pct(s1_t4m5['t4_80tu_ge_60tu_rate']['mean'])}` | "
        f"`{s1_t4m5['t4_80tu_coherent_reg_hops']['mean']:.2f}` / `{s1_t4m5['t4_80tu_coherent_mouth_hops']['mean']:.2f}` |"
    )
    lines.append(
        f"| `SG1_OnsetON_T4_M6` (`onset=1, refrac=6`) | `{s1_t4m6['n_distinct_homes']}/20` | "
        f"`0/0/0/0` (`tot={s1_t4m6['ext_minus8_total']}`) | `{s1_t4m6['mean_ext_filing_suppress_steps']:.1f}` | `{s1_t4m6['match_retries_total']}` | — | — | — | "
        f"`{s1_t4m6['t4_80tu_last_lit_tu']['mean']:.2f} ± {s1_t4m6['t4_80tu_last_lit_tu']['sd_ddof1']:.2f}` | "
        f"`{fmt_pct(s1_t4m6['t4_80tu_ge_60tu_rate']['mean'])}` | "
        f"`{s1_t4m6['t4_80tu_coherent_reg_hops']['mean']:.2f}` / `{s1_t4m6['t4_80tu_coherent_mouth_hops']['mean']:.2f}` |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 4: SG2 & SG3
    lines.append("## 4. `SG2` & `SG3`: Unified Self-Gated Continuous ODE Delayed Credit Across Distractors + `25-tu` Obs-OFF + `45-tu` Outcome Delay (`361–380`, `n = 20`)")
    lines.append("")
    lines.append(
        "**Protocol & honest control calibration (`M1`, `M3`, `M6`, `M10`):** Phase 1 familiarizes sensory keys, mouth actions (via EP), and symmetric `A→B`/`A→C` edges with `learn_ctx = False` (`W_ctx == 0.0` identically; `20/20` distinct homes; `-10` filing steps = `1500.0`; `max_wc_after_iti = "
        f"{sg23['phase1']['max_wc_after_iti_max']:.4f}`; note Phase-2 per-episode `iti_max_wc_after`/`iti_max_bc_after` were not aggregated into `results_fresh.json`). "
        f"Phase 2 clones the exact same Phase-1 body across all 4 credit arms and runs `{n_delayed_ep}` continuous-time episodes "
        f"(`Commit P/Q → X1, X2 + 25-tu obs-OFF → Probe A → Branch B/C → Post-branch distractor {{B, C}} + {post_branch_delay_tu:.0f}-tu obs-OFF delay → Scalar R ∈ {{+1, 0, -1}}`). "
        "Note on `R` (`M3`): the scoring window `[0, first_gate_open_sample + 225]` reads internal `g_roll` (`first_gate_open_sample`) to time listening, and returns `R = 0` when no branch action is spoken. "
        "Control calibrations (`M6`): (a) `NoElig_Passive` (`tau_e = 0`): the `45-tu` delay was chosen so FHN quenches fast registers before `t_outcome` (mean fast power `0.105`, worst-case single episode "
        f"`{m26d['max_fast_pow_at_outcome_noelig']:.3f}` vs `LIT_THRESHOLD = {m26d['lit_threshold']:.2f}`; `SelfGated` worst-case `{m26d['max_fast_pow_at_outcome_sg']:.3f}`), making `NoElig` effectively a no-learning control (`L2(ΔW) = 0.029`, `W_ctx_sep = -0.014`); a `tau_e` dose-response belongs in a successor study. "
        "(b) `ShuffledOutcome_ODE_Elig` (`M1`): permutes episode *context labels* (`shuf_contexts`), NOT `R`, creating `A_s ~ 2·Hypergeometric(24, 12, 12)` (`12 ± 2.5`) coincidental agreements (bimodal conservative control: `8` seeds `≥ 75%`, `3` seeds `≤ 8.3%`, `6` exact ties; `51%` larger update norm `0.332` vs `0.220` — NOT matched in update norm; only `∫g_self` and fast power at outcome are matched). "
        f"(c) `MidDelay_WC_Reset` (`SG3b`, `S3`): zeroes `org.wc[:] = 0.0` mid-delay on the trained `SelfGated` body (`W_ctx_sep = +0.983`); because `W_ctx` couples only via `wc`, this confirms no residual `slow_bell` or fast-trace channel carries context (`MidDelay_WC_Reset == NoElig` identically on `{m26d['mid_wc_reset_eq_noelig_count']}/20` seeds). "
        "(d) `Ungated_Continuous_ODE_Elig` (`S1`): tests robustness against a targeted post-branch `{B, C}` distractor and mixes gating with trace normalization (`elig_ungated_kappa = 1/38`, `L2(ΔW) = 0.410` vs `0.220`). "
        "(e) `S2` (`SelfGated` vs `PreLearning_Base`) is confounded with `24` episodes of elapsed continuous-clock time (`NoElig` is the time-matched baseline), and `200-tu` inter-episode spacing gives `e_ctx` carryover `exp(-200/38) ≈ 0.5%` (not a multi-episode stress test)."
    )
    lines.append("")
    lines.append("| Arm (`361–380`, `n = 20`) | Role | Held-Out Dist+25tu Joint (`Mean ± SD`) | Hub Exit Rate | Acc Given Exit (`Mean ± SD`) | `X1,X2` Cap | `wc` at Rel | Train `W_ctx` Sep | Train `L2(ΔW)` | `∫g_self` (Roll / Dist) | Fast Pow @ Outcome (Mean / Max) |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")

    def _sg23_row(label: str, role: str, ev: dict, tr: dict | None, *, wsep_override: str | None = None, show_gself: bool = True) -> str:
        if wsep_override is not None:
            wsep = wsep_override
        else:
            wsep = f"`{tr['W_ctx_sep']['mean']:+.3f}`" if tr else "`0.000`"
        un = f"`{tr['mean_upd_norm']['mean']:.3f}`" if tr else "—"
        if tr and show_gself:
            gs = f"`{tr['mean_g_self_roll']['mean']:.2f}` / `{tr['mean_g_self_dist']['mean']:.2f}`"
        elif tr and not show_gself:
            gs = "— (unused)"
        else:
            gs = "—"
        fp = f"`{tr['mean_fast_pow_at_outcome']['mean']:.3f}` / `{tr['max_fast_pow_at_outcome_max']:.2f}`" if tr else "—"
        return (
            f"| `{label}` | {role} | "
            f"`{fmt_pct(ev['joint_acc']['mean'])} ± {fmt_pct(ev['joint_acc']['sd_ddof1'])}` | "
            f"`{fmt_pct(ev['hub_exit_rate']['mean'])}` | "
            f"`{fmt_pct(ev['acc_given_exit']['mean'])} ± {fmt_pct(ev['acc_given_exit']['sd_ddof1'])}` | "
            f"`{fmt_pct(ev['distractor_capture_rate']['mean'])}` | "
            f"`{ev['mean_wc_at_release']['mean']:.3f}` | {wsep} | {un} | {gs} | {fp} |"
        )

    sg_wsep = sg23["SelfGated_ODE_Elig"]["train"]["W_ctx_sep"]["mean"]
    lines.append(_sg23_row("PreLearning_Base", "Untrained Phase-1 base (`W_ctx = 0`)", sg23["PreLearning_Base"]["eval"], None))
    lines.append(_sg23_row("SelfGated_ODE_Elig", "Primary (`elig=1`, internal `g_self(t)`)", sg23["SelfGated_ODE_Elig"]["eval"], sg23["SelfGated_ODE_Elig"]["train"], show_gself=True))
    lines.append(_sg23_row("NoElig_Passive", "`SG2` control (`tau_e = 0`, no-learning regime)", sg23["NoElig_Passive"]["eval"], sg23["NoElig_Passive"]["train"], show_gself=False))
    lines.append(_sg23_row("ShuffledOutcome_ODE_Elig", "`SG3a` control (permuted context labels `shuf_contexts`)", sg23["ShuffledOutcome_ODE_Elig"]["eval"], sg23["ShuffledOutcome_ODE_Elig"]["train"], show_gself=True))
    lines.append(_sg23_row("MidDelay_WC_Reset", "`SG3b` eval ablation (`org.wc[:]=0` on `SelfGated` body)", sg23["SelfGated_ODE_Elig"]["eval_mid_wc_reset"], None, wsep_override=f"`{sg_wsep:+.3f}` (same body)"))
    lines.append(_sg23_row("Ungated_Continuous_ODE_Elig", "`S1` self-gate ablation (`g_self ≡ 1`, `kappa=1/38`)", sg23["Ungated_Continuous_ODE_Elig"]["eval"], sg23["Ungated_Continuous_ODE_Elig"]["train"], show_gself=False))
    lines.append("")
    sil_in = sg23["SelfGated_ODE_Elig"]["eval_silent50"]
    sil_ab = sg23["SelfGated_ODE_Elig"]["eval_silent50_mid_wc_reset"]
    lines.append(
        f"**Secondary Silent `50-tu` Obs-OFF Retention (`S5`, learned `SelfGated_ODE_Elig`):** "
        f"Intact **`{fmt_pct(sil_in['joint_acc']['mean'])} ± {fmt_pct(sil_in['joint_acc']['sd_ddof1'])}`** (`wc` at release `{sil_in['mean_wc_at_release']['mean']:.3f}`) "
        f"vs Mid-Delay `wc = 0` Reset **`{fmt_pct(sil_ab['joint_acc']['mean'])} ± {fmt_pct(sil_ab['joint_acc']['sd_ddof1'])}`** (`wc` at release `{sil_ab['mean_wc_at_release']['mean']:.3f}`; "
        f"diff `{fmt_pp(recomp['S5::silent50_joint::SelfGated_Intact_vs_MidDelayWCReset']['mean_diff'])}`, Holm `p = {holm_sec_w['S5::silent50_joint::SelfGated_Intact_vs_MidDelayWCReset']['holm_adj_p']:.2e}`)."
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 5: SG4 Deterministic Invariants + Pass/Fail + Exploratory Post-Hoc Diagnosis (C1, M4, M7)
    lines.append("## 5. `SG4`: Deterministic Invariant Audit (`361–380`, `20/20` Seeds — **FAILED on Seed `371`**)")
    lines.append("")
    lines.append(
        "**Window-separation disclosure (`C1`, `M4`, `M7`):** `max rEP`, `max oEP`, and `max Gate (Enc/EP)` come from `carving_stats`, which covers **training EP windows only** (`present_cue → ep_measure_and_write`, `880/880` training EP windows on `SG23`). "
        "By contrast, `max EP Grad Rel Err` comes from a separate **end-of-training `ep_measure` audit probe** whose own `max_o` was discarded by `run_d413.py` (`ga, _, _, _ = cl_a.ep_measure(...)`). "
        "Furthermore, in `ep_measure`, `ctx_gain = 0`, `ctx_plasticity = 0`, and `W_ctx = 0`, so the active-vs-frozen EP audit tests ONLY `refrac` and `onset` (while `wc`, `bc`, `e_ctx` are structurally decoupled from EP). "
        "`Teleports = 0` applies strictly to **continuous-clock training and evaluation arms**; isolated home-labelling probes (`cl_p`, `cl_p4`) use `continuous_clock = False` (`21` phase sets/seed = `420` total) with `refrac=0, wc=0, bc=0, onset=1` (including for `OnsetOFF`)."
    )
    lines.append("")
    lines.append("| Audited Component (`361–380`, `n = 20`) | Ext `-8` (`ITI/Pre/Re/FR`) | Match Retries (cfg) | Train-EP `max rEP` | Train-EP `max oEP` | Train-EP `max Gate` | Audit-Probe `max EP Grad Rel Err` | `max e2e ΔC` | `max Herm Err` | Cont-Clock Teleports | Rail Hits | `SG4` Gate |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|")
    lines.append(
        f"| `SG1_OnsetON_T2` (`onset=1, refrac=6`) | `{s1_on['ext_minus8_iti_total']}/{s1_on['ext_minus8_precue_total']}/{s1_on['ext_minus8_rerace_total']}/{s1_on['ext_minus8_freeroll_total']}` | "
        f"`{s1_on['match_retries_total']}` | `{s1_on['max_refrac_inh_during_ep_max']}` | `{s1_on['max_onset_pulse_during_ep_max']}` | "
        f"`{s1_on['max_gate_during_encode_ep_max']}` | `{s1_on['max_ep_grad_rel_err']}` (`20/20 == 0`) | `{s1_on['max_e2e_C_diff_vs_zero']:.3e}` | "
        f"`{s1_on['max_hermiticity_error']:.3e}` | `{s1_on['phase_teleports_total']}` | `{s1_on['rail_hits_hidden_total']}` | PASS |"
    )
    lines.append(
        f"| `SG1_OnsetON_T4_M6` (`onset=1, refrac=6`) | `0/0/0/0` (`tot={s1_t4m6['ext_minus8_total']}`) | "
        f"`{s1_t4m6['match_retries_total']}` | `{s1_t4m6['max_refrac_inh_during_ep_max']}` | `{s1_t4m6['max_onset_pulse_during_ep_max']}` | "
        f"`{s1_t4m6['max_gate_during_encode_ep_max']}` | `{s1_t4m6['max_ep_grad_rel_err']}` (`20/20 == 0`) | `{s1_t4m6['max_e2e_C_diff_vs_zero']:.3e}` | "
        f"`{s1_t4m6['max_hermiticity_error']:.3e}` | `{s1_t4m6['phase_teleports_total']}` | `{s1_t4m6['rail_hits_hidden_total']}` | PASS |"
    )
    p1 = sg23["phase1"]
    lines.append(
        f"| `SG23_Unified` (`onset=1, refrac=6, wc=1, bc=1, elig=1`) | `{p1['ext_minus8_iti_total']}/{p1['ext_minus8_precue_total']}/{p1['ext_minus8_rerace_total']}/{p1['ext_minus8_freeroll_total']}` | "
        f"`{p1['match_retries_total']}` | `{p1['max_refrac_inh_during_ep_max']}` | `{p1['max_onset_pulse_during_ep_max']}` | "
        f"`{p1['max_gate_during_encode_ep_max']}` | **`{p1['max_ep_grad_rel_err']:.3e}`** (`19/20 == 0`; seed `371`) | `{p1['max_e2e_C_diff_vs_zero']:.3e}` | "
        f"`{p1['max_hermiticity_error']:.3e}` | `{sg4['all_arms_phase_teleports_total']}` (cont-clock) | `{sg4['all_arms_rail_hits_hidden_total']}` (all arms) | **FAIL** |"
    )
    lines.append("")
    lines.append("### 5.1 Post-Hoc Diagnosis (Exploratory; Does Not Alter Preregistered `PARTIAL (SG4 FAIL)` Verdict)")
    lines.append("")
    lines.append(
        f"Archived read-only diagnostic [`exploratory_seed371_diag.py`](file://{diag_py_p}) (SHA-256 `{sha256_file(diag_py_p)[:12]}…`) → [`exploratory_seed371_diag.json`](file://{diag_p}) (SHA-256 `{sha256_file(diag_p)[:12]}…`):"
    )
    lines.append(
        f"1. **Root cause on seed `371` (`C1`, `M7`):** On `{m7d['n_mismatched_last_pair_2_4']}/20` seeds (`{m7d['mismatched_seeds']}`), Phase 1b's final block ended on pair `(2, 4)` (`cues[4] = C`), while the hardcoded end-of-training EP probe called `ep_measure(cues[3], ...)` (`B`) directly with `reg_ep = argmax(register_powers())` and **no preceding gap/race/tune/recall**. "
        f"On `1/11` mismatched seeds (seed `371`, where `onset_state` before the probe was `[E_sens_ema={s371['onset_state_before_probe'][0]:.3f}, r_onset={s371['onset_state_before_probe'][1]:.2e}]`), the abrupt sensory phase switch `cues[4] → cues[3]` pushed `E_sens - E_sens_ema > 0.45`, firing a transient onset inhibition `max_onset_inh = {s371['mismatched_cue3_decomposition']['all_active']['max_onset_inh']:.4f}` (`rel_err = {s371['rel_err_all_active_vs_all_frozen']:.3e}`). "
        f"Freezing ONLY `onset` (`onset_frozen_only` vs `all_frozen`) gave `rel_err = {s371['rel_err_onset_frozen_vs_all_frozen']}`, and probing the matched last cue `cues[4]` gave `max_onset_inh = {s371['matched_cue4_max_onset_inh']}` and `rel_err = {s371['matched_cue4_rel_err_active_vs_frozen']}`. "
        f"**Physical consequence:** `onset_mode = 1` can fire on an abrupt cue *phase* switch without a silent gap; it stayed identically `0.0` during training EP only because the protocol inserts `≥ 650` steps (`gap + race + tune + recall`) before EP. (Note: `T4`'s audit probe `cues4[0]` after last cue `cues4[2]` was likewise cue-mismatched on all `20/20` seeds, passing only by phase geometry. Fixing audit probes to replay actual training EP windows and return probe maxima belongs strictly in a successor preregistration on fresh seeds.)"
    )
    lines.append(
        f"2. **Zero-cost exploratory `M1` `ShuffledOutcome` context-agreement analysis (`361–380`):** Because `shuf_contexts` is an independent shuffle of `12 P + 12 Q`, per-seed coincidental agreement `A_s` out of `24` episodes averaged `{m1d['mean_agree_count']:.2f}/24` (`{100*m1d['mean_agree_frac']:.2f}%`, range `{min(x['agree_count_of_24'] for x in m1d['per_seed'])}–{max(x['agree_count_of_24'] for x in m1d['per_seed'])}`) and correlated strongly with `ShuffledOutcome` held-out accuracy (**Pearson `r = {m1d['pearson_r_agree_vs_shuf_acc']:+.4f}`**, **Spearman `ρ = {m1d['spearman_rho_agree_vs_shuf_acc']:+.4f}`, two-sided `p = {m1d['spearman_p_two_sided']:.4f}`**), confirming that high `ShuffledOutcome` seeds arose from coincidental positive credit alignment rather than credit-independent learning."
    )
    lines.append("")
    lines.append("| Seed (Exploratory `M1` & `M7`) | `P1` Last Pair (`M7` Mismatch?) | `Shuf` Agreement `A_s / 24` (`Net 2A_s-24`) | `ShufOut` Joint | `SelfGated` Joint |")
    lines.append("|---:|:---:|---:|---:|---:|")
    shuf_by_s = {x["seed"]: x for x in m1d["per_seed"]}
    for s in FRESH_SEEDS:
        lp = m7d["per_seed_last_pair"][str(s)]
        mm = "MISMATCH" + (" (FAIL)" if s == 371 else "") if lp == [2, 4] else "matched"
        sx = shuf_by_s[s]
        lines.append(
            f"| `{s}` | `{tuple(lp)}` ({mm}) | `{sx['agree_count_of_24']}/24` (`{sx['net_aligned_episodes']:+d}`) | "
            f"`{100*sx['shuffled_joint_acc']:.1f}%` | `{100*sx['selfgated_joint_acc']:.1f}%` |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 6: Full Per-Seed Fresh Breakdown (All 20 Seeds + per-seed ep_grad_rel_err)
    lines.append("## 6. Full Per-Seed Fresh Breakdown (`361–380`, All `20` Seeds — All `9` Tests & `SG4` Probes Recomputable)")
    lines.append("")
    lines.append("| Seed | `SG1 T2 J12` (`OFF / ON`) | `SG1 T2 D→A` | `T4 80-tu` (`M5 / M6 tu`, `M6 hops`) | `SG23 Homes` | `Base` | `SelfGated` (`Joint / AGE`) | `NoElig` | `ShufOut` | `MidWCReset` (`Joint / AGE`) | `Ungated` | `Sil50` (`Int / Abl`) | `EP Grad Rel Err` (`T2 / T4 / SG23`) |")
    lines.append("|---:|---:|---:|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        s = r["seed"]
        o_off = r["sg1"]["SG1_OnsetOFF_T2"]
        o_on = r["sg1"]["SG1_OnsetON_T2"]
        t4m5 = r["sg1"]["SG1_OnsetON_T4_M5"]
        t4m6 = r["sg1"]["SG1_OnsetON_T4_M6"]
        g = r["sg23"]
        d_ok = "7/7" if g["phase1"]["distinct_homes"] else f"{len(set(g['phase1']['homes']))}/7"
        e_t2 = o_on["ep_grad_rel_err_active_vs_frozen"]
        e_t4 = t4m6["ep_grad_rel_err_active_vs_frozen"]
        e_sg = g["phase1"]["ep_grad_rel_err_active_vs_frozen"]
        ep_str = f"`{e_t2:.0e} / {e_t4:.0e} / {e_sg:.2e}`" if e_sg > 0 else "`0 / 0 / 0`"
        lines.append(
            f"| `{s}` | `{100*o_off['joint_exact_12tu']:.0f}% / {100*o_on['joint_exact_12tu']:.0f}%` | "
            f"`{o_on['cross_ep_D_to_A_norm']:.3f}` | "
            f"`{t4m5['t4_80tu_last_lit_tu']:.1f} / {t4m6['t4_80tu_last_lit_tu']:.1f}`, `{t4m6['t4_80tu_coherent_reg_hops']:.1f}` | "
            f"{d_ok} | `{100*g['PreLearning_Base']['eval']['joint_acc']:.1f}%` | "
            f"`{100*g['SelfGated_ODE_Elig']['eval']['joint_acc']:.1f}% / {100*g['SelfGated_ODE_Elig']['eval']['acc_given_exit']:.1f}%` | "
            f"`{100*g['NoElig_Passive']['eval']['joint_acc']:.1f}%` | "
            f"`{100*g['ShuffledOutcome_ODE_Elig']['eval']['joint_acc']:.1f}%` | "
            f"`{100*g['SelfGated_ODE_Elig']['eval_mid_wc_reset']['joint_acc']:.1f}% / {100*g['SelfGated_ODE_Elig']['eval_mid_wc_reset']['acc_given_exit']:.1f}%` | "
            f"`{100*g['Ungated_Continuous_ODE_Elig']['eval']['joint_acc']:.1f}%` | "
            f"`{100*g['SelfGated_ODE_Elig']['eval_silent50']['joint_acc']:.1f}% / {100*g['SelfGated_ODE_Elig']['eval_silent50_mid_wc_reset']['joint_acc']:.1f}%` | "
            f"{ep_str} |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 7: Honest Remaining-Scaffold Disclosures, Dev Summary & Complete Manifest
    lines.append("## 7. Honest Remaining-Scaffold Disclosures, Dev Summary & Complete SHA-256 Artifact Manifest")
    lines.append("")
    lines.append("### 7.1 Explicit Remaining-Scaffold & Methodological Disclosures")
    lines.append(
        "1. **Silent Pre-Cue Gaps & Internal Onset Pulse (`M2`):** Removing external `-8` excitability offsets (`ext_-8 = 0/0/0/0` by config) does NOT eliminate pre-cue silent gaps: "
        f"`run_gap` still inserts `60` steps with `cue = None`, `sensory↔hidden = 0`, `mouth = 0`, and `seq_scale = 0`, providing the off→on sensory energy edge that drives the internal onset pulse "
        f"(cap `-22`, measured peak `16.79` on `T2` / `16.64` on `SG23`)."
    )
    lines.append(
        "2. **Initial Carving `-10` Filing Suppression & Unlogged Misfiles (`M2`, `M5`):** Novel-cue carving still applies `-10` excitability suppression to already-occupied registers on a cue's first encounter "
        f"(mean `{s1_on['mean_ext_filing_suppress_steps']:.1f}` steps on `T2`, `{s1_t4m6['mean_ext_filing_suppress_steps']:.1f}` on `T4`, `{p1['mean_ext_filing_suppress_steps']:.1f}` on `SG23` Phase 1). "
        "With `allow_rerace_match_retry = False`, `match_retries = 0` by configuration and silent misfiling (race winner ≠ best-matching home) is not separately counted."
    )
    lines.append(
        "3. **Two-Phase Separation & Harness-Choreographed Timing (`M2`, `M3`):** Phase 1 uses supervised EP to establish sensory keys, mouth answers, and symmetric `A→B`/`A→C` transitions (`W_ctx == 0.0`); Phase 2 learns ONLY `W_ctx` from delayed scalar `R ∈ {+1, 0, -1}`. "
        "Trial onset is aligned via `target_start_angle = π - (total_pre_release_steps + 260)·turn` so `g_roll` opens immediately after Probe `A`, per-window switches toggle mouth gain (`0` vs `2.4`), `fat_*` parameters, and Phase-2 ITI `seq_scale = 0`, "
        "and `score_branch_post_gate` reads internal `first_gate_open_sample` to bound its scoring window."
    )
    lines.append(
        "4. **Internal Self-Gate `g_self(t)` & Numerics (`M2`, `Minor 16`):** Working context `wc` and branch commitment `bc` are two separate Landau-Ginzburg double-well oscillator banks integrated via explicit Euler (`dt = 0.01`, hard clips; no `dt`-halving sensitivity run here). "
        "`bc` is driven by intrinsic rising register power flux `max(0, p_m - p_ema_m)` gated by physical pacemaker order parameter `g_roll(t)`, and `g_self(t) = Σ_m max(0, db_m/dt)` drives `e_ctx` (zero harness `g_commit` flag)."
    )
    lines.append(
        "5. **Home-Labelling Probes & Self-Attested Lock (`M4`, `M9`):** Isolated home-labelling clones (`cl_p`, `cl_p4`) use `continuous_clock = False` (`21` phase sets/seed = `420` total) and `refrac=0, wc=0, bc=0, onset=1` (including for `OnsetOFF`). "
        "`PREREG_LOCK.json`, timestamps, and run count (`1` fresh run) are locally self-attested until committed."
    )
    lines.append("")
    dev_sg1 = dev["results"]["sg1_summary"]
    dev_sg23 = dev["results"]["sg23_summary"]
    dev_sg4 = dev["results"]["sg4_invariants"]
    lines.append(
        f"### 7.2 Dev Verification Summary (`101–105`, `n = 5`, runtime `{dev['results']['runtime_seconds']:.1f}s`, locked code match = `True`)"
    )
    lines.append(
        f"- `SG1 T2 J12`: `OFF = {fmt_pct(dev_sg1['SG1_OnsetOFF_T2']['joint_exact_12tu']['mean'])}` → "
        f"`ON = {fmt_pct(dev_sg1['SG1_OnsetON_T2']['joint_exact_12tu']['mean'])}` (`D→A = {dev_sg1['SG1_OnsetON_T2']['cross_ep_D_to_A_norm']['mean']:.4f}`), "
        f"`T4 80-tu` `M5/M6 = {dev_sg1['SG1_OnsetON_T4_M5']['t4_80tu_last_lit_tu']['mean']:.1f} / {dev_sg1['SG1_OnsetON_T4_M6']['t4_80tu_last_lit_tu']['mean']:.1f} tu`."
    )
    lines.append(
        f"- `SG23`: `Base = {fmt_pct(dev_sg23['PreLearning_Base']['eval']['joint_acc']['mean'])}`, "
        f"`SelfGated = {fmt_pct(dev_sg23['SelfGated_ODE_Elig']['eval']['joint_acc']['mean'])}` "
        f"(`AGE = {fmt_pct(dev_sg23['SelfGated_ODE_Elig']['eval']['acc_given_exit']['mean'])}`), "
        f"`NoElig = {fmt_pct(dev_sg23['NoElig_Passive']['eval']['joint_acc']['mean'])}`, "
        f"`ShufOut = {fmt_pct(dev_sg23['ShuffledOutcome_ODE_Elig']['eval']['joint_acc']['mean'])}`, "
        f"`MidWCReset = {fmt_pct(dev_sg23['SelfGated_ODE_Elig']['eval_mid_wc_reset']['joint_acc']['mean'])}`, "
        f"`Ungated = {fmt_pct(dev_sg23['Ungated_Continuous_ODE_Elig']['eval']['joint_acc']['mean'])}`."
    )
    lines.append(f"- `SG4 all_invariants_pass = {dev_sg4['all_invariants_pass']}` (`ext_-8 = {dev_sg4['all_arms_ext_minus8_total']}`, `oEP = {dev_sg4['max_onset_pulse_during_ep']}`).")
    lines.append("")
    lines.append("### 7.3 Loaded Modules (`P2`, Post Key Normalization) & Complete SHA-256 Artifact Manifest")
    lines.append("")
    lines.append("| Loaded Module (`P2`) | Resolved Path | SHA-256 Digest |")
    lines.append("|---|---|---|")
    for mod_name, info in sorted(live_trace["loaded_modules"].items()):
        lines.append(f"| `{mod_name}` | `{info['path']}` | `{info['sha256']}` |")
    lines.append("")
    lines.append("| Workspace Artifact | Lock / Patch Status | SHA-256 Digest |")
    lines.append("|---|---|---|")
    manifest_rows = [
        ("seq_organism_v2_5.py", "LOCKED (exact match)"),
        ("run_d413.py", "LOCKED (exact match)"),
        ("generate_report_locked_backup.py", f"LOCKED original `generate_report.py` (`{locked_gen_sha[:12]}…`)"),
        ("generate_report.py", "POST-LOCK PATCHED (reporting-only; see `PATCH_ADDENDUM.json`)"),
        ("generate_report_patch.diff", "Unified diff (`locked_backup` → `generate_report.py`)"),
        ("PREREG_LOCK.json", "Self-attested local preregistration lock"),
        ("dev_proto_d413.py", "Dev prototype (hashed in lock)"),
        ("dev_diag_onset_bc.py", "Dev onset calibration (hashed in lock)"),
        ("results_dev.json", "Dev results `101–105` (hashed in lock)"),
        ("results_fresh.json", "Fresh results `361–380` (1 run; embeds lock SHA)"),
        ("determinism_s361_py.json", "Seed `361` determinism (`optimize=0`, MATCH=YES)"),
        ("determinism_s361_pyO.json", "Seed `361` determinism (`optimize=1`, MATCH=YES)"),
        ("exploratory_seed371_diag.py", "Post-hoc exploratory diagnostic script"),
        ("exploratory_seed371_diag.json", "Post-hoc exploratory diagnostic output"),
    ]
    for fname, status in manifest_rows:
        fp = OUT_DIR / fname
        if fp.exists():
            lines.append(f"| [`{fname}`](file://{fp}) | {status} | `{sha256_file(fp)}` |")
    lines.append(f"| [`audit_crosscheck_extract.json`](file://{OUT_DIR}/audit_crosscheck_extract.json) | Generated alongside `REPORT.md` (hash in `PATCH_ADDENDUM.json`) | *(see `PATCH_ADDENDUM.json`)* |")
    lines.append(f"| [`PATCH_ADDENDUM.json`](file://{OUT_DIR}/PATCH_ADDENDUM.json) | Post-lock reporting patch ledger (`opt0` & `opt1` report hashes) | *(self-referential; compute via `shasum -a 256`)* |")

    report_md = "\n".join(lines) + "\n"
    lint_errs = lint_markdown_tables(report_md)
    _require(len(lint_errs) == 0, f"Markdown table lint errors: {lint_errs}")

    report_path = OUT_DIR / "REPORT.md"
    report_path.write_text(report_md)

    audit_extract = {
        "study_id": "d413_self_gated_ode_credit_context",
        "verdict": verdict,
        "python_optimize_flag": int(sys.flags.optimize),
        "lock_sha256": lock_sha,
        "locked_generate_report_sha256": locked_gen_sha,
        "patched_generate_report_sha256": sha256_file(OUT_DIR / "generate_report.py"),
        "patch_diff_sha256": sha256_file(diff_p) if diff_p.exists() else None,
        "locked_at_utc": lock["locked_at_utc"],
        "fresh_started_at_utc": fresh["started_at_utc"],
        "fresh_finished_at_utc": fresh["finished_at_utc"],
        "fresh_runtime_seconds": fresh["results"]["runtime_seconds"],
        "report_sha256": sha256_file(report_path),
        "ast_bare_assert_counts": assert_counts,
        "determinism": det_summary,
        "seed_freshness": freshness,
        "git_head": head_sha,
        "git_status_core": core_git_status,
        "recomputed_tests": recomp,
        "holm_primary_wilcoxon": holm_primary_w,
        "holm_primary_sign": holm_primary_s,
        "holm_secondary_wilcoxon": holm_sec_w,
        "holm_secondary_sign": holm_sec_s,
        "sg4_invariants": sg4,
    }
    (OUT_DIR / "audit_crosscheck_extract.json").write_text(json.dumps(audit_extract, indent=2) + "\n")
    print(f"REPORT WRITTEN -> {report_path} (sha256={sha256_file(report_path)}, verdict={verdict})", flush=True)


if __name__ == "__main__":
    main()
