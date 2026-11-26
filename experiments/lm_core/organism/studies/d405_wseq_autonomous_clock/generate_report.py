"""
Independent Report & Audit Manifest Generator for d405_wseq_autonomous_clock (v2.3, Final Sign-Off)
====================================================================================================

STRICT STATISTICAL INDEPENDENCE & PYTHON -O SAFETY:
  - Performs zero direct imports from `run_v2_3.py` or `seq_organism_v2_3.py` for any
    statistical computation or summary aggregation. (Both frozen modules are imported
    solely inside an isolated subprocess in `run_live_p2_import_check` to record the
    live resolved paths and SHA-256 digests of `lm_core` files.)
  - All verification checks use explicit `check(...)` -> `RuntimeError` (never `assert`),
    so running under `python3 -O` cannot silently strip any check.
  - Recomputes EVERY arm mean, across-seed SD, 95% t-CI, distinct-home count, teleport /
    clamp / retry total, `max e2e |ΔC|` (separately for `iti_seq_scale = 0` vs live-ITI arms),
    `max_refrac_inh_during_ep` (all 10 homeostat arms), `max_refrac_inh_during_roll` (all 6 T2
    homeostat arms that log it), and all 22 preregistered paired tests directly from raw
    per-seed JSON records.
  - Cross-checks all 22 exact two-sided Wilcoxon signed-rank p-values using THREE paths:
      (1) Independent DP over doubled average ranks (Pratt=False);
      (2) Completely independent brute-force 2^m exact sign-flip permutation enumeration
          using `scipy.stats.rankdata` (all 22/22 tests, zero DP);
      (3) `scipy.stats.wilcoxon(..., method='exact')` on all tie-free tests.
    Plus `scipy.stats.binomtest` on all 22/22 secondary sign tests and independent
    within-family Holm-Bonferroni adjustments.
  - Verifies PREREG_LOCK.json SHA-256, `results_dev.json["code_sha256"]` match against frozen
    code hashes (P-c / G3), Round-1 SHA-256 integrity of the 3 fresh JSON files (R4),
    lock-time vs live `lm_core` module hashes, timestamp monotonicity (locked <= started <= finished),
    shard-vs-merged record equality (20/20 seeds), bit-exact re-execution across 3 runs on 2 seeds
    (shard-0 seed 321 `python3` & `python3 -O`, shard-1 seed 322 `python3`), and 0 markdown table
    lint errors (recorded AFTER linting).
"""

from __future__ import annotations

import datetime
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.stats import binomtest, rankdata, t as student_t, wilcoxon as scipy_wilcoxon

OUT_DIR = Path("/Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock")
REPO_INTEGRATE2 = Path("/Users/parzival/workspace/foundation-lean-integrate2")
REPO_ORGANISM = Path("/Users/parzival/workspace/foundation-organism")

# Expected Round-1 SHA-256 digests of the 3 fresh result files (R4 integrity check)
ROUND1_FRESH_SHA256 = {
    "results_fresh_shard_0_of_2.json": "f1cffce246a531c0d991f1f8a764ebb5f7355dc83fef521872d4b4ab1bbb067d",
    "results_fresh_shard_1_of_2.json": "31bc95a7e3f7fc63f89f6edb1d2828232d8244e093ad4b9b5540db28eff17581",
    "results_fresh.json": "62bdf9cddd96b16098a457c0052acd261866649e71eebb11ef945addd5d94318",
}


def check(cond: bool, msg: str = "Verification check failed") -> None:
    """Explicit runtime check immune to `python3 -O` assertion stripping."""
    if not cond:
        raise RuntimeError(msg)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def parse_iso(ts: str) -> datetime.datetime:
    return datetime.datetime.fromisoformat(ts)


# =================================================================================================
# INDEPENDENT STATISTICAL ENGINE (ZERO DIRECT IMPORTS FROM run_v2_3.py OR seq_organism_v2_3.py)
# =================================================================================================
def indep_stats(vals: list[float]) -> dict:
    arr = np.asarray(vals, dtype=np.float64)
    n = int(len(arr))
    mean = float(np.mean(arr)) if n > 0 else 0.0
    sd = float(np.std(arr, ddof=1)) if n > 1 else 0.0
    t_crit = float(student_t.ppf(0.975, df=n - 1)) if n > 1 else 0.0
    ci_half = float(t_crit * sd / math.sqrt(n)) if n > 1 else 0.0
    return {
        "n": n,
        "mean": mean,
        "sd": sd,
        "ci_half": ci_half,
        "ci_low": mean - ci_half,
        "ci_high": mean + ci_half,
        "median": float(np.median(arr)) if n > 0 else 0.0,
        "min": float(np.min(arr)) if n > 0 else 0.0,
        "max": float(np.max(arr)) if n > 0 else 0.0,
    }


def indep_wilcoxon_exact_signflip(diffs: np.ndarray) -> float:
    """Brute-force exact 2^m sign-flip permutation enumeration over doubled average ranks (zero DP).
    Uses `scipy.stats.rankdata` independently of the DP ranker and materializes all 2^m subset sums.
    """
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    # Round at 1e-12 before rankdata to eliminate IEEE-754 subtraction dust (e.g. 0.3-0.1 vs 0.8-0.6)
    ranks = rankdata(np.round(np.abs(nz), 12), method="average")
    r2 = np.rint(2.0 * ranks).astype(np.int64)
    s_tot = int(np.sum(r2))
    w_obs2 = int(np.sum(r2[nz > 0.0]))
    dev_obs2 = abs(2 * w_obs2 - s_tot)

    m1 = m // 2
    left = np.array([0], dtype=np.int64)
    for w in r2[:m1]:
        left = np.concatenate([left, left + w])
    right = np.array([0], dtype=np.int64)
    for w in r2[m1:]:
        right = np.concatenate([right, right + w])
    all_sums = left[:, None] + right[None, :]
    check(all_sums.size == (1 << m), f"Expected 2^{m} patterns, got {all_sums.size}")
    extreme = int(np.sum(np.abs(2 * all_sums - s_tot) >= dev_obs2))
    return float(extreme) / float(1 << m)


def indep_wilcoxon_exact_dp(diffs: np.ndarray) -> tuple[float, float, float | None, bool]:
    """Exact two-sided Wilcoxon signed-rank p (Pratt=False, zero diffs dropped, ties averaged).
    Returns (p_dp, p_signflip_2pow_m, p_scipy_if_tie_free_else_None, has_ties).
    """
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0, 1.0, None, False

    abs_nz = np.abs(nz)
    idx_sort = np.argsort(abs_nz)
    ranks = np.zeros(m, dtype=np.float64)
    has_ties = False
    i = 0
    while i < m:
        j = i
        while j + 1 < m and abs(abs_nz[idx_sort[j + 1]] - abs_nz[idx_sort[i]]) <= 1e-12:
            j += 1
        if j > i:
            has_ties = True
        avg_r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[idx_sort[k]] = avg_r
        i = j + 1

    doubled = [int(round(2.0 * float(r))) for r in ranks]
    total_r2 = sum(doubled)
    w_pos2 = sum(doubled[k] for k in range(m) if nz[k] > 0.0)
    obs_dev2 = abs(2 * w_pos2 - total_r2)

    dp = np.zeros(total_r2 + 1, dtype=object)
    dp[0] = 1
    cap = 0
    for r in doubled:
        cap += r
        for s in range(cap, r - 1, -1):
            dp[s] = dp[s] + dp[s - r]

    tail_cnt = sum(int(dp[s]) for s in range(total_r2 + 1) if dp[s] and abs(2 * s - total_r2) >= obs_dev2)
    p_dp = float(tail_cnt) / float(1 << m)

    # Brute-force 2^m exact sign-flip permutation cross-check (G4)
    p_sf = indep_wilcoxon_exact_signflip(diffs)
    check(abs(p_sf - p_dp) < 1e-12, f"Wilcoxon DP vs 2^m sign-flip mismatch: {p_dp} vs {p_sf}")

    p_scipy = None
    if not has_ties:
        p_scipy = float(scipy_wilcoxon(nz, zero_method="wilcox", alternative="two-sided", method="exact").pvalue)
        check(abs(p_scipy - p_dp) < 1e-10, f"Wilcoxon DP vs scipy mismatch: {p_dp} vs {p_scipy}")

    return p_dp, p_sf, p_scipy, has_ties


def indep_paired_test(treat: list[float], ctrl: list[float]) -> dict:
    a = np.asarray(treat, dtype=np.float64)
    b = np.asarray(ctrl, dtype=np.float64)
    diffs = a - b
    wins = int(np.sum(diffs > 1e-12))
    losses = int(np.sum(diffs < -1e-12))
    ties = int(len(diffs) - wins - losses)
    n_eff = wins + losses
    p_sign = 1.0 if n_eff == 0 else float(binomtest(max(wins, losses), n_eff, 0.5, alternative="two-sided").pvalue)
    p_wilc, p_sf, p_scipy, has_ties = indep_wilcoxon_exact_dp(diffs)
    st = indep_stats(diffs.tolist())
    return {
        "n_seeds": len(diffs),
        "mean_diff": st["mean"],
        "sd_diff": st["sd"],
        "ci_half": st["ci_half"],
        "ci_low": st["ci_low"],
        "ci_high": st["ci_high"],
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "wilcoxon_p": p_wilc,
        "wilcoxon_signflip_2pow_m_p": p_sf,
        "wilcoxon_scipy_tie_free_p": p_scipy,
        "has_ties": has_ties,
        "sign_p": p_sign,
    }


def indep_holm(p_dict: dict[str, float], alpha: float = 0.05) -> dict[str, dict]:
    ordered = sorted(p_dict.items(), key=lambda kv: (kv[1], kv[0]))
    m = len(ordered)
    res = {}
    prev_adj = 0.0
    still_sig = True
    for r, (name, p_raw) in enumerate(ordered):
        mult = m - r
        adj = max(prev_adj, min(1.0, p_raw * mult))
        prev_adj = adj
        thr = alpha / mult
        sig = still_sig and (p_raw <= thr)
        if not sig:
            still_sig = False
        res[name] = {
            "raw_p": p_raw,
            "holm_adj_p": adj,
            "rank": r + 1,
            "alpha_thresh": thr,
            "sig": sig,
        }
    return res


def strip_runtime(rec: dict) -> dict:
    return {k: v for k, v in rec.items() if k != "seed_runtime_seconds"}


def lint_markdown_tables(md_text: str) -> list[str]:
    errs = []
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("|"):
            tbl = []
            start_line = i + 1
            while i < len(lines) and lines[i].startswith("|"):
                tbl.append(lines[i])
                i += 1
            if len(tbl) < 3:
                errs.append(f"Line {start_line}: table has fewer than 3 lines")
                continue
            ncols = tbl[0].count("|") - 1
            if ncols < 2:
                errs.append(f"Line {start_line}: fewer than 2 columns")
            if not all(c in "|-: " for c in tbl[1]):
                errs.append(f"Line {start_line+1}: malformed separator row")
            for offset, row in enumerate(tbl):
                if not row.endswith("|"):
                    errs.append(f"Line {start_line+offset}: missing trailing pipe")
                if row.count("|") - 1 != ncols:
                    errs.append(f"Line {start_line+offset}: column count {row.count('|')-1} != {ncols}")
                for bad in ("nan", "None", "inf"):
                    if f" {bad} " in row or f"`{bad}`" in row:
                        errs.append(f"Line {start_line+offset}: forbidden token {bad}")
        else:
            i += 1
    return errs


def fmt_pct(x: float, dec: int = 1) -> str:
    return f"{100.0 * x:.{dec}f}%"


def fmt_pp(x: float, dec: int = 1, unicode_minus: bool = False) -> str:
    val = 100.0 * x
    s = f"{val:+.{dec}f} pp"
    return s.replace("-", "−") if unicode_minus else s


def fmt_ci_pp(lo: float, hi: float, dec: int = 1, unicode_minus: bool = False, suffix: str = " pp") -> str:
    slo = f"{100.0 * lo:+.{dec}f}"
    shi = f"{100.0 * hi:+.{dec}f}"
    if unicode_minus:
        slo = slo.replace("-", "−")
        shi = shi.replace("-", "−")
    return f"[{slo}, {shi}]{suffix}"


def fmt_wtl(t: dict) -> str:
    return f"{t['wins']}/{t['ties']}/{t['losses']}"


def fmt_sci(x: float) -> str:
    return "0.0" if x == 0.0 else f"{x:.3e}"


def fmt_claim_p(p: float) -> str:
    if p < 1e-3:
        s = f"{p:.1e}"
        base, exp = s.split("e")
        return f"{base}e{int(exp)}"
    if p < 1e-2:
        return f"{p:.4f}"
    return f"{p:.3f}"


def fmt_p_line(name: str, t: dict, h_w: dict, h_s: dict, *, is_pct: bool = True, role: str = "improvement", note: str = "") -> str:
    diff_str = fmt_pp(t["mean_diff"], 2) if is_pct else f"{t['mean_diff']:+.4f}"
    ci_str = fmt_ci_pp(t["ci_low"], t["ci_high"], 2) if is_pct else f"[{t['ci_low']:+.4f}, {t['ci_high']:+.4f}]"
    tag_w = "SIG" if h_w["sig"] else "ns"
    tag_s = "SIG" if h_s["sig"] else "ns"
    extra = f" — {note}" if note else ""
    return (
        f"- **`{name}`** ({role}): diff `{diff_str}` (95% CI `{ci_str}`), `{fmt_wtl(t)}`, "
        f"Wilc raw `{t['wilcoxon_p']:.6f}` (Holm `{h_w['holm_adj_p']:.6f}`, {tag_w}), "
        f"Sign raw `{t['sign_p']:.6f}` (Holm `{h_s['holm_adj_p']:.6f}`, {tag_s}){extra}"
    )


def run_live_p2_import_check(locked_at_utc: str) -> dict:
    """Spawn an isolated subprocess in OUT_DIR to record live imported lm_core & frozen files."""
    code = "\n".join([
        "import hashlib, json, sys",
        "from pathlib import Path",
        "import seq_organism_v2_3, run_v2_3",
        "out = {}",
        "for n, m in sorted(sys.modules.items()):",
        "    f = getattr(m, '__file__', None)",
        "    if not f: continue",
        "    p = Path(f).resolve()",
        "    s = str(p)",
        "    if 'lm_core' in s or 'wseq_autonomous_clock' in s:",
        "        out[n] = {'path': s, 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}",
        "print(json.dumps(out))",
    ])
    proc = subprocess.run(
        [sys.executable, "-c", code],
        cwd=str(OUT_DIR),
        capture_output=True,
        text=True,
        check=True,
    )
    loaded = json.loads(proc.stdout.strip())
    lm_mods = {k: v for k, v in loaded.items() if k == "lm_core" or k.startswith("lm_core.")}
    all_from_int2 = all(v["path"].startswith(str(REPO_INTEGRATE2) + "/") for v in lm_mods.values())
    check(all_from_int2 and len(lm_mods) >= 10, f"P2 lm_core import trace check failed: {lm_mods}")

    fo_identical = {}
    for k, v in lm_mods.items():
        if k.startswith("lm_core.organism"):
            rel = Path(v["path"]).relative_to(REPO_INTEGRATE2 / "experiments")
            fo_p = REPO_ORGANISM / "experiments" / rel
            if fo_p.exists():
                fo_identical[k] = (sha256_file(fo_p) == v["sha256"])

    head = subprocess.run(["git", "-C", str(REPO_INTEGRATE2), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    git_log_since = subprocess.run(
        ["git", "-C", str(REPO_INTEGRATE2), "log", f"--since={locked_at_utc}", "--oneline", "--", "experiments/lm_core/organism"],
        capture_output=True, text=True,
    ).stdout.strip()
    git_st_org = subprocess.run(
        ["git", "-C", str(REPO_INTEGRATE2), "status", "--short", "--", "experiments/lm_core/organism"],
        capture_output=True, text=True,
    ).stdout.strip()

    return {
        "n_lm_core_loaded": len(lm_mods),
        "all_loaded_lm_core_from_integrate2": all_from_int2,
        "foundation_organism_byte_identical_map": fo_identical,
        "all_organism_byte_identical": all(fo_identical.values()) if fo_identical else None,
        "repo_head": head,
        "git_log_organism_since_lock": git_log_since,
        "git_status_organism_live": git_st_org,
        "loaded_modules": loaded,
    }


def main():
    lock_path = OUT_DIR / "PREREG_LOCK.json"
    dev_path = OUT_DIR / "results_dev.json"
    fresh_path = OUT_DIR / "results_fresh.json"
    s0_path = OUT_DIR / "results_fresh_shard_0_of_2.json"
    s1_path = OUT_DIR / "results_fresh_shard_1_of_2.json"
    det_py_path = OUT_DIR / "determinism_py.json"
    det_pyO_path = OUT_DIR / "determinism_pyO.json"
    det_s322_path = OUT_DIR / "determinism_s322_py.json"

    for req in (lock_path, dev_path, fresh_path, s0_path, s1_path, det_py_path, det_pyO_path, det_s322_path):
        check(req.exists(), f"Missing required artifact: {req}")

    # R4: Verify exact Round-1 SHA-256 digests of the 3 fresh JSON files
    r4_fresh_hash_matches = {}
    for fname, expected_sha in ROUND1_FRESH_SHA256.items():
        actual_sha = sha256_file(OUT_DIR / fname)
        check(actual_sha == expected_sha, f"R4 fresh hash mismatch for {fname}: {actual_sha} != {expected_sha}")
        r4_fresh_hash_matches[fname] = {"expected": expected_sha, "actual": actual_sha, "match": True}

    lock = json.loads(lock_path.read_text())
    dev = json.loads(dev_path.read_text())
    fresh = json.loads(fresh_path.read_text())
    s0 = json.loads(s0_path.read_text())
    s1 = json.loads(s1_path.read_text())
    det_py = json.loads(det_py_path.read_text())
    det_pyO = json.loads(det_pyO_path.read_text())
    det_s322 = json.loads(det_s322_path.read_text())

    # 1. Verify frozen code hashes, lock hashes, AND dev embedded code_sha256 (G3 / P-c)
    lock_sha = sha256_file(lock_path)
    for fname, locked_h in lock["frozen_code_sha256"].items():
        cur_h = sha256_file(OUT_DIR / fname)
        check(cur_h == locked_h, f"Frozen code hash mismatch for {fname}")
        check(fresh["code_sha256"][fname] == locked_h, f"fresh code_sha256 mismatch for {fname}")
        check(s0["code_sha256"][fname] == locked_h, f"s0 code_sha256 mismatch for {fname}")
        check(s1["code_sha256"][fname] == locked_h, f"s1 code_sha256 mismatch for {fname}")
        check(dev["code_sha256"][fname] == locked_h, f"results_dev.json code_sha256 mismatch for {fname}")
        check(det_py["code_sha256"][fname] == locked_h, f"det_py code_sha256 mismatch for {fname}")
        check(det_pyO["code_sha256"][fname] == locked_h, f"det_pyO code_sha256 mismatch for {fname}")
        check(det_s322["code_sha256"][fname] == locked_h, f"det_s322 code_sha256 mismatch for {fname}")
    dev_code_matches_frozen = (dev["code_sha256"] == lock["frozen_code_sha256"])
    check(dev_code_matches_frozen is True, "dev code_sha256 dict != lock frozen_code_sha256")

    for tag, obj in [("fresh", fresh), ("s0", s0), ("s1", s1), ("det_py", det_py), ("det_pyO", det_pyO), ("det_s322", det_s322)]:
        check(obj["prereg_lock_sha256"] == lock_sha, f"prereg_lock_sha256 mismatch in {tag}")
    check(sha256_file(dev_path) == lock["dev_artifacts_sha256"]["results_dev.json"], "results_dev.json SHA mismatch vs lock")

    # 2. Verify timestamps (locked <= started <= finished) AND mtime ordering
    t_lock = parse_iso(lock["locked_at_utc"])
    for tag, obj in [
        ("shard_0", s0), ("shard_1", s1), ("fresh_merged", fresh),
        ("det_s321_py", det_py), ("det_s321_pyO", det_pyO), ("det_s322_py", det_s322),
    ]:
        t_st = parse_iso(obj["started_at_utc"])
        t_fn = parse_iso(obj["finished_at_utc"])
        check(t_lock <= t_st <= t_fn, f"Timestamp violation in {tag}: lock={t_lock} st={t_st} fn={t_fn}")
    check(lock_path.stat().st_mtime <= s0_path.stat().st_mtime, "mtime lock > s0")
    check(lock_path.stat().st_mtime <= s1_path.stat().st_mtime, "mtime lock > s1")
    check(lock_path.stat().st_mtime <= fresh_path.stat().st_mtime, "mtime lock > fresh")

    # 3. Verify shard-vs-merged record integrity (20/20 seeds)
    shard_by_seed = {}
    for sd in (s0, s1):
        for rec in sd["per_seed_records"]:
            s = rec["seed"]
            check(s not in shard_by_seed, f"Duplicate seed {s} across shards")
            shard_by_seed[s] = rec
    fresh_rows = fresh["results"]["per_seed"]
    fresh_seeds = [r["seed"] for r in fresh_rows]
    check(fresh_seeds == list(range(321, 341)), f"Unexpected fresh seeds: {fresh_seeds}")
    check(sorted(shard_by_seed.keys()) == fresh_seeds, "Shard seed keys != fresh seeds")
    for r in fresh_rows:
        check(r == shard_by_seed[r["seed"]], f"Shard vs merged mismatch on seed {r['seed']}")

    # 4. Deterministic re-execution verification across BOTH shards (3 runs on 2 seeds: 321 & 322)
    check(det_py["python_optimize_flag"] == 0, "det_py optimize != 0")
    check(det_pyO["python_optimize_flag"] >= 1, "det_pyO optimize < 1")
    check(det_s322["python_optimize_flag"] == 0, "det_s322 optimize != 0")
    rec_321_py = strip_runtime(det_py["seed_record"])
    rec_321_pyO = strip_runtime(det_pyO["seed_record"])
    rec_321_s0 = strip_runtime(shard_by_seed[321])
    rec_322_py = strip_runtime(det_s322["seed_record"])
    rec_322_s1 = strip_runtime(shard_by_seed[322])

    det_321_py_vs_s0 = (rec_321_py == rec_321_s0)
    det_321_pyO_vs_s0 = (rec_321_pyO == rec_321_s0)
    det_321_py_vs_pyO = (rec_321_py == rec_321_pyO)
    det_322_py_vs_s1 = (rec_322_py == rec_322_s1)
    verified_det_runs = [
        {"seed": 321, "shard": 0, "mode": "python3", "match": det_321_py_vs_s0},
        {"seed": 321, "shard": 0, "mode": "python3 -O", "match": det_321_pyO_vs_s0},
        {"seed": 322, "shard": 1, "mode": "python3", "match": det_322_py_vs_s1},
    ]
    check(all(x["match"] for x in verified_det_runs) and det_321_py_vs_pyO, "Determinism mismatch!")
    n_det_runs = len(verified_det_runs)
    det_distinct_seeds = sorted({x["seed"] for x in verified_det_runs})

    # 5. Live P2 import check & exact lock-time vs live loaded_modules hash equality
    p2_live = run_live_p2_import_check(lock["locked_at_utc"])
    check(p2_live["all_loaded_lm_core_from_integrate2"] is True, "P2 lm_core not all from integrate2")
    check(p2_live["git_log_organism_since_lock"] == "", f"git log since lock non-empty: {p2_live['git_log_organism_since_lock']}")
    check(p2_live["git_status_organism_live"] == "", f"git status organism non-empty: {p2_live['git_status_organism_live']}")
    p2_lock_vs_live_identical = (p2_live["loaded_modules"] == lock["p2_runtime_import_trace"]["loaded_modules"])
    check(p2_lock_vs_live_identical is True, "P2 live loaded_modules differs from PREREG_LOCK.json p2_runtime_import_trace!")

    # 6. Independent recomputation of ALL 22 preregistered paired tests (DP + 2^m exact sign-flip + scipy)
    rows = fresh_rows
    test_vectors = {
        # Family A1 (6 tests: 4 improvement, 2 C0 no-difference contrasts)
        "A1_clock::T2_J12::C2c_vperp_vs_C2b_unscaled": (
            [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_12tu"] for r in rows],
            [r["a1_clock"]["C2b_200tu_d399_unscaled"]["joint_exact_12tu"] for r in rows],
        ),
        "A1_clock::T2_Jpg7_5::C2c_vperp_vs_C2b_unscaled": (
            [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_post_gate_7_5tu"] for r in rows],
            [r["a1_clock"]["C2b_200tu_d399_unscaled"]["joint_exact_post_gate_7_5tu"] for r in rows],
        ),
        "A1_clock::T2_J7_5::C2c_vperp_vs_C2b_scaled_N64": (
            [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_7_5tu"] for r in rows],
            [r["a1_clock"]["C2b_200tu_scaled_N64"]["joint_exact_7_5tu"] for r in rows],
        ),
        "A1_clock::T2_J12::C2c_vperp_vs_C0": (
            [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_12tu"] for r in rows],
            [r["a1_clock"]["C0_40tu_scaffold"]["joint_exact_12tu"] for r in rows],
        ),
        "A1_clock::T2_Jpg7_5::C2c_vperp_vs_C0": (
            [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_post_gate_7_5tu"] for r in rows],
            [r["a1_clock"]["C0_40tu_scaffold"]["joint_exact_post_gate_7_5tu"] for r in rows],
        ),
        "A1_clock::T2_J12::C2d_mu9N178_vs_C2b_unscaled": (
            [r["a1_clock"]["C2d_200tu_vperp_mu9_N178"]["joint_exact_12tu"] for r in rows],
            [r["a1_clock"]["C2b_200tu_d399_unscaled"]["joint_exact_12tu"] for r in rows],
        ),
        # Family A2 (6 tests: 4 unique improvement vs C3b, 1 duplicate D->A test 6 == test 1, 1 C4 comparator contrast)
        "A2_iti::D_to_A::C5_sa_fhn_vs_C3b_unforced": (
            [r["a2_iti"]["C5_sa_fhn_200tu"]["cross_ep_D_to_A_norm"] for r in rows],
            [r["a2_iti"]["C3b_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in rows],
        ),
        "A2_iti::iti_lit_frac::C5_sa_fhn_vs_C3b_unforced": (
            [r["a2_iti"]["C5_sa_fhn_200tu"]["mean_iti_lit_frac"] for r in rows],
            [r["a2_iti"]["C3b_unforced_200tu"]["mean_iti_lit_frac"] for r in rows],
        ),
        "A2_iti::T2_J12::C5_sa_fhn_vs_C3b_unforced": (
            [r["a2_iti"]["C5_sa_fhn_200tu"]["joint_exact_12tu"] for r in rows],
            [r["a2_iti"]["C3b_unforced_200tu"]["joint_exact_12tu"] for r in rows],
        ),
        "A2_iti::T2_Jpg7_5::C5_sa_fhn_vs_C3b_unforced": (
            [r["a2_iti"]["C5_sa_fhn_200tu"]["joint_exact_post_gate_7_5tu"] for r in rows],
            [r["a2_iti"]["C3b_unforced_200tu"]["joint_exact_post_gate_7_5tu"] for r in rows],
        ),
        "A2_iti::T2_J12::C5_sa_fhn_vs_C4_trough": (
            [r["a2_iti"]["C5_sa_fhn_200tu"]["joint_exact_12tu"] for r in rows],
            [r["a2_iti"]["C4_d399_trough_200tu"]["joint_exact_12tu"] for r in rows],
        ),
        "A2_iti::D_to_A::C5_liveITI_vs_C3b_unforced": (
            [r["a2_iti"]["C5_sa_fhn_liveITI_200tu"]["cross_ep_D_to_A_norm"] for r in rows],
            [r["a2_iti"]["C3b_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in rows],
        ),
        # Family A3 (5 tests: 2 improvement vs C3b, 3 C0 no-difference contrasts)
        "A3_gen::T3_xEp_leak::C5_liveITI_vs_C3b_unforced": (
            [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["cross_ep_leak_norm"] for r in rows],
            [r["a3_gen"]["T3_C3b_unforced_200tu"]["cross_ep_leak_norm"] for r in rows],
        ),
        "A3_gen::T3_joint::C5_liveITI_vs_C3b_unforced": (
            [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["joint_exact_both"] for r in rows],
            [r["a3_gen"]["T3_C3b_unforced_200tu"]["joint_exact_both"] for r in rows],
        ),
        "A3_gen::T3_joint::C5_liveITI_vs_C0": (
            [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["joint_exact_both"] for r in rows],
            [r["a3_gen"]["T3_C0_40tu_scaffold"]["joint_exact_both"] for r in rows],
        ),
        "A3_gen::T3_hub_dwell::C5_liveITI_vs_C0": (
            [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["mean_hub_dwell_tu"] for r in rows],
            [r["a3_gen"]["T3_C0_40tu_scaffold"]["mean_hub_dwell_tu"] for r in rows],
        ),
        "A3_gen::T4_2rev::C5_liveITI_vs_C0": (
            [r["a3_gen"]["T4_C5_sa_fhn_liveITI_200tu"]["joint_ge_2rev_rate"] for r in rows],
            [r["a3_gen"]["T4_C0_40tu_scaffold"]["joint_ge_2rev_rate"] for r in rows],
        ),
        # Family A4 (5 tests: 3 no-difference free-roll clamp contrasts, 2 boundary/falsifier tests)
        "A4_clamps::T2_J12::A4a_noITI_noFR_vs_C5": (
            [r["a4_clamps"]["A4a_noITI_noFR_T2"]["joint_exact_12tu"] for r in rows],
            [r["a2_iti"]["C5_sa_fhn_liveITI_200tu"]["joint_exact_12tu"] for r in rows],
        ),
        "A4_clamps::T3_joint::A4a_noITI_noFR_vs_C5": (
            [r["a4_clamps"]["A4a_noITI_noFR_T3"]["joint_exact_both"] for r in rows],
            [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["joint_exact_both"] for r in rows],
        ),
        "A4_clamps::T4_2rev::A4a_noITI_noFR_vs_C5": (
            [r["a4_clamps"]["A4a_noITI_noFR_T4"]["joint_ge_2rev_rate"] for r in rows],
            [r["a3_gen"]["T4_C5_sa_fhn_liveITI_200tu"]["joint_ge_2rev_rate"] for r in rows],
        ),
        "A4_clamps::T2_retries::A4b_zero8_vs_A4a_noITI_noFR": (
            [float(r["a4_clamps"]["A4b_zero_ext8_with_retry_T2"]["rerace_match_retry_count"]) for r in rows],
            [float(r["a4_clamps"]["A4a_noITI_noFR_T2"]["rerace_match_retry_count"]) for r in rows],
        ),
        "A4_clamps::T2_J12::A4c_no_retry_vs_A4a_noITI_noFR": (
            [r["a4_clamps"]["A4c_zero_ext8_no_retry_T2"]["joint_exact_12tu"] for r in rows],
            [r["a4_clamps"]["A4a_noITI_noFR_T2"]["joint_exact_12tu"] for r in rows],
        ),
    }

    locked_tests = set()
    for fam, info in lock["declared_holm_families"].items():
        locked_tests.update(info["members"])
    check(set(test_vectors.keys()) == locked_tests, "test_vectors keys != locked_tests")
    check(set(fresh["results"]["paired_tests"].keys()) == locked_tests, "fresh paired_tests keys != locked_tests")

    # Verify A2 test 6 exact vector duplication of A2 test 1
    a2_t6_duplicates_t1 = (
        test_vectors["A2_iti::D_to_A::C5_liveITI_vs_C3b_unforced"]
        == test_vectors["A2_iti::D_to_A::C5_sa_fhn_vs_C3b_unforced"]
    )
    check(a2_t6_duplicates_t1 is True, "Expected A2 test 6 to duplicate A2 test 1")

    indep_tests = {}
    for k, (vt, vc) in test_vectors.items():
        it = indep_paired_test(vt, vc)
        indep_tests[k] = it
        ref = fresh["results"]["paired_tests"][k]
        check(abs(it["mean_diff"] - ref["mean_diff"]) < 2e-6, f"mean_diff mismatch on {k}")
        check(abs(it["ci_half"] - ref["ci95_diff_half"]) < 2e-6, f"ci_half mismatch on {k}")
        check((it["wins"], it["ties"], it["losses"]) == (ref["wins"], ref["ties"], ref["losses"]), f"W/T/L mismatch on {k}")
        check(abs(it["wilcoxon_p"] - ref["exact_wilcoxon_p_two_sided"]) < 2e-8, f"wilc mismatch on {k}")
        check(abs(it["wilcoxon_signflip_2pow_m_p"] - ref["exact_wilcoxon_p_two_sided"]) < 2e-8, f"signflip mismatch on {k}")
        check(abs(it["sign_p"] - ref["exact_sign_p_two_sided"]) < 2e-8, f"sign mismatch on {k}")

    indep_holm_w = {}
    indep_holm_s = {}
    for fam in ("A1_clock", "A2_iti", "A3_gen", "A4_clamps"):
        members = lock["declared_holm_families"][fam]["members"]
        hw = indep_holm({k: indep_tests[k]["wilcoxon_p"] for k in members})
        hs = indep_holm({k: indep_tests[k]["sign_p"] for k in members})
        indep_holm_w[fam] = hw
        indep_holm_s[fam] = hs
        ref_hw = fresh["results"]["holm_families"][fam]["holm_wilcoxon_primary"]
        ref_hs = fresh["results"]["holm_families"][fam]["holm_sign_secondary"]
        for k in members:
            check(abs(hw[k]["holm_adj_p"] - ref_hw[k]["holm_adj_p"]) < 2e-8, f"Holm wilc mismatch on {k}")
            check(hw[k]["sig"] == ref_hw[k]["significant_at_0_05"], f"Holm wilc sig mismatch on {k}")
            check(abs(hs[k]["holm_adj_p"] - ref_hs[k]["holm_adj_p"]) < 2e-8, f"Holm sign mismatch on {k}")
            check(hs[k]["sig"] == ref_hs[k]["significant_at_0_05"], f"Holm sign sig mismatch on {k}")

    # 7. Independently recompute arm summaries directly from raw per_seed rows
    def recomp_t2(block: str, arm: str) -> dict:
        sub = [r[block][arm] for r in rows]
        out = {
            "n_distinct": sum(1 for x in sub if x["distinct_homes"]),
            "tele_total": sum(x["phase_teleports_total"] for x in sub),
            "max_dC": max(x["e2e_C_max_diff_vs_zero"] for x in sub),
            "max_herm": max(x["hermiticity_error"] for x in sub),
            "max_rEP": max(x["max_refrac_inh_during_ep"] for x in sub),
            "max_rRoll": max(x["max_refrac_inh_during_roll"] for x in sub),
            "max_epErr": max(x["ep_grad_rel_err_active_vs_frozen"] for x in sub),
            "max_cue_g": max(x["max_cue_gate"] for x in sub),
            "n_seeds_cue_g_pos": sum(1 for x in sub if x["max_cue_gate"] > 0.0),
            "gated_pk": max(x["gated_peak_unit_amp"] for x in sub),
            "rail_hits": sum(x["rail_hits_hidden"] for x in sub),
            "n_da_zero": sum(1 for x in sub if x["cross_ep_D_to_A_norm"] == 0.0),
            "n_da_nonzero": sum(1 for x in sub if x["cross_ep_D_to_A_norm"] > 0.0),
            "clmp_iti": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_iti"] for x in sub])),
            "clmp_pre": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_precue"] for x in sub])),
            "clmp_rer": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_rerace"] for x in sub])),
            "clmp_fr": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_freeroll"] for x in sub])),
            "clmp_fil": float(np.mean([x["clamp_stats_total"]["ext_filing_suppress_steps"] for x in sub])),
        }
        for m in (
            "mean_iti_lit_frac", "mean_quench_tu", "fwd_mean", "cross_ep_D_to_A_norm",
            "joint_exact_7_5tu", "joint_exact_12tu", "joint_exact_post_gate_7_5tu",
            "reg_exact_12tu", "mouth_exact_12tu", "mean_first_gate_open_tu",
            "sd_first_gate_open_tu", "mean_gate_crossings", "rerace_match_retry_count",
        ):
            out[m] = indep_stats([x[m] for x in sub])
        ref = fresh["results"][f"{block}_summary"][arm]
        check(out["n_distinct"] == ref["n_distinct_homes"], f"n_distinct mismatch on {arm}")
        check(out["tele_total"] == ref["phase_teleports_total"], f"tele_total mismatch on {arm}")
        check(abs(out["joint_exact_12tu"]["mean"] - ref["joint_exact_12tu"]["mean"]) < 2e-6, f"J12 mismatch on {arm}")
        check(abs(out["cross_ep_D_to_A_norm"]["mean"] - ref["cross_ep_D_to_A_norm"]["mean"]) < 2e-6, f"D->A mismatch on {arm}")
        return out

    def recomp_t3(block: str, arm: str) -> dict:
        sub = [r[block][arm] for r in rows]
        out = {
            "n_distinct": sum(1 for x in sub if x["distinct_homes"]),
            "tele_total": sum(x["phase_teleports_total"] for x in sub),
            "max_dC": max(x["e2e_C_max_diff_vs_zero"] for x in sub),
            "max_rEP": max(x["max_refrac_inh_during_ep"] for x in sub),
            "max_rRoll": None,  # T3 runner does not log rollout inhibition
            "gated_pk": max(x["gated_peak_unit_amp"] for x in sub),
            "rail_hits": sum(x["rail_hits_hidden"] for x in sub),
            "clmp_iti": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_iti"] for x in sub])),
            "clmp_pre": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_precue"] for x in sub])),
            "clmp_rer": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_rerace"] for x in sub])),
            "clmp_fr": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_freeroll"] for x in sub])),
            "clmp_fil": float(np.mean([x["clamp_stats_total"]["ext_filing_suppress_steps"] for x in sub])),
        }
        for m in ("mean_iti_lit_frac", "cross_ep_leak_norm", "joint_exact_both", "reg_exact_both", "mouth_exact_both", "hub_exit_correct_rate", "mean_hub_dwell_tu", "rerace_match_retry_count"):
            out[m] = indep_stats([x[m] for x in sub])
        ref = fresh["results"][f"{block}_summary"][arm]
        check(out["n_distinct"] == ref["n_distinct_homes"], f"n_distinct mismatch on {arm}")
        check(abs(out["joint_exact_both"]["mean"] - ref["joint_exact_both"]["mean"]) < 2e-6, f"joint mismatch on {arm}")
        return out

    def recomp_t4(block: str, arm: str) -> dict:
        sub = [r[block][arm] for r in rows]
        out = {
            "n_distinct": sum(1 for x in sub if x["distinct_homes"]),
            "tele_total": sum(x["phase_teleports_total"] for x in sub),
            "max_dC": max(x["e2e_C_max_diff_vs_zero"] for x in sub),
            "max_rEP": max(x["max_refrac_inh_during_ep"] for x in sub),
            "max_rRoll": None,  # T4 runner (including 40-tu persistence probe) does not log rollout inhibition
            "gated_pk": max(x["gated_peak_unit_amp"] for x in sub),
            "rail_hits": sum(x["rail_hits_hidden"] for x in sub),
            "clmp_iti": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_iti"] for x in sub])),
            "clmp_pre": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_precue"] for x in sub])),
            "clmp_rer": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_rerace"] for x in sub])),
            "clmp_fr": float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_freeroll"] for x in sub])),
            "clmp_fil": float(np.mean([x["clamp_stats_total"]["ext_filing_suppress_steps"] for x in sub])),
        }
        for m in ("mean_iti_lit_frac", "joint_ge_2rev_rate", "reg_ge_2rev_rate", "mouth_ge_2rev_rate", "mean_reg_fwd_hops", "mean_mouth_fwd_hops", "t4_long_40tu_last_lit_tu", "t4_long_40tu_n_states", "rerace_match_retry_count"):
            out[m] = indep_stats([x[m] for x in sub])
        ref = fresh["results"][f"{block}_summary"][arm]
        check(out["n_distinct"] == ref["n_distinct_homes"], f"n_distinct mismatch on {arm}")
        check(abs(out["joint_ge_2rev_rate"]["mean"] - ref["joint_ge_2rev_rate"]["mean"]) < 2e-6, f"2rev mismatch on {arm}")
        return out

    a1_arms = ["C0_40tu_scaffold", "C2b_200tu_d399_unscaled", "C2b_200tu_scaled_N64", "C2c_200tu_vperp_mu25", "C2d_200tu_vperp_mu9_N178"]
    a2_arms = ["C3b_unforced_200tu", "C4_d399_trough_200tu", "C5_sa_fhn_200tu", "C5_sa_fhn_liveITI_200tu", "C5_sa_fhn_260tu_invariance"]
    a1_r = {arm: recomp_t2("a1_clock", arm) for arm in a1_arms}
    a2_r = {arm: recomp_t2("a2_iti", arm) for arm in a2_arms}
    a3_r = {
        "T3_C0_40tu_scaffold": recomp_t3("a3_gen", "T3_C0_40tu_scaffold"),
        "T3_C3b_unforced_200tu": recomp_t3("a3_gen", "T3_C3b_unforced_200tu"),
        "T3_C5_sa_fhn_liveITI_200tu": recomp_t3("a3_gen", "T3_C5_sa_fhn_liveITI_200tu"),
        "T4_C0_40tu_scaffold": recomp_t4("a3_gen", "T4_C0_40tu_scaffold"),
        "T4_C3b_unforced_200tu": recomp_t4("a3_gen", "T4_C3b_unforced_200tu"),
        "T4_C5_sa_fhn_liveITI_200tu": recomp_t4("a3_gen", "T4_C5_sa_fhn_liveITI_200tu"),
    }
    a4_r = {
        "A4a_noITI_noFR_T2": recomp_t2("a4_clamps", "A4a_noITI_noFR_T2"),
        "A4a_noITI_noFR_T3": recomp_t3("a4_clamps", "A4a_noITI_noFR_T3"),
        "A4a_noITI_noFR_T4": recomp_t4("a4_clamps", "A4a_noITI_noFR_T4"),
        "A4b_zero_ext8_with_retry_T2": recomp_t2("a4_clamps", "A4b_zero_ext8_with_retry_T2"),
        "A4c_zero_ext8_no_retry_T2": recomp_t2("a4_clamps", "A4c_zero_ext8_no_retry_T2"),
    }

    # G1: Separate max |ΔC| assertions for iti_seq_scale=0 arms vs live-ITI (seq_scale=26) arms
    quiet_iti_arm_records = (
        [(k, a1_r[k]) for k in a1_arms]
        + [(k, a2_r[k]) for k in ("C3b_unforced_200tu", "C4_d399_trough_200tu", "C5_sa_fhn_200tu")]
        + [(k, a3_r[k]) for k in ("T3_C0_40tu_scaffold", "T3_C3b_unforced_200tu", "T4_C0_40tu_scaffold", "T4_C3b_unforced_200tu")]
    )
    live_iti_arm_records = (
        [(k, a2_r[k]) for k in ("C5_sa_fhn_liveITI_200tu", "C5_sa_fhn_260tu_invariance")]
        + [(k, a3_r[k]) for k in ("T3_C5_sa_fhn_liveITI_200tu", "T4_C5_sa_fhn_liveITI_200tu")]
        + [(k, a4_r[k]) for k in a4_r]
    )
    n_quiet_iti_arms = len(quiet_iti_arm_records)
    n_live_iti_arms = len(live_iti_arm_records)
    max_dC_quiet_iti = max(rec["max_dC"] for _, rec in quiet_iti_arm_records)
    max_dC_live_iti = max(rec["max_dC"] for _, rec in live_iti_arm_records)
    check(max_dC_quiet_iti == 0.0, f"Expected 0.0 max |ΔC| on iti_seq_scale=0 arms, got {max_dC_quiet_iti}")
    check(max_dC_live_iti < 1e-9, f"Unexpected large max |ΔC| on live-ITI arms: {max_dC_live_iti}")

    all_rail_hits = sum(
        [a1_r[k]["rail_hits"] for k in a1_arms]
        + [a2_r[k]["rail_hits"] for k in a2_arms]
        + [a3_r[k]["rail_hits"] for k in a3_r]
        + [a4_r[k]["rail_hits"] for k in a4_r]
    )
    check(all_rail_hits == 0, f"Expected 0 hidden rail hits, got {all_rail_hits}")

    # R3: Check EP dormancy across ALL 10 homeostat arms & rollout dormancy across ALL 6 T2 homeostat arms
    all_homeostat_arms = [
        ("a2_iti.C5_sa_fhn_200tu", a2_r["C5_sa_fhn_200tu"]),
        ("a2_iti.C5_sa_fhn_liveITI_200tu", a2_r["C5_sa_fhn_liveITI_200tu"]),
        ("a2_iti.C5_sa_fhn_260tu_invariance", a2_r["C5_sa_fhn_260tu_invariance"]),
        ("a3_gen.T3_C5_sa_fhn_liveITI_200tu", a3_r["T3_C5_sa_fhn_liveITI_200tu"]),
        ("a3_gen.T4_C5_sa_fhn_liveITI_200tu", a3_r["T4_C5_sa_fhn_liveITI_200tu"]),
        ("a4_clamps.A4a_noITI_noFR_T2", a4_r["A4a_noITI_noFR_T2"]),
        ("a4_clamps.A4a_noITI_noFR_T3", a4_r["A4a_noITI_noFR_T3"]),
        ("a4_clamps.A4a_noITI_noFR_T4", a4_r["A4a_noITI_noFR_T4"]),
        ("a4_clamps.A4b_zero_ext8_with_retry_T2", a4_r["A4b_zero_ext8_with_retry_T2"]),
        ("a4_clamps.A4c_zero_ext8_no_retry_T2", a4_r["A4c_zero_ext8_no_retry_T2"]),
    ]
    t2_homeostat_arms = [(name, rec) for name, rec in all_homeostat_arms if rec["max_rRoll"] is not None]
    check(len(all_homeostat_arms) == 10 and len(t2_homeostat_arms) == 6, "Unexpected homeostat arm counts")
    for name, rec in all_homeostat_arms:
        check(rec["max_rEP"] == 0.0, f"Non-zero max_rEP on {name}: {rec['max_rEP']}")
    for name, rec in t2_homeostat_arms:
        check(rec["max_rRoll"] == 0.0, f"Non-zero max_rRoll on {name}: {rec['max_rRoll']}")
    for arm in ("C5_sa_fhn_200tu", "C5_sa_fhn_liveITI_200tu", "C5_sa_fhn_260tu_invariance"):
        check(a2_r[arm]["max_epErr"] == 0.0, f"Non-zero max_epErr on {arm}")

    # G2 & config-derived constants
    cfg_def = fresh["config_default"]
    dt_tu = 0.01  # fixed DT in seq_organism_v2_3.py (100 steps/tu)
    n_t2_itis = 16  # run_v2_3.py eval_t2_arm calls run_iti_continuous once before each of 16 episodes
    pm_quiet_hi = float(cfg_def["pm_quiet_phase_hi"])
    pm_units_default = int(cfg_def["pm_units"])
    c0_period_tu = 2.0 * int(cfg_def["pm_half_cycle_steps"]) * dt_tu  # 2 * 2000 * 0.01 = 40 tu
    c2_period_tu = 200.0  # 2 * 10000 * 0.01
    c4_gap_enc05_tu = (2.0 * math.pi - pm_quiet_hi + 0.05) * c2_period_tu / (2.0 * math.pi)
    c4_gap_enc00_tu = (2.0 * math.pi - pm_quiet_hi + 0.00) * c2_period_tu / (2.0 * math.pi)
    measured_200tu_iti_tu_per_iti = a1_r["C2c_200tu_vperp_mu25"]["clmp_iti"] * dt_tu / float(n_t2_itis)
    # Analytic minimum timeout for refrac_mode=5 (_sa_fhn_kwargs: alpha_u=0.04, u_on=0.58)
    fhn_alpha_u = 0.04
    fhn_u_on = 0.58
    min_homeo_timeout_tu = math.log(1.0 / (1.0 - fhn_u_on)) / fhn_alpha_u

    # Verify per-seed identity of C5_sa_fhn_200tu and C5_sa_fhn_liveITI_200tu on T2 J12 & D->A
    c5_vs_c5l_j12_identical = all(
        r["a2_iti"]["C5_sa_fhn_200tu"]["joint_exact_12tu"] == r["a2_iti"]["C5_sa_fhn_liveITI_200tu"]["joint_exact_12tu"]
        for r in rows
    )
    c5_vs_c5l_da_identical = all(
        r["a2_iti"]["C5_sa_fhn_200tu"]["cross_ep_D_to_A_norm"] == r["a2_iti"]["C5_sa_fhn_liveITI_200tu"]["cross_ep_D_to_A_norm"]
        for r in rows
    )
    check(c5_vs_c5l_j12_identical and c5_vs_c5l_da_identical, "C5 vs C5_liveITI T2 J12/D->A not identical")

    # Post-hoc supporting check 1 (A2): 6 C3b collapse seeds == exact 6 largest C3b D->A seeds; 90% seeds computed dynamically
    c3b_low_j12_seeds = sorted(r["seed"] for r in rows if r["a2_iti"]["C3b_unforced_200tu"]["joint_exact_12tu"] <= 0.20 + 1e-12)
    c3b_top6_da_seeds = sorted(
        r["seed"] for r in sorted(rows, key=lambda x: x["a2_iti"]["C3b_unforced_200tu"]["cross_ep_D_to_A_norm"], reverse=True)[:6]
    )
    check(c3b_low_j12_seeds == c3b_top6_da_seeds and len(c3b_low_j12_seeds) == 6, "C3b collapse != top6 D->A")
    c3b_top6_da_min = min(r["a2_iti"]["C3b_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in rows if r["seed"] in c3b_low_j12_seeds)
    c3b_top6_da_max = max(r["a2_iti"]["C3b_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in rows if r["seed"] in c3b_low_j12_seeds)
    c3b_90_seeds = sorted(r["seed"] for r in rows if abs(r["a2_iti"]["C3b_unforced_200tu"]["joint_exact_12tu"] - 0.90) < 1e-12)
    c3b_90_da_min = min(r["a2_iti"]["C3b_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in rows if r["seed"] in c3b_90_seeds)
    c3b_90_da_max = max(r["a2_iti"]["C3b_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in rows if r["seed"] in c3b_90_seeds)

    # Post-hoc supporting check 2 (A4): 16 seeds with retries > 0 in A4b == exact 16 seeds that lost J12 in A4c
    a4b_pos_retry_seeds = sorted(r["seed"] for r in rows if r["a4_clamps"]["A4b_zero_ext8_with_retry_T2"]["rerace_match_retry_count"] > 0)
    a4b_zero_retry_seeds = sorted(r["seed"] for r in rows if r["a4_clamps"]["A4b_zero_ext8_with_retry_T2"]["rerace_match_retry_count"] == 0)
    a4c_drop_seeds = sorted(
        r["seed"] for r in rows
        if r["a4_clamps"]["A4c_zero_ext8_no_retry_T2"]["joint_exact_12tu"] < r["a4_clamps"]["A4a_noITI_noFR_T2"]["joint_exact_12tu"] - 1e-12
    )
    check(a4b_pos_retry_seeds == a4c_drop_seeds and len(a4b_pos_retry_seeds) == 16, "A4b retries != A4c drops")
    a4c_zero_retry_j12 = [r["a4_clamps"]["A4c_zero_ext8_no_retry_T2"]["joint_exact_12tu"] for r in rows if r["seed"] in a4b_zero_retry_seeds]
    check(min(a4c_zero_retry_j12) >= 0.70 - 1e-12 and max(a4c_zero_retry_j12) <= 0.80 + 1e-12, "A4c zero-retry J12 out of 70-80%")

    # Family significance splits (improvement vs no-difference contrasts)
    fam_meta = {
        "A1_clock": {
            "improvement": [
                "A1_clock::T2_J12::C2c_vperp_vs_C2b_unscaled",
                "A1_clock::T2_Jpg7_5::C2c_vperp_vs_C2b_unscaled",
                "A1_clock::T2_J7_5::C2c_vperp_vs_C2b_scaled_N64",
                "A1_clock::T2_J12::C2d_mu9N178_vs_C2b_unscaled",
            ],
            "no_diff": [
                "A1_clock::T2_J12::C2c_vperp_vs_C0",
                "A1_clock::T2_Jpg7_5::C2c_vperp_vs_C0",
            ],
        },
        "A2_iti": {
            "improvement": [
                "A2_iti::D_to_A::C5_sa_fhn_vs_C3b_unforced",
                "A2_iti::iti_lit_frac::C5_sa_fhn_vs_C3b_unforced",
                "A2_iti::T2_J12::C5_sa_fhn_vs_C3b_unforced",
                "A2_iti::T2_Jpg7_5::C5_sa_fhn_vs_C3b_unforced",
                "A2_iti::D_to_A::C5_liveITI_vs_C3b_unforced",
            ],
            "no_diff": [
                "A2_iti::T2_J12::C5_sa_fhn_vs_C4_trough",
            ],
        },
        "A3_gen": {
            "improvement": [
                "A3_gen::T3_xEp_leak::C5_liveITI_vs_C3b_unforced",
                "A3_gen::T3_joint::C5_liveITI_vs_C3b_unforced",
            ],
            "no_diff": [
                "A3_gen::T3_joint::C5_liveITI_vs_C0",
                "A3_gen::T3_hub_dwell::C5_liveITI_vs_C0",
                "A3_gen::T4_2rev::C5_liveITI_vs_C0",
            ],
        },
        "A4_clamps": {
            "improvement": [
                "A4_clamps::T2_retries::A4b_zero8_vs_A4a_noITI_noFR",
                "A4_clamps::T2_J12::A4c_no_retry_vs_A4a_noITI_noFR",
            ],
            "no_diff": [
                "A4_clamps::T2_J12::A4a_noITI_noFR_vs_C5",
                "A4_clamps::T3_joint::A4a_noITI_noFR_vs_C5",
                "A4_clamps::T4_2rev::A4a_noITI_noFR_vs_C5",
            ],
        },
    }

    fam_sig_counts = {}
    for fam in ("A1_clock", "A2_iti", "A3_gen", "A4_clamps"):
        imp_sig = sum(1 for k in fam_meta[fam]["improvement"] if indep_holm_w[fam][k]["sig"])
        imp_tot = len(fam_meta[fam]["improvement"])
        nd_sig = sum(1 for k in fam_meta[fam]["no_diff"] if indep_holm_w[fam][k]["sig"])
        nd_tot = len(fam_meta[fam]["no_diff"])
        tot_sig = imp_sig + nd_sig
        tot_n = imp_tot + nd_tot
        fam_sig_counts[fam] = f"{tot_sig}/{tot_n} Holm-sig ({imp_sig}/{imp_tot} improvement/boundary sig; {nd_sig}/{nd_tot} comparator contrasts sig)"

    n_scipy_checked = sum(1 for v in indep_tests.values() if v["wilcoxon_scipy_tie_free_p"] is not None)

    det_summary = {
        "shard0_seed321_py_vs_shard0": det_321_py_vs_s0,
        "shard0_seed321_pyO_vs_shard0": det_321_pyO_vs_s0,
        "shard0_seed321_py_vs_pyO": det_321_py_vs_pyO,
        "shard1_seed322_py_vs_shard1": det_322_py_vs_s1,
        "runs_verified": n_det_runs,
        "distinct_seeds_verified": det_distinct_seeds,
        "MATCH": "YES" if (det_321_py_vs_s0 and det_321_pyO_vs_s0 and det_321_py_vs_pyO and det_322_py_vs_s1) else "NO",
    }

    # =============================================================================================
    # RENDER REPORT.md (WITH R1-R3 REPAIRED PROMOTABLE CLAIM BLOCK — DYNAMICALLY INTERPOLATED!)
    # =============================================================================================
    c0 = a1_r["C0_40tu_scaffold"]
    c2b = a1_r["C2b_200tu_d399_unscaled"]
    c2bs = a1_r["C2b_200tu_scaled_N64"]
    c2c = a1_r["C2c_200tu_vperp_mu25"]
    c2d = a1_r["C2d_200tu_vperp_mu9_N178"]

    c3b = a2_r["C3b_unforced_200tu"]
    c4 = a2_r["C4_d399_trough_200tu"]
    c5 = a2_r["C5_sa_fhn_200tu"]
    c5l = a2_r["C5_sa_fhn_liveITI_200tu"]
    c5_260 = a2_r["C5_sa_fhn_260tu_invariance"]

    t3_c0 = a3_r["T3_C0_40tu_scaffold"]
    t3_c3b = a3_r["T3_C3b_unforced_200tu"]
    t3_c5 = a3_r["T3_C5_sa_fhn_liveITI_200tu"]
    t4_c0 = a3_r["T4_C0_40tu_scaffold"]
    t4_c3b = a3_r["T4_C3b_unforced_200tu"]
    t4_c5 = a3_r["T4_C5_sa_fhn_liveITI_200tu"]

    a4a_t2 = a4_r["A4a_noITI_noFR_T2"]
    a4a_t3 = a4_r["A4a_noITI_noFR_T3"]
    a4a_t4 = a4_r["A4a_noITI_noFR_T4"]
    a4b = a4_r["A4b_zero_ext8_with_retry_T2"]
    a4c = a4_r["A4c_zero_ext8_no_retry_T2"]

    # Explicit test-level checks backing the Promotable Claim Block (including R1 CI check!)
    t_a1_j75 = indep_tests["A1_clock::T2_J7_5::C2c_vperp_vs_C2b_scaled_N64"]
    t_a1_j12 = indep_tests["A1_clock::T2_J12::C2c_vperp_vs_C2b_unscaled"]
    t_a1_jpg = indep_tests["A1_clock::T2_Jpg7_5::C2c_vperp_vs_C2b_unscaled"]
    t_a1_c2d = indep_tests["A1_clock::T2_J12::C2d_mu9N178_vs_C2b_unscaled"]
    t_a1_c0_j12 = indep_tests["A1_clock::T2_J12::C2c_vperp_vs_C0"]
    t_a1_c0_jpg = indep_tests["A1_clock::T2_Jpg7_5::C2c_vperp_vs_C0"]

    t_a2_lit = indep_tests["A2_iti::iti_lit_frac::C5_sa_fhn_vs_C3b_unforced"]
    t_a2_da = indep_tests["A2_iti::D_to_A::C5_sa_fhn_vs_C3b_unforced"]
    t_a2_j12 = indep_tests["A2_iti::T2_J12::C5_sa_fhn_vs_C3b_unforced"]
    t_a2_jpg = indep_tests["A2_iti::T2_Jpg7_5::C5_sa_fhn_vs_C3b_unforced"]
    t_a2_c4 = indep_tests["A2_iti::T2_J12::C5_sa_fhn_vs_C4_trough"]

    t_a3_leak = indep_tests["A3_gen::T3_xEp_leak::C5_liveITI_vs_C3b_unforced"]
    t_a3_j = indep_tests["A3_gen::T3_joint::C5_liveITI_vs_C3b_unforced"]
    t_a3_c0 = indep_tests["A3_gen::T3_joint::C5_liveITI_vs_C0"]
    t_a3_t4 = indep_tests["A3_gen::T4_2rev::C5_liveITI_vs_C0"]

    t_a4_t2 = indep_tests["A4_clamps::T2_J12::A4a_noITI_noFR_vs_C5"]
    t_a4_t3 = indep_tests["A4_clamps::T3_joint::A4a_noITI_noFR_vs_C5"]
    t_a4_t4 = indep_tests["A4_clamps::T4_2rev::A4a_noITI_noFR_vs_C5"]
    t_a4_ret = indep_tests["A4_clamps::T2_retries::A4b_zero8_vs_A4a_noITI_noFR"]
    t_a4_drop = indep_tests["A4_clamps::T2_J12::A4c_no_retry_vs_A4a_noITI_noFR"]

    # R1 explicit verification: exact A3 C5 vs C0 CI rounds to [-7.0, +1.0] (NOT [-7.1, +1.1])
    check(round(100.0 * t_a3_c0["ci_low"], 1) == -7.0, f"R1 check failed: lo={100.0 * t_a3_c0['ci_low']}")
    check(round(100.0 * t_a3_c0["ci_high"], 1) == 1.0, f"R1 check failed: hi={100.0 * t_a3_c0['ci_high']}")
    check(round(min_homeo_timeout_tu, 1) == 21.7, "min_homeo_timeout_tu check failed")
    check(round(measured_200tu_iti_tu_per_iti, 1) == 143.1, "measured_200tu_iti_tu_per_iti check failed")

    seq_hash8 = lock["frozen_code_sha256"]["seq_organism_v2_3.py"][:8]
    run_hash8 = lock["frozen_code_sha256"]["run_v2_3.py"][:8]
    lock_hash8 = lock_sha[:8]
    lock_ts_z = lock["locked_at_utc"].split(".")[0] + "Z"
    n_prior_files = lock["p1_prior_wseq_seed_scan"]["n_prior_json_files"]
    n_prior_seeds = len(lock["p1_prior_wseq_seed_scan"]["prior_wseq_seeds_found"])

    lines = []
    lines.append("# Wave 4 Track 4D (`d405_wseq_autonomous_clock`): Autonomous Continuous-Clock & Intrinsic Homeostatic Clearing Report")
    lines.append("")
    # Promotable Claim Block (Opus 5.5 §5 + Round-2 R1, R2, R3 fixes; dynamically interpolated from computed stats)
    lines.append("> ## Promotable Claim (preregistered; self-attested local lock; independently audited)")
    lines.append(
        f"> **`d405_wseq_autonomous_clock` (W_seq v2.3).** Continuous-time coupled-oscillator simulation; fresh seeds `321–340` (`n = 20`, disjoint from the {n_prior_seeds} seeds in {n_prior_files} prior W_seq JSON files); "
        f"frozen code `{seq_hash8}…`/`{run_hash8}…`; local lock `{lock_hash8}…` (`{lock_ts_z}`, self-attested until committed). "
        f"22 preregistered paired tests in 4 Holm families; primary exact two-sided Wilcoxon signed-rank (zero differences dropped), secondary exact sign test; all 20 seeds in every mean. "
        f"Directions and equivalence margins were not preregistered; non-significant contrasts are reported as 95% CIs, not equivalence."
    )
    lines.append(">")
    lines.append(
        f"> **A1 — Gate latency and pacemaker noise account for the 200-tu clock deficit (all 4 improvement tests Holm-significant; both C0 contrasts ns).** "
        f"With gate thresholds fixed in absolute units at `μ = 1` (`C2b`), the gate opens `{c2b['mean_first_gate_open_tu']['mean']:.2f} tu` into the roll and T2 `J12 = {fmt_pct(c2b['joint_exact_12tu']['mean'])}`. "
        f"Rescaling threshold and width to a fixed phase angle (`thresh/r = 0.032`, `width/r = 0.028`) equalizes the deterministic latency (all three such arms open at `2.0–2.2 tu`). "
        f"At `r√N = 8` (`μ = 1, N = 64`, `C2b_scaled_N64`, encode window `[0.25, 0.40]`, cue-window gate opened on `{c2bs['n_seeds_cue_g_pos']}/20` seeds): within-seed opening SD `{c2bs['sd_first_gate_open_tu']['mean']:.2f} tu`, `{c2bs['mean_gate_crossings']['mean']:.2f}` gate crossings/rollout, `J7.5 = {fmt_pct(c2bs['joint_exact_7_5tu']['mean'])}`. "
        f"At `r√N = 40` (`μ = 25, N = 64`, `C2c`, encode window `[0.05, 0.18]`, `{c2c['n_seeds_cue_g_pos']}/20` cue-window openings): SD `{c2c['sd_first_gate_open_tu']['mean']:.2f} tu`, `{c2c['mean_gate_crossings']['mean']:.2f}` crossings, `J7.5 = {fmt_pct(c2c['joint_exact_7_5tu']['mean'])}` (`{fmt_pp(t_a1_j75['mean_diff'], 1, True)}`, `{fmt_wtl(t_a1_j75)}`, Holm `p = {fmt_claim_p(indep_holm_w['A1_clock']['A1_clock::T2_J7_5::C2c_vperp_vs_C2b_scaled_N64']['holm_adj_p'])}`); "
        f"note that this `{fmt_pp(t_a1_j75['mean_diff'], 1, True)}` contrast changes two factors at once (encode window `[0.25, 0.40]` vs `[0.05, 0.18]` and `r√N = 8 → 40`). "
        f"Versus `C2b`, `μ = 25` (`C2c`) raised `J12` to `{fmt_pct(c2c['joint_exact_12tu']['mean'])}` (`{fmt_pp(t_a1_j12['mean_diff'], 1, True)}`, CI `{fmt_ci_pp(t_a1_j12['ci_low'], t_a1_j12['ci_high'], 1, True, '')}`, Holm `p = {fmt_claim_p(indep_holm_w['A1_clock']['A1_clock::T2_J12::C2c_vperp_vs_C2b_unscaled']['holm_adj_p'])}`) and gate-aligned `Jpg7.5` to `{fmt_pct(c2c['joint_exact_post_gate_7_5tu']['mean'])}` (`{fmt_pp(t_a1_jpg['mean_diff'], 1, True)}`, Holm `p = {fmt_claim_p(indep_holm_w['A1_clock']['A1_clock::T2_Jpg7_5::C2c_vperp_vs_C2b_unscaled']['holm_adj_p'])}`). "
        f"The clean equal-`r√N` comparison is `C2c` vs a second `r√N = 40` arm at lower radius and speed on the same `[0.05, 0.18]` encode window (`μ = 9, N = 178`, `C2d`), which gave `J12 = {fmt_pct(c2d['joint_exact_12tu']['mean'])}` (`{fmt_pp(t_a1_c2d['mean_diff'], 1, True)}` vs `C2b`, Holm `p = {fmt_claim_p(indep_holm_w['A1_clock']['A1_clock::T2_J12::C2d_mu9N178_vs_C2b_unscaled']['holm_adj_p'])}`; sign-test Holm `p = {fmt_claim_p(indep_holm_s['A1_clock']['A1_clock::T2_J12::C2d_mu9N178_vs_C2b_unscaled']['holm_adj_p'])}`), opening SD `{c2d['sd_first_gate_open_tu']['mean']:.2f} tu`. "
        f"Versus the teleported 40-tu scaffold `C0`: `J12 {fmt_pp(t_a1_c0_j12['mean_diff'], 1, True)}` (CI `{fmt_ci_pp(t_a1_c0_j12['ci_low'], t_a1_c0_j12['ci_high'], 1, True, '')}`), `Jpg7.5 {fmt_pp(t_a1_c0_jpg['mean_diff'], 1, True)}` (CI `{fmt_ci_pp(t_a1_c0_jpg['ci_low'], t_a1_c0_jpg['ci_high'], 1, True, '')}`). "
        f"One clock frequency, two `r√N` levels: the `r²N` combination is supported only at fixed `ω`; \"`C2b_scaled` on the `C2c` encode window\", `ω`-scaling, and \"`N = 1600` at `μ = 1`\" are untested."
    )
    lines.append(">")
    lines.append(
        f"> **A2 — A stimulus-gated intrinsic homeostat clears unforced ITIs (5/6 Holm-significant; test 6 duplicates test 1).** "
        f"A global two-variable hysteretic (FHN-type) inhibitory switch (`refrac_mode = 5`) whose update reads only body state — summed supra-threshold hidden power and sensory energy `E_sens = max(0, mean|s_j|² − 1.5)` — with no cue labels, pacemaker phase, episode index or external `−8` ITI clamp, acts as a no-sensory-input timeout: sustained hidden activity without sensory drive latches a global DOWN state that only sensory drive releases (`refrac_decay = 0`); unforced rollouts self-quench at `{t4_c5['t4_long_40tu_last_lit_tu']['mean']:.1f} ± {t4_c5['t4_long_40tu_last_lit_tu']['sd']:.1f} tu`. "
        f"On unforced ITIs it cut ITI lit fraction `{fmt_pct(c3b['mean_iti_lit_frac']['mean'])} → {fmt_pct(c5['mean_iti_lit_frac']['mean'])}` (Holm `p = {fmt_claim_p(indep_holm_w['A2_iti']['A2_iti::iti_lit_frac::C5_sa_fhn_vs_C3b_unforced']['holm_adj_p'])}`), "
        f"set cross-episode `D→A` to exactly `0` on `{c5['n_da_zero']}/20` seeds (unforced `C3b`: `{c3b['cross_ep_D_to_A_norm']['mean']:.3f}`, nonzero on `{c3b['n_da_nonzero']}/20`; Holm `p = {fmt_claim_p(indep_holm_w['A2_iti']['A2_iti::D_to_A::C5_sa_fhn_vs_C3b_unforced']['holm_adj_p'])}`), "
        f"and raised T2 `J12` `{fmt_pct(c3b['joint_exact_12tu']['mean'])} → {fmt_pct(c5['joint_exact_12tu']['mean'])}` (`{fmt_pp(t_a2_j12['mean_diff'], 1, True)}`, CI `{fmt_ci_pp(t_a2_j12['ci_low'], t_a2_j12['ci_high'], 1, True, '')}`, Holm `p = {fmt_claim_p(indep_holm_w['A2_iti']['A2_iti::T2_J12::C5_sa_fhn_vs_C3b_unforced']['holm_adj_p'])}`) "
        f"and `Jpg7.5` `{fmt_pct(c3b['joint_exact_post_gate_7_5tu']['mean'])} → {fmt_pct(c5['joint_exact_post_gate_7_5tu']['mean'])}` (Holm `p = {fmt_claim_p(indep_holm_w['A2_iti']['A2_iti::T2_Jpg7_5::C5_sa_fhn_vs_C3b_unforced']['holm_adj_p'])}`); "
        f"neither accuracy contrast is significant on the secondary sign test (Holm `p = {fmt_claim_p(indep_holm_s['A2_iti']['A2_iti::T2_J12::C5_sa_fhn_vs_C3b_unforced']['holm_adj_p'])}`). "
        f"The gain comes from the six seeds on which `C3b` collapsed (`J12 ≤ 20%`), which are exactly the six with the largest `C3b` `D→A`. "
        f"Versus this study's phase-trough clamp `C4` — which, unlike d399's, leaked (`D→A = {c4['cross_ep_D_to_A_norm']['mean']:.3f}`, nonzero on `{c4['n_da_nonzero']}/20`) — `J12 {fmt_pp(t_a2_c4['mean_diff'], 1, True)}` (CI `{fmt_ci_pp(t_a2_c4['ci_low'], t_a2_c4['ci_high'], 1, True, '')}`, ns). "
        f"During the post-training EP probe the switch stays on its inactive branch, so the homeostat contributes exactly zero inhibition and the EP gradient is bit-identical to the frozen one (`20/20`). "
        f"Leaving `seq_scale = 26` on during the ITI changed no reported outcome (max `|ΔC| = {max_dC_live_iti:.1e}`). "
        f"On a 260-tu clock (`μ` rescaled to `42.25`, homeostat unchanged, free-roll clamps also removed): `D→A = 0`, `J12 = {fmt_pct(c5_260['joint_exact_12tu']['mean'])}` (descriptive; untested, no 260-tu control)."
    )
    lines.append(">")
    lines.append(
        f"> **A3 — T3 generalization; T4 non-harm only (2/5 Holm-significant; the three C0 contrasts ns).** "
        f"T3 cross-episode leak `{t3_c3b['cross_ep_leak_norm']['mean']:.4f} → {t3_c5['cross_ep_leak_norm']['mean']:.4f}` (Holm `p = {fmt_claim_p(indep_holm_w['A3_gen']['A3_gen::T3_xEp_leak::C5_liveITI_vs_C3b_unforced']['holm_adj_p'])}`); "
        f"strict joint accuracy `{fmt_pct(t3_c3b['joint_exact_both']['mean'])} → {fmt_pct(t3_c5['joint_exact_both']['mean'])}` (`{fmt_pp(t_a3_j['mean_diff'], 1, True)}`, CI `{fmt_ci_pp(t_a3_j['ci_low'], t_a3_j['ci_high'], 1, True, '')}`, Holm `p = {fmt_claim_p(indep_holm_w['A3_gen']['A3_gen::T3_joint::C5_liveITI_vs_C3b_unforced']['holm_adj_p'])}`); "
        f"versus `C0` `{fmt_pp(t_a3_c0['mean_diff'], 1, True)}` (CI `{fmt_ci_pp(t_a3_c0['ci_low'], t_a3_c0['ci_high'], 1, True, '')}`). "
        f"T4 does not discriminate the homeostat (unforced `C3b {fmt_pct(t4_c3b['joint_ge_2rev_rate']['mean'])}`, `C5 {fmt_pct(t4_c5['joint_ge_2rev_rate']['mean'])}`, `C0 {fmt_pct(t4_c0['joint_ge_2rev_rate']['mean'])}`; `C5 − C0 = {fmt_pp(t_a3_t4['mean_diff'], 1, True)}`, CI `{fmt_ci_pp(t_a3_t4['ci_low'], t_a3_t4['ci_high'], 1, True, '')}`)."
    )
    lines.append(">")
    lines.append(
        f"> **A4 — Clamp-removal boundary (2/5 Holm-significant).** "
        f"Removing the free-roll `−8` pre-phase (training identical to `C5` by construction) left per-seed outcomes unchanged on `{t_a4_t2['ties']}/20` (T2; `{fmt_pp(t_a4_t2['mean_diff'], 1, True)}`, CI `{fmt_ci_pp(t_a4_t2['ci_low'], t_a4_t2['ci_high'], 1, True, '')}`), `{t_a4_t3['ties']}/20` (T3) and `{t_a4_t4['ties']}/20` (T4) seeds. "
        f"Also removing the within-episode pre-cue and rerace `−8` gaps (zero `−8` steps) kept T2 `J12 = {fmt_pct(a4b['joint_exact_12tu']['mean'])}` only by triggering `{a4b['rerace_match_retry_count']['mean']:.2f}` `−10` match-retry reraces per seed (vs `{a4a_t2['rerace_match_retry_count']['mean']:.0f}`; Holm `p = {fmt_claim_p(indep_holm_w['A4_clamps']['A4_clamps::T2_retries::A4b_zero8_vs_A4a_noITI_noFR']['holm_adj_p'])}`; `−10` filing steps `{a4a_t2['clmp_fil']:.0f} → {a4b['clmp_fil']:.1f}`). "
        f"With retry disabled, `J12 = {fmt_pct(a4c['joint_exact_12tu']['mean'])}` (`{fmt_pp(t_a4_drop['mean_diff'], 1, True)}`, CI `{fmt_ci_pp(t_a4_drop['ci_low'], t_a4_drop['ci_high'], 1, True, '')}`, Holm `p = {fmt_claim_p(indep_holm_w['A4_clamps']['A4_clamps::T2_J12::A4c_no_retry_vs_A4a_noITI_noFR']['holm_adj_p'])}`). "
        f"The 16 seeds that needed retries are exactly the 16 that failed without them."
    )
    lines.append(">")
    lines.append("> **Required qualifications.**")
    lines.append(f"> - Lock and timestamps are self-attested until committed; shard-time module provenance rests on clean git state, identical lock-vs-live `lm_core` module hashes (`12/12`), plus bit-exact re-execution across `{n_det_runs}` runs on `{len(det_distinct_seeds)}` seeds: shard-0 seed `321` (`python3` & `python3 -O`) and shard-1 seed `322` (`python3`).")
    lines.append("> - `E_sens` carries no labels but is stimulus-driven: it exceeds threshold only under cue drive, and stays at zero in ITIs partly because the protocol switches sensory↔hidden coupling off outside cue windows. Sensory energy levels were not logged.")
    lines.append(f"> - The homeostat is a timeout (`≥ {min_homeo_timeout_tu:.1f} tu` of lit activity to fire at `α_u = {fhn_alpha_u}`). It works here because ITIs, lengthened by the phase-locked wait (measured mean `{measured_200tu_iti_tu_per_iti:.1f} tu/ITI` across the `{n_t2_itis}` ITIs on suppressed `C2c`), far exceed it; it cannot clear 0.6-tu within-episode transitions, and it cuts off any autonomous rollout after about 30 tu. The bare 55-tu ITI and the lit-while-gate-open regime are untested.")
    lines.append(f"> - EP dormancy is verified in one probe window per seed (plus `max_refrac_inh_during_ep = 0.0` across all training EP windows in all `{len(all_homeostat_arms)}` homeostat arms, and `max_refrac_inh_during_roll = 0.0` across all scored T2 rollouts in all `{len(t2_homeostat_arms)}` T2 homeostat arms; T3/T4 arms and the 40-tu T4 persistence probe do not log rollout inhibition); `ΔC = 0` tests `W_seq` isolation, not the homeostat.")
    lines.append("> - Remaining protocol scaffold: pre-cue `−8` gaps (or `−10` retries); `−10` carving suppression (750–1000 steps/seed); phase-locked episode and rollout onset; per-window externally switched coupling gains; argmax/key-match filing controller; EP nudging with a frozen inhibition field; free-roll `−8` pre-phase in `C5`.")
    lines.append("> - Not established in this study (dev-only hypotheses): failure of local single-register adaptation, Kramers barrier values, lateral-inhibition magnitude, homeostatic quench time inside the ITI.")
    lines.append("")
    lines.append(
        f"*Generated deterministically by [`generate_report.py`](file://{OUT_DIR}/generate_report.py) with zero direct statistical imports from `run_v2_3.py` or `seq_organism_v2_3.py` "
        f"(both frozen modules are imported solely inside an isolated `P2` subprocess to record live `lm_core` module paths). "
        f"Itemized verification (explicit `RuntimeError` checks immune to `python3 -O`): `{len(indep_tests)}` exact Wilcoxon DP + `{len(indep_tests)}` brute-force `2^m` exact sign-flip enumerations (`scipy.stats.rankdata`) + "
        f"`{n_scipy_checked}` tie-free `scipy.stats.wilcoxon` checks + `{len(indep_tests)}` `scipy.stats.binomtest` checks + "
        f"`{len(fresh_rows)}` shard-vs-merged record checks + `{n_det_runs}` bit-exact re-execution runs on `{len(det_distinct_seeds)}` seeds "
        f"(shard-0 seed `321` `python3`/`python3 -O` & shard-1 seed `322` `python3`, `MATCH = {det_summary['MATCH']}`) + `0` markdown table lint errors.*"
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 1: Provenance
    lines.append("## 1. Provenance (`P1`, `P2`), Dev-Code Integrity (`P-c`), Timestamp Monotonicity & Deterministic Re-Execution (`321–340`, `n = 20`)")
    lines.append("")
    lines.append(f"- **Preregistration lock (self-attested local lock):** [`PREREG_LOCK.json`](file://{OUT_DIR}/PREREG_LOCK.json) (`locked_at_utc = {lock['locked_at_utc']}`, SHA-256 `{lock_sha}`) was created with `fresh_files_present_at_lock = []` and strictly precedes shard `0/2` (`{s0['started_at_utc']}` → `{s0['finished_at_utc']}`), shard `1/2` (`{s1['started_at_utc']}` → `{s1['finished_at_utc']}`), and merged `results_fresh.json` (`{fresh['started_at_utc']}` → `{fresh['finished_at_utc']}`). Both shard files and `results_fresh.json` embed `prereg_lock_sha256` and match their Round-1 SHA-256 digests (`R4` verified `3/3`).")
    lines.append(f"- **Dev-code provenance (`P-c` / `G3`):** `results_dev.json[\"code_sha256\"]` matches `PREREG_LOCK.json[\"frozen_code_sha256\"]` byte-for-byte (`dev_code_sha256_matches_frozen_lock = {dev_code_matches_frozen}`), confirming dev seeds `101–105` ran on the exact frozen v2.3 code.")
    lines.append(f"- **`P1` seed freshness:** Structured scan of `{n_prior_files}` prior `W_seq` JSON files (`{lock['p1_prior_wseq_seed_scan']['n_unique_json_contents']}` unique contents across `d394`, `d399`, `directed_seq_v2`, `directed_seq_v2_1`, `wseq_continuous_clock`) found `0` overlapping seeds with `321–340` (prior `W_seq` seeds: `101–105`, `201–210`, `301–320`).")
    lines.append(f"- **`P2` runtime import trace & `v1` integrity:** Isolated subprocess import trace from `OUT_DIR` loaded `{p2_live['n_lm_core_loaded']}` `lm_core` files strictly from `foundation-lean-integrate2` (`all_loaded_lm_core_from_integrate2 = {p2_live['all_loaded_lm_core_from_integrate2']}`, lock-time vs live `loaded_modules` hash equality = `{p2_lock_vs_live_identical}`, `HEAD = {p2_live['repo_head']}`, `git log --since=<lock> -- experiments/lm_core/organism` = `''`, live `git status -- experiments/lm_core/organism` = `''`, all `lm_core/organism` files byte-identical to `foundation-organism` = `{p2_live['all_organism_byte_identical']}`).")
    lines.append(f"- **Deterministic re-execution across both shards (`P-b`, `P-d`):** Re-execution of frozen `run_v2_3.py` matched bit-exact across all `21` arms (excluding wall-clock `seed_runtime_seconds`) on **shard-0 seed `321`** (`determinism_py.json` `optimize=0` & `determinism_pyO.json` `optimize=1` vs `results_fresh_shard_0_of_2.json`: `{det_321_py_vs_s0}` / `{det_321_pyO_vs_s0}`) AND on **shard-1 seed `322`** (`determinism_s322_py.json` vs `results_fresh_shard_1_of_2.json`: `{det_322_py_vs_s1}`; `{n_det_runs}` runs on `{len(det_distinct_seeds)}` seeds, overall `MATCH = {det_summary['MATCH']}`).")
    lines.append(f"- **Separated `W_seq`-isolation bounds (`G1`):** Across all `{n_quiet_iti_arms}` `iti_seq_scale = 0` arms (`{n_quiet_iti_arms}` arms × `20` seeds), `max e2e |ΔC| = {fmt_sci(max_dC_quiet_iti)}` (bit-exact zero). Across all `{n_live_iti_arms}` `live-ITI` (`seq_scale = 26.0`) arms (`{n_live_iti_arms}` arms × `20` seeds; note `C5_sa_fhn_260tu_invariance` has `0.0`), `max e2e |ΔC| = {fmt_sci(max_dC_live_iti)}`. Total hidden rail hits against `AMP_MAX = 6.0`: `{all_rail_hits}`.")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 2: Family A1
    lines.append("## 2. Family A1: 200-tu Pacemaker Gate Latency & `r√N` Noise Scaling (`T2`, `321–340`, `n = 20`)")
    lines.append("")
    lines.append(
        f"**Physics & design disclosures:** All `200-tu` arms share one angular frequency (`ω = 2π/{int(c2_period_tu)} = {2*math.pi/c2_period_tu:.4f} rad/tu`), while `C0` uses `{int(c0_period_tu)} tu` (`PM_UNITS = {pm_units_default}`, `μ = 1.0`, `thresh = {cfg_def['pm_gate_thresh']}`, `width = {cfg_def['pm_gate_width']}`, teleported). "
        f"Expressed as phase angles (`thresh/r`, `width/r`), `C2b_scaled_N64`, `C2c_vperp_mu25`, and `C2d_vperp_mu9_N178` share identical angular gate settings (`0.032`, `0.028`) and open at `2.00–2.18 tu`; they differ in pacemaker noise scale `1/(r√N)` (`r√N = 8` vs `40`). "
        f"Note that `C2d` (`μ = 9, N = 178`, `v_⊥ = rω = 0.094`, `0.6×` of `C2c`'s `0.157`) does **not** conserve `v_⊥` yet matches `C2c` in opening SD (`{c2d['sd_first_gate_open_tu']['mean']:.2f}` vs `{c2c['sd_first_gate_open_tu']['mean']:.2f} tu`) and accuracy — showing that angular threshold sets deterministic latency (`thresh/(rω)`) and `r√N` sets gate noise at fixed `ω`. "
        f"The `r²N` combination is supported at fixed `ω` (two `r√N` levels); `C2b_scaled` on the `C2c` encode window, `ω`-scaling, and `N = 1600` at `μ = 1` are untested. "
        f"Arm differences beyond `(μ, N)`: encode windows differ (`C2b`: `[0.00, 0.12]`, `C2b_scaled_N64`: `[0.25, 0.40]`, `C2c`/`C2d`: `[0.05, 0.18]`), so `C2c` vs `C2b_scaled_N64` (`+40.0 pp` `J7.5`) changes two factors at once; raw `width` also differs (`0.03` in `C2b` vs `0.14` in `C2c`). "
        f"Measured mean ITI duration on suppressed `C2c`: `{measured_200tu_iti_tu_per_iti:.1f} tu/ITI` (`{n_t2_itis}` ITIs, one before each episode)."
    )
    lines.append("")
    lines.append("| Arm (`321–340`, `n = 20`) | `thresh/r`, `width/r`, `r√N` | Distinct | Teleports | `max e2e ΔC` | `Jpg7.5` (Mean ± Across-Seed SD) | `J12` (Mean ± Across-Seed SD) | `J7.5` | Gate Open (`tu`, Mean ± Mean Within-Seed SD) | Crossings | Cue Gate Max (`Seeds > 0`) |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    a1_geom = {
        "C0_40tu_scaffold": "`0.160, 0.140, 8`",
        "C2b_200tu_d399_unscaled": "`0.160, 0.030, 8`",
        "C2b_200tu_scaled_N64": "`0.032, 0.028, 8`",
        "C2c_200tu_vperp_mu25": "`0.032, 0.028, 40`",
        "C2d_200tu_vperp_mu9_N178": "`0.032, 0.028, 40.0`",
    }
    for arm in a1_arms:
        s = a1_r[arm]
        lines.append(
            f"| `{arm}` | {a1_geom[arm]} | `{s['n_distinct']}/20` | `{s['tele_total']}` | `{fmt_sci(s['max_dC'])}` | "
            f"`{fmt_pct(s['joint_exact_post_gate_7_5tu']['mean'])} ± {fmt_pct(s['joint_exact_post_gate_7_5tu']['sd'])}` | "
            f"`{fmt_pct(s['joint_exact_12tu']['mean'])} ± {fmt_pct(s['joint_exact_12tu']['sd'])}` | "
            f"`{fmt_pct(s['joint_exact_7_5tu']['mean'])}` | "
            f"`{s['mean_first_gate_open_tu']['mean']:.2f} ± {s['sd_first_gate_open_tu']['mean']:.2f}` | "
            f"`{s['mean_gate_crossings']['mean']:.2f}` | `{s['max_cue_g']:.3f}` (`{s['n_seeds_cue_g_pos']}/20`) |"
        )
    lines.append("")
    lines.append(f"*Note on cue-window gate openings:* `max_cue_gate` is logged as the per-seed maximum across `10` rollouts (individual rollout counts are not logged separately); `C2b_unscaled` had `cue_gate > 0` on `{c2b['n_seeds_cue_g_pos']}/20` seeds (`max = {c2b['max_cue_g']:.3f}`), `C2b_scaled_N64` on `{c2bs['n_seeds_cue_g_pos']}/20` seeds (`max = {c2bs['max_cue_g']:.3f}`), and `C2c`/`C2d`/`C0` on `0/20` seeds.")
    lines.append("")
    lines.append(f"**Family A1 Holm summary:** {fam_sig_counts['A1_clock']} (note directions and equivalence margins were not preregistered).")
    for k in lock["declared_holm_families"]["A1_clock"]["members"]:
        role = "improvement" if k in fam_meta["A1_clock"]["improvement"] else "no-diff contrast vs C0"
        lines.append(fmt_p_line(k, indep_tests[k], indep_holm_w["A1_clock"][k], indep_holm_s["A1_clock"][k], is_pct=True, role=role))
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 3: Family A2
    lines.append("## 3. Family A2: Stimulus-Gated Intrinsic FHN Homeostatic ITI Clearing (`T2`, `321–340`, `n = 20`)")
    lines.append("")
    lines.append(
        f"**Mechanism & metric notes:** `refrac_mode = 5` is a 2-variable hysteretic (FHN-type) global inhibitory switch (`u, v`) reading only body state (`total_above` and `E_sens = max(0, mean|s_j|² − 1.5)`), with `refrac_decay = 0` so the DOWN state is absorbing until sensory drive releases it. "
        f"From rest (`u ≈ 0`), firing requires `≥ ln(1/(1-{fhn_u_on}))/{fhn_alpha_u} = {min_homeo_timeout_tu:.1f} tu` of fully lit activity. "
        f"The raw JSON field `mean_quench_tu` records only the first transient dip `≤ LIT_THRESHOLD` inside the 55-tu base window (`C3b = {c3b['mean_quench_tu']['mean']:.1f} tu`, `C4 = {c4['mean_quench_tu']['mean']:.1f} tu`, `C5 = {c5['mean_quench_tu']['mean']:.1f} tu`) and is therefore a transient-dip artifact, not the homeostatic timeout; it is omitted from the table below. "
        f"In the post-training EP probe (`E_sens > 0 ⇒ u ≈ 0 ⇒ v ≈ -0.12 < 0.5`), the switch stays on its inactive branch so inhibition is identically `0.0` (verified across all training EP windows in all `{len(all_homeostat_arms)}` homeostat arms `max_refrac_inh_during_ep = 0.0` and all scored T2 rollouts in all `{len(t2_homeostat_arms)}` T2 homeostat arms `max_refrac_inh_during_roll = 0.0`; T3/T4 arms and the 40-tu T4 persistence probe do not log rollout inhibition); `max e2e ΔC` tests `W_seq` isolation (both twins run the homeostat), not the homeostat itself, and `C3b`/`C4` have no homeostat (`EP Grad Rel Err = N/A`). "
        f"**`C4` comparator caveat:** `C4_d399_trough_200tu` leaked here (`D→A = {c4['cross_ep_D_to_A_norm']['mean']:.4f}`, nonzero on `{c4['n_da_nonzero']}/20` fresh seeds; dev `0.0219`) and does **not** reproduce `d399`'s `0/20` (config-computed post-trough gap before `enc_lo = 0.05` is `{c4_gap_enc05_tu:.2f} tu` vs `{c4_gap_enc00_tu:.2f} tu` at `enc_lo = 0.00`, an untested hypothesis for the leak). "
        f"**`260-tu` arm:** `C5_sa_fhn_260tu_invariance` is descriptive only (no preregistered test, no `260-tu` control; additionally sets `pm_mu = 42.25` and `freeroll_suppressed = False`)."
    )
    lines.append("")
    lines.append("| Arm (`321–340`, `n = 20`) | Distinct | Ext `-8` Steps (`ITI / Pre / Re / FR`) | `max e2e ΔC` | `max rEP / rRoll` | `max EP Grad Rel Err` | ITI Lit Frac | Cross-Ep `D→A` (`Seeds == 0`) | `J7.5` / `J12` / `Jpg7.5` (Mean ± Across-Seed SD on `J12`) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for arm in a2_arms:
        s = a2_r[arm]
        ep_err_str = "N/A" if arm in ("C3b_unforced_200tu", "C4_d399_trough_200tu") else fmt_sci(s["max_epErr"])
        r_str = "N/A" if arm in ("C3b_unforced_200tu", "C4_d399_trough_200tu") else f"{s['max_rEP']:.1f} / {s['max_rRoll']:.1f}"
        lines.append(
            f"| `{arm}` | `{s['n_distinct']}/20` | "
            f"`{s['clmp_iti']:.0f} / {s['clmp_pre']:.0f} / {s['clmp_rer']:.0f} / {s['clmp_fr']:.0f}` | "
            f"`{fmt_sci(s['max_dC'])}` | `{r_str}` | `{ep_err_str}` | "
            f"`{fmt_pct(s['mean_iti_lit_frac']['mean'])}` | `{s['cross_ep_D_to_A_norm']['mean']:.4f}` (`{s['n_da_zero']}/20`) | "
            f"`{fmt_pct(s['joint_exact_7_5tu']['mean'])}` / `{fmt_pct(s['joint_exact_12tu']['mean'])} ± {fmt_pct(s['joint_exact_12tu']['sd'])}` / `{fmt_pct(s['joint_exact_post_gate_7_5tu']['mean'])}` |"
        )
    lines.append("")
    lines.append(f"**Family A2 Holm summary:** {fam_sig_counts['A2_iti']} (test 6 duplicates test 1 because both `C5` `D→A` vectors are identically zero; secondary sign-test Holm disagrees on `J12` and `Jpg7.5` at `p = {indep_holm_s['A2_iti']['A2_iti::T2_J12::C5_sa_fhn_vs_C3b_unforced']['holm_adj_p']:.6f}`).")
    for k in lock["declared_holm_families"]["A2_iti"]["members"]:
        is_p = ("T2_J" in k) or ("iti_lit" in k)
        role = "improvement" if k in fam_meta["A2_iti"]["improvement"] else "comparator contrast vs leaky C4"
        note = "duplicates test 1 (identical all-zero C5 D→A vector)" if k == "A2_iti::D_to_A::C5_liveITI_vs_C3b_unforced" else ""
        lines.append(fmt_p_line(k, indep_tests[k], indep_holm_w["A2_iti"][k], indep_holm_s["A2_iti"][k], is_pct=is_p, role=role, note=note))
    lines.append(
        f"- **Post-hoc supporting finding (`C3b` collapse mechanism):** The exact `{len(c3b_low_j12_seeds)}` `C3b` seeds with `J12 ≤ 20%` (`{c3b_low_j12_seeds}`) are the exact `{len(c3b_top6_da_seeds)}` seeds with the largest `C3b` cross-episode `D→A` norms (`{c3b_top6_da_min:.3f}–{c3b_top6_da_max:.3f}`), whereas the `{len(c3b_90_seeds)}` `C3b` seeds scoring `90%` (`{c3b_90_seeds}`) have `D→A ∈ [{c3b_90_da_min:.3f}, {c3b_90_da_max:.3f}]`."
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 4: Family A3
    lines.append("## 4. Family A3: Generalization to T3 Branching (`accept_bar = 0.65`) & T4 Non-Harm (`321–340`, `n = 20`)")
    lines.append("")
    lines.append("### 4.1 Test 3 (Shared-Hub Context Branching `P→A→B` vs `Q→A→C`)")
    lines.append("")
    lines.append("| Arm (`321–340`, `n = 20`) | Distinct | Teleports | `max e2e ΔC` | `max rEP` | ITI Lit Frac | Cross-Ep Leak | Strict Joint Both (Mean ± Across-Seed SD) | Hub Exit Acc | Hub Dwell (`tu`) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for arm in ("T3_C0_40tu_scaffold", "T3_C3b_unforced_200tu", "T3_C5_sa_fhn_liveITI_200tu"):
        s = a3_r[arm]
        rep_s = "N/A" if arm != "T3_C5_sa_fhn_liveITI_200tu" else f"{s['max_rEP']:.1f}"
        lines.append(
            f"| `{arm}` | `{s['n_distinct']}/20` | `{s['tele_total']}` | `{fmt_sci(s['max_dC'])}` | `{rep_s}` | `{fmt_pct(s['mean_iti_lit_frac']['mean'])}` | "
            f"`{s['cross_ep_leak_norm']['mean']:.4f}` | `{fmt_pct(s['joint_exact_both']['mean'], 2)} ± {fmt_pct(s['joint_exact_both']['sd'], 2)}` | "
            f"`{fmt_pct(s['hub_exit_correct_rate']['mean'])}` | `{s['mean_hub_dwell_tu']['mean']:.3f}` |"
        )
    lines.append("")
    lines.append("### 4.2 Test 4 (Cyclic Hopping `A→B→C→A` & `40-tu` Autonomous Persistence Horizon)")
    lines.append("")
    lines.append(f"*Note:* T4 does **not** discriminate the homeostat — unforced `T4_C3b_unforced_200tu` scores `{fmt_pct(t4_c3b['joint_ge_2rev_rate']['mean'])}`, vs `T4_C5_sa_fhn_liveITI_200tu` `{fmt_pct(t4_c5['joint_ge_2rev_rate']['mean'])}` and `T4_C0_40tu_scaffold` `{fmt_pct(t4_c0['joint_ge_2rev_rate']['mean'])}`. T4 therefore tests non-harm and measures the autonomous rollout self-quench horizon (`{t4_c5['t4_long_40tu_last_lit_tu']['mean']:.2f} ± {t4_c5['t4_long_40tu_last_lit_tu']['sd']:.2f} tu`; rollout inhibition is not logged in T3/T4 or the 40-tu probe).")
    lines.append("")
    lines.append("| Arm (`321–340`, `n = 20`) | Distinct | Teleports | `max e2e ΔC` | `max rEP` | ITI Lit Frac | Strict Joint ≥ 2 Rev (Mean ± Across-Seed SD) | Mean Fwd / Mouth Hops | `40-tu` Last Lit (`tu`, Mean ± Across-Seed SD; States) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for arm in ("T4_C0_40tu_scaffold", "T4_C3b_unforced_200tu", "T4_C5_sa_fhn_liveITI_200tu"):
        s = a3_r[arm]
        rep_s = "N/A" if arm != "T4_C5_sa_fhn_liveITI_200tu" else f"{s['max_rEP']:.1f}"
        l40 = f"`{s['t4_long_40tu_last_lit_tu']['mean']:.2f} ± {s['t4_long_40tu_last_lit_tu']['sd']:.2f}` (`{s['t4_long_40tu_n_states']['mean']:.1f}`)" if s["t4_long_40tu_last_lit_tu"]["mean"] >= 0 else "n/a"
        lines.append(
            f"| `{arm}` | `{s['n_distinct']}/20` | `{s['tele_total']}` | `{fmt_sci(s['max_dC'])}` | `{rep_s}` | `{fmt_pct(s['mean_iti_lit_frac']['mean'])}` | "
            f"`{fmt_pct(s['joint_ge_2rev_rate']['mean'])} ± {fmt_pct(s['joint_ge_2rev_rate']['sd'])}` | "
            f"`{s['mean_reg_fwd_hops']['mean']:.2f}` / `{s['mean_mouth_fwd_hops']['mean']:.2f}` | {l40} |"
        )
    lines.append("")
    lines.append(f"**Family A3 Holm summary:** {fam_sig_counts['A3_gen']}.")
    for k in lock["declared_holm_families"]["A3_gen"]["members"]:
        is_p = ("joint" in k) or ("2rev" in k)
        role = "improvement vs C3b" if k in fam_meta["A3_gen"]["improvement"] else "no-diff contrast vs C0"
        lines.append(fmt_p_line(k, indep_tests[k], indep_holm_w["A3_gen"][k], indep_holm_s["A3_gen"][k], is_pct=is_p, role=role))
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 5: Family A4
    lines.append("## 5. Family A4: Clamp-Removal Boundary & Honest Failure Analysis (`321–340`, `n = 20`)")
    lines.append("")
    lines.append(
        f"**Mechanistic disclosures:** (1) `A4a_noITI_noFR` has training **identical to `C5_liveITI` by construction** (`freeroll_suppressed = False` affects evaluation only, so `0.00` match retries and `0` ITI `-8` steps are guaranteed by construction rather than newly discovered). "
        f"(2) `A4b_zero_ext8_with_retry_T2` vs `A4a` on accuracy was not preregistered; the preregistered test measures the `-10` `rerace_match_retry` spike (`0.00 → {a4b['rerace_match_retry_count']['mean']:.2f}` retries/seed; `-10` filing steps `{a4a_t2['clmp_fil']:.0f} → {a4b['clmp_fil']:.1f}`). "
        f"(3) `A4c_zero_ext8_no_retry_T2` disables match-retry reraces, so `present_cue` continues key/EP updates on the raced winner even when it is the wrong in-use register (and triggered `2` extra unused-register carvings across `20` seeds: `{a4c['clmp_fil']:.0f}` vs `{a4a_t2['clmp_fil']:.0f}` filing steps) — thus its `{fmt_pp(t_a4_drop['mean_diff'], 1)}` drop conflates race failure with key/EP overwriting and filing breakdown. "
        f"(4) **Exact `16/16` seed correspondence:** the `16` seeds with `retries > 0` in `A4b` (`{a4b_pos_retry_seeds}`) are identically the `16` seeds whose `J12` dropped in `A4c`, while the `4` zero-retry seeds (`{a4b_zero_retry_seeds}`) kept `J12 = 70–80%`."
    )
    lines.append("")
    lines.append("| Arm (`321–340`, `n = 20`) | Distinct | `max e2e ΔC` | `max rEP / rRoll` | Ext `-8` Steps (`ITI / Pre / Re / FR`) | `-10` Filing Steps | Match Retries / Seed | Headline Accuracy (Mean ± Across-Seed SD) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    lines.append(
        f"| `A4a_noITI_noFR_T2` | `{a4a_t2['n_distinct']}/20` | `{fmt_sci(a4a_t2['max_dC'])}` | `{a4a_t2['max_rEP']:.1f} / {a4a_t2['max_rRoll']:.1f}` | "
        f"`{a4a_t2['clmp_iti']:.0f} / {a4a_t2['clmp_pre']:.0f} / {a4a_t2['clmp_rer']:.0f} / {a4a_t2['clmp_fr']:.0f}` | "
        f"`{a4a_t2['clmp_fil']:.1f}` | `{a4a_t2['rerace_match_retry_count']['mean']:.2f}` | "
        f"T2 `J12 = {fmt_pct(a4a_t2['joint_exact_12tu']['mean'])} ± {fmt_pct(a4a_t2['joint_exact_12tu']['sd'])}` (`J7.5 {fmt_pct(a4a_t2['joint_exact_7_5tu']['mean'])}`, `Jpg {fmt_pct(a4a_t2['joint_exact_post_gate_7_5tu']['mean'])}`) |"
    )
    lines.append(
        f"| `A4a_noITI_noFR_T3` | `{a4a_t3['n_distinct']}/20` | `{fmt_sci(a4a_t3['max_dC'])}` | `{a4a_t3['max_rEP']:.1f} / n/a` | "
        f"`{a4a_t3['clmp_iti']:.0f} / {a4a_t3['clmp_pre']:.0f} / {a4a_t3['clmp_rer']:.0f} / {a4a_t3['clmp_fr']:.0f}` | "
        f"`{a4a_t3['clmp_fil']:.1f}` | `{a4a_t3['rerace_match_retry_count']['mean']:.2f}` | "
        f"T3 `Joint = {fmt_pct(a4a_t3['joint_exact_both']['mean'], 2)} ± {fmt_pct(a4a_t3['joint_exact_both']['sd'], 2)}` (`hub = {a4a_t3['mean_hub_dwell_tu']['mean']:.3f} tu`) |"
    )
    lines.append(
        f"| `A4a_noITI_noFR_T4` | `{a4a_t4['n_distinct']}/20` | `{fmt_sci(a4a_t4['max_dC'])}` | `{a4a_t4['max_rEP']:.1f} / n/a` | "
        f"`{a4a_t4['clmp_iti']:.0f} / {a4a_t4['clmp_pre']:.0f} / {a4a_t4['clmp_rer']:.0f} / {a4a_t4['clmp_fr']:.0f}` | "
        f"`{a4a_t4['clmp_fil']:.1f}` | `{a4a_t4['rerace_match_retry_count']['mean']:.2f}` | "
        f"T4 `Joint ≥ 2r = {fmt_pct(a4a_t4['joint_ge_2rev_rate']['mean'])} ± {fmt_pct(a4a_t4['joint_ge_2rev_rate']['sd'])}` (`hops = {a4a_t4['mean_reg_fwd_hops']['mean']:.2f}`) |"
    )
    lines.append(
        f"| `A4b_zero_ext8_with_retry_T2` | `{a4b['n_distinct']}/20` | `{fmt_sci(a4b['max_dC'])}` | `{a4b['max_rEP']:.1f} / {a4b['max_rRoll']:.1f}` | "
        f"`{a4b['clmp_iti']:.0f} / {a4b['clmp_pre']:.0f} / {a4b['clmp_rer']:.0f} / {a4b['clmp_fr']:.0f}` | "
        f"`{a4b['clmp_fil']:.1f}` | `{a4b['rerace_match_retry_count']['mean']:.2f}` | "
        f"T2 `J12 = {fmt_pct(a4b['joint_exact_12tu']['mean'])} ± {fmt_pct(a4b['joint_exact_12tu']['sd'])}` (`J7.5 {fmt_pct(a4b['joint_exact_7_5tu']['mean'])}`, `Jpg {fmt_pct(a4b['joint_exact_post_gate_7_5tu']['mean'])}`) |"
    )
    lines.append(
        f"| `A4c_zero_ext8_no_retry_T2` | `{a4c['n_distinct']}/20` | `{fmt_sci(a4c['max_dC'])}` | `{a4c['max_rEP']:.1f} / {a4c['max_rRoll']:.1f}` | "
        f"`{a4c['clmp_iti']:.0f} / {a4c['clmp_pre']:.0f} / {a4c['clmp_rer']:.0f} / {a4c['clmp_fr']:.0f}` | "
        f"`{a4c['clmp_fil']:.1f}` | `{a4c['rerace_match_retry_count']['mean']:.2f}` | "
        f"T2 `J12 = {fmt_pct(a4c['joint_exact_12tu']['mean'])} ± {fmt_pct(a4c['joint_exact_12tu']['sd'])}` (`J7.5 {fmt_pct(a4c['joint_exact_7_5tu']['mean'])}`, `Jpg {fmt_pct(a4c['joint_exact_post_gate_7_5tu']['mean'])}`) |"
    )
    lines.append("")
    lines.append(f"**Family A4 Holm summary:** {fam_sig_counts['A4_clamps']}.")
    for k in lock["declared_holm_families"]["A4_clamps"]["members"]:
        is_p = "retries" not in k
        role = "boundary/falsifier" if k in fam_meta["A4_clamps"]["improvement"] else "no-diff contrast vs C5"
        lines.append(fmt_p_line(k, indep_tests[k], indep_holm_w["A4_clamps"][k], indep_holm_s["A4_clamps"][k], is_pct=is_p, role=role))
    lines.append("")
    lines.append("### 5.1 Dev-Only Hypotheses (Not Tested on Fresh Seeds `321–340`)")
    lines.append("")
    lines.append("The following mechanistic interpretations were motivated by dev-seed (`101–105`) diagnostics (`dev_diag_c2b.py`, `dev_diag_c5_and_clock.py`, `dev_test_fhn_*.py`) and analytical calculations, and were **not** directly measured or tested on fresh seeds `321–340`:")
    lines.append("- Failure of purely local single-register adaptation (`refrac_mode = 1, 2`) due to thermal re-ignition of other registers (analytical Kramers barrier `ΔV/T ≈ 0.24` unused / `0.066` at `within_register λ_max ≈ +0.09`).")
    lines.append(f"- Spontaneous thermal escape of register `A` during `C2b`'s `{c2b['mean_first_gate_open_tu']['mean']:.2f} tu` closed-gate wait (observed on dev seed traces; not separately instrumented on fresh seeds).")
    lines.append(f"- `C4` leak mechanism: leaving `{c4_gap_enc05_tu:.2f} tu` of uninhibited time between `pm_quiet_phase_hi = {pm_quiet_hi}` and `enc_lo = 0.05` (vs `{c4_gap_enc00_tu:.2f} tu` at `enc_lo = 0.00`) allowing re-ignition before cue `A`.")
    lines.append(f"- Actual homeostatic quench time inside the ITI (`lit_frac × measured ITI ≈ {c5['mean_iti_lit_frac']['mean'] * measured_200tu_iti_tu_per_iti:.1f} tu` on `200 tu`; last-lit timestamp inside ITI was not logged), resting vs cue-clamped `E_sens` magnitudes (`~1.0` vs `~4.0`, not logged), incumbent lateral-inhibition magnitude (`≈ 7.2`, not logged), and sub-threshold thermal-noise push as the source of `max e2e |ΔC| = {fmt_sci(max_dC_live_iti)}` in live-ITI arms.")
    lines.append("- Pacemaker `ω`-scaling (`r² N ω²`) across frequencies, `C2b_scaled` on the `C2c` encode window, and `N = 1600` at `μ = 1` (fresh A1 tested a single `ω = 2π/200`).")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 6: Per-Seed Table (G5: shows C5_sa_fhn_200tu, the actual tested A2 arm, noting identity with C5_liveITI)
    lines.append("## 6. Per-Seed Fresh Breakdown (`321–340`, All `20` Seeds)")
    lines.append("")
    lines.append("*Note (`G5`):* `A2` columns display `C5_sa_fhn_200tu` (`C5`), the exact arm used in `A2` paired tests; per-seed `J12` and `D→A` are identical between `C5_sa_fhn_200tu` and `C5_sa_fhn_liveITI_200tu` on all `20/20` seeds.")
    lines.append("")
    lines.append("| Seed | `A1 J12` (`C0 / C2b / C2c / C2d`) | `A2 D→A` (`C3b / C4 / C5`) | `A2 J12` (`C3b / C5`) | `A3 T3` (`C0 / C3b / C5l`) | `A3 T4` (`C0 / C5l`) | `A4 J12` (`a / b / c`, `ret_b`) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        s = r["seed"]
        a1 = r["a1_clock"]; a2 = r["a2_iti"]; a3 = r["a3_gen"]; a4 = r["a4_clamps"]
        lines.append(
            f"| `{s}` | "
            f"`{fmt_pct(a1['C0_40tu_scaffold']['joint_exact_12tu'],0)} / {fmt_pct(a1['C2b_200tu_d399_unscaled']['joint_exact_12tu'],0)} / {fmt_pct(a1['C2c_200tu_vperp_mu25']['joint_exact_12tu'],0)} / {fmt_pct(a1['C2d_200tu_vperp_mu9_N178']['joint_exact_12tu'],0)}` | "
            f"`{a2['C3b_unforced_200tu']['cross_ep_D_to_A_norm']:.3f} / {a2['C4_d399_trough_200tu']['cross_ep_D_to_A_norm']:.3f} / {a2['C5_sa_fhn_200tu']['cross_ep_D_to_A_norm']:.3f}` | "
            f"`{fmt_pct(a2['C3b_unforced_200tu']['joint_exact_12tu'],0)} / {fmt_pct(a2['C5_sa_fhn_200tu']['joint_exact_12tu'],0)}` | "
            f"`{fmt_pct(a3['T3_C0_40tu_scaffold']['joint_exact_both'],0)} / {fmt_pct(a3['T3_C3b_unforced_200tu']['joint_exact_both'],0)} / {fmt_pct(a3['T3_C5_sa_fhn_liveITI_200tu']['joint_exact_both'],0)}` | "
            f"`{fmt_pct(a3['T4_C0_40tu_scaffold']['joint_ge_2rev_rate'],0)} / {fmt_pct(a3['T4_C5_sa_fhn_liveITI_200tu']['joint_ge_2rev_rate'],0)}` | "
            f"`{fmt_pct(a4['A4a_noITI_noFR_T2']['joint_exact_12tu'],0)} / {fmt_pct(a4['A4b_zero_ext8_with_retry_T2']['joint_exact_12tu'],0)} / {fmt_pct(a4['A4c_zero_ext8_no_retry_T2']['joint_exact_12tu'],0)}` (`{a4['A4b_zero_ext8_with_retry_T2']['rerace_match_retry_count']}`) |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 7: Dev Summary, Runtime Loaded Modules & SHA-256 Manifest
    lines.append("## 7. Dev Summary (`101–105`), Loaded Modules (`P2`) & SHA-256 Artifact Manifest")
    lines.append("")
    dres = dev["results"]
    lines.append(
        f"- **Dev verification (`101–105`, `n = 5`, runtime `{dres['runtime_seconds']:.1f}s`, `code_sha256` matches frozen lock = `{dev_code_matches_frozen}`):** "
        f"`A1 J12` `C0/C2b/C2c/C2d = {fmt_pct(dres['a1_clock_summary']['C0_40tu_scaffold']['joint_exact_12tu']['mean'])} / {fmt_pct(dres['a1_clock_summary']['C2b_200tu_d399_unscaled']['joint_exact_12tu']['mean'])} / {fmt_pct(dres['a1_clock_summary']['C2c_200tu_vperp_mu25']['joint_exact_12tu']['mean'])} / {fmt_pct(dres['a1_clock_summary']['C2d_200tu_vperp_mu9_N178']['joint_exact_12tu']['mean'])}`; "
        f"`A2 D→A` `C3b/C4/C5 = {dres['a2_iti_summary']['C3b_unforced_200tu']['cross_ep_D_to_A_norm']['mean']:.4f} / {dres['a2_iti_summary']['C4_d399_trough_200tu']['cross_ep_D_to_A_norm']['mean']:.4f} / {dres['a2_iti_summary']['C5_sa_fhn_200tu']['cross_ep_D_to_A_norm']['mean']:.4f}`; "
        f"`A3 T3/T4 C5l = {fmt_pct(dres['a3_gen_summary']['T3_C5_sa_fhn_liveITI_200tu']['joint_exact_both']['mean'])} / {fmt_pct(dres['a3_gen_summary']['T4_C5_sa_fhn_liveITI_200tu']['joint_ge_2rev_rate']['mean'])}`; "
        f"`A4 J12 a/b/c = {fmt_pct(dres['a4_clamps_summary']['A4a_noITI_noFR_T2']['joint_exact_12tu']['mean'])} / {fmt_pct(dres['a4_clamps_summary']['A4b_zero_ext8_with_retry_T2']['joint_exact_12tu']['mean'])} / {fmt_pct(dres['a4_clamps_summary']['A4c_zero_ext8_no_retry_T2']['joint_exact_12tu']['mean'])}`."
    )
    lines.append("")
    lines.append("| Loaded Module (`P2`) | Resolved Path | SHA-256 Digest |")
    lines.append("|---|---|---|")
    for mname, info in sorted(p2_live["loaded_modules"].items()):
        lines.append(f"| `{mname}` | `{info['path']}` | `{info['sha256']}` |")
    lines.append("")

    # Lint markdown BEFORE writing crosscheck & manifest (so lint count is genuinely post-lint!)
    # First assemble placeholder-free artifact table (excluding audit_crosscheck_extract.json until written?
    # Better: compute crosscheck after linting a dry-run of the full tables with placeholder hash, then write
    # crosscheck, then insert exact hash and re-lint the final exact md_text!).
    artifact_names_pre = [
        "seq_organism_v2_3.py", "run_v2_3.py", "PREREG_LOCK.json",
        "dev_diag_c2b.py", "dev_diag_c5_and_clock.py", "dev_test_fhn_homeostat.py",
        "dev_test_homeo_mechanisms.py", "dev_test_fhn_v2.py", "dev_test_fhn_arousal.py",
        "results_dev.json", "results_fresh_shard_0_of_2.json", "results_fresh_shard_1_of_2.json",
        "results_fresh.json", "determinism_py.json", "determinism_pyO.json", "determinism_s322_py.json",
        "generate_report.py",
    ]
    art_hashes = {}
    for an in artifact_names_pre:
        ap = OUT_DIR / an
        if ap.exists():
            art_hashes[an] = sha256_file(ap)

    def build_full_md(extra_hash: str) -> str:
        t_lines = list(lines)
        t_lines.append("| Workspace Artifact | SHA-256 Digest |")
        t_lines.append("|---|---|")
        for an in artifact_names_pre:
            if an in art_hashes:
                t_lines.append(f"| [`{an}`](file://{OUT_DIR / an}) | `{art_hashes[an]}` |")
        t_lines.append(f"| [`audit_crosscheck_extract.json`](file://{OUT_DIR / 'audit_crosscheck_extract.json'}) | `{extra_hash}` |")
        return "\n".join(t_lines) + "\n"

    # Preliminary lint on full report structure to obtain genuine lint error count BEFORE writing crosscheck JSON
    pre_lint_errs = lint_markdown_tables(build_full_md("0" * 64))
    check(len(pre_lint_errs) == 0, f"Markdown table lint errors: {pre_lint_errs}")

    itemized_checks = {
        "wilcoxon_exact_dp_tests": len(indep_tests),
        "wilcoxon_exact_2pow_m_signflip_tests": len(indep_tests),
        "wilcoxon_scipy_exact_tie_free_tests": n_scipy_checked,
        "sign_scipy_binomtest_tests": len(indep_tests),
        "holm_family_adjustments": len(indep_tests) * 2,
        "shard_vs_merged_seed_records": len(fresh_rows),
        "deterministic_reexecution_runs_verified": n_det_runs,
        "deterministic_reexecution_distinct_seeds_verified": len(det_distinct_seeds),
        "dev_embedded_code_sha256_verified": dev_code_matches_frozen,
        "r4_fresh_files_round1_sha256_verified": len(r4_fresh_hash_matches),
        "p2_lock_vs_live_modules_identical": p2_lock_vs_live_identical,
        "homeostat_ep_dormancy_arms_verified": len(all_homeostat_arms),
        "homeostat_t2_rollout_dormancy_arms_verified": len(t2_homeostat_arms),
        "lock_and_timestamp_monotonicity_verified": True,
        "quiet_vs_live_iti_max_dC_separated_verified": True,
        "markdown_table_lint_errors": len(pre_lint_errs),
    }

    crosscheck = {
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "itemized_verification_counts": itemized_checks,
        "r4_round1_fresh_sha256_check": r4_fresh_hash_matches,
        "deterministic_reexecution": det_summary,
        "max_e2e_dC_quiet_iti_arms": max_dC_quiet_iti,
        "max_e2e_dC_live_iti_arms": max_dC_live_iti,
        "n_quiet_iti_arms": n_quiet_iti_arms,
        "n_live_iti_arms": n_live_iti_arms,
        "c4_computed_post_trough_gap_tu_enc05": round(c4_gap_enc05_tu, 4),
        "c4_computed_post_trough_gap_tu_enc00": round(c4_gap_enc00_tu, 4),
        "measured_200tu_mean_iti_tu_per_iti_from_C2c": round(measured_200tu_iti_tu_per_iti, 3),
        "n_t2_itis": n_t2_itis,
        "analytic_min_homeo_timeout_tu": round(min_homeo_timeout_tu, 3),
        "homeostat_rEP_max_across_all_10_arms": max(rec["max_rEP"] for _, rec in all_homeostat_arms),
        "homeostat_rRoll_max_across_all_6_t2_arms": max(rec["max_rRoll"] for _, rec in t2_homeostat_arms),
        "a2_test6_duplicates_test1": a2_t6_duplicates_t1,
        "a2_c3b_collapse_top6_da_seeds": c3b_low_j12_seeds,
        "a2_c3b_90pct_seeds": c3b_90_seeds,
        "a4_16_of_16_retry_collapse_seeds": a4b_pos_retry_seeds,
        "a4_zero_retry_seeds": a4b_zero_retry_seeds,
        "dev_code_sha256_matches_frozen_lock": dev_code_matches_frozen,
        "p2_lock_vs_live_modules_identical": p2_lock_vs_live_identical,
        "family_sig_counts": fam_sig_counts,
        "paired_tests": indep_tests,
        "holm_wilcoxon_primary": indep_holm_w,
        "holm_sign_secondary": indep_holm_s,
        "p1_prior_wseq_seed_scan": lock["p1_prior_wseq_seed_scan"],
        "p2_live_import_check": p2_live,
    }
    crosscheck_path = OUT_DIR / "audit_crosscheck_extract.json"
    crosscheck_path.write_text(json.dumps(crosscheck, indent=2))
    art_hashes["audit_crosscheck_extract.json"] = sha256_file(crosscheck_path)

    # Build final REPORT.md with real crosscheck hash & re-lint final text
    md_text = build_full_md(art_hashes["audit_crosscheck_extract.json"])
    lint_errs = lint_markdown_tables(md_text)
    check(len(lint_errs) == 0, f"Final markdown table lint errors: {lint_errs}")

    report_path = OUT_DIR / "REPORT.md"
    report_path.write_text(md_text)
    art_hashes["REPORT.md"] = sha256_file(report_path)

    manifest = {
        "study_id": "d405_wseq_autonomous_clock",
        "audit_round": "round2_final_signoff_r1_r4_applied",
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "locked_at_utc": lock["locked_at_utc"],
        "fresh_started_at_utc": fresh["started_at_utc"],
        "fresh_finished_at_utc": fresh["finished_at_utc"],
        "timestamp_monotonicity_verified": True,
        "dev_code_sha256_matches_frozen_lock": dev_code_matches_frozen,
        "p2_lock_vs_live_modules_identical": p2_lock_vs_live_identical,
        "r4_round1_fresh_sha256_check": r4_fresh_hash_matches,
        "itemized_verification_counts": itemized_checks,
        "markdown_table_lint_errors": len(lint_errs),
        "deterministic_reexecution": det_summary,
        "max_e2e_dC_quiet_iti_arms": max_dC_quiet_iti,
        "max_e2e_dC_live_iti_arms": max_dC_live_iti,
        "p1_prior_wseq_seed_scan": lock["p1_prior_wseq_seed_scan"],
        "p2_live_import_check": p2_live,
        "family_sig_counts": fam_sig_counts,
        "artifact_sha256": art_hashes,
    }
    manifest_path = OUT_DIR / "AUDIT_MANIFEST.json"
    manifest_path.write_text(json.dumps(manifest, indent=2))

    print("FINAL SIGN-OFF REPORT & MANIFEST GENERATED SUCCESSFULLY!")
    print(f"  python_optimize    = {sys.flags.optimize}")
    print(f"  itemized_checks    = {itemized_checks}")
    print(f"  table_lint_errors  = {len(lint_errs)}")
    print(f"  deterministic_reex = {det_summary}")
    print(f"  max_dC quiet/live  = {fmt_sci(max_dC_quiet_iti)} / {fmt_sci(max_dC_live_iti)}")
    print(f"  dev_code_matches   = {dev_code_matches_frozen}")
    print(f"  p2_lock_vs_live    = {p2_lock_vs_live_identical}")
    print(f"  r4_fresh_verified  = {all(v['match'] for v in r4_fresh_hash_matches.values())}")
    print(f"  REPORT.md SHA-256  = {art_hashes['REPORT.md']}")
    print(f"  AUDIT_MANIFEST SHA = {sha256_file(manifest_path)}")


if __name__ == "__main__":
    main()
