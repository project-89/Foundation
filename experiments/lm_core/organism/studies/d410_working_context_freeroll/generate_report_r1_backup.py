"""
Independent deterministic report generator & verification suite for:
  Wave 6 Track 6B (`d410_working_context_freeroll`, W_seq v2.4)

Design rules:
  - Imports ZERO statistical, scoring, or runner functions from `run_v2_4.py` or `seq_organism_v2_4.py`
    (both frozen modules are imported ONLY inside an isolated P2 subprocess to record live module hashes).
  - ZERO bare `assert` statements: every verification check uses `_require(cond, msg)` raising
    `RuntimeError`, so running under `python3 -O` executes every check identically.
  - Independent statistical verification of all 11 preregistered directional paired tests:
      * Exact two-sided Wilcoxon signed-rank via independent DP
      * Independent brute-force meet-in-the-middle 2^m exact sign-flip enumeration using `scipy.stats.rankdata`
      * Independent `scipy.stats.wilcoxon` check on tie-free tests
      * Independent `scipy.stats.binomtest` exact sign test on all 11 tests
      * Independent Holm-Bonferroni adjustment for all 3 families (primary Wilcoxon & secondary Sign)
  - Verifies P1 (seed freshness), P2 (runtime import trace & v1 organism core integrity),
    P3 (preregistration lock, dev-code SHA-256 identity, timestamp monotonicity),
    P4 (bit-exact deterministic re-execution of seed 341 under `python3` and `python3 -O`),
    W4 deterministic invariants (20/20 seeds), and markdown table lint BEFORE writing the audit extract.
"""

from __future__ import annotations

import ast
import datetime
import hashlib
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.stats import binomtest, rankdata, t as student_t, wilcoxon

OUT_DIR = Path(
    "/Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/"
    "studies/d410_working_context_freeroll"
)
FRONTIER_ROOT = Path("/Users/parzival/workspace/foundation-frontier")
FRESH_SEEDS = list(range(341, 361))
DEV_SEEDS = [101, 102, 103, 104, 105]


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def parse_iso_utc(s: str) -> datetime.datetime:
    return datetime.datetime.fromisoformat(s)


def indep_seed_stats(vals: list[float]) -> dict:
    arr = np.asarray(vals, dtype=np.float64)
    n = len(arr)
    _require(n > 0, "Empty vector in indep_seed_stats")
    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1)) if n > 1 else 0.0
    t_crit = float(student_t.ppf(0.975, df=n - 1)) if n > 1 else 0.0
    half = float(t_crit * sd / math.sqrt(n)) if n > 1 else 0.0
    return {
        "n": n,
        "mean": mean,
        "sd": sd,
        "ci_half": half,
        "ci_low": mean - half,
        "ci_high": mean + half,
        "median": float(np.median(arr)),
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


def indep_wilcoxon_dp(diffs: np.ndarray) -> float:
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    ranks = rankdata(np.abs(nz), method="average")
    r2 = [int(round(2.0 * float(r))) for r in ranks]
    s_tot = sum(r2)
    w_obs2 = sum(r2[i] for i in range(m) if nz[i] > 0.0)
    dist2 = abs(2 * w_obs2 - s_tot)
    dp = [0] * (s_tot + 1)
    dp[0] = 1
    cur = 0
    for w in r2:
        cur += w
        for s in range(cur, w - 1, -1):
            dp[s] += dp[s - w]
    ext = sum(cnt for s, cnt in enumerate(dp) if cnt and abs(2 * s - s_tot) >= dist2)
    return float(ext) / float(1 << m)


def indep_wilcoxon_bruteforce_2m(diffs: np.ndarray) -> tuple[float, int]:
    """Exact meet-in-the-middle enumeration of all 2^m sign-flip patterns using scipy.stats.rankdata."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0, 1
    _require(m <= 22, f"m={m} too large for exact 2^m enumeration")
    ranks = rankdata(np.abs(nz), method="average")
    r2 = [int(round(2.0 * float(r))) for r in ranks]
    s_tot = sum(r2)
    w_obs2 = sum(r2[i] for i in range(m) if nz[i] > 0.0)
    dist2 = abs(2 * w_obs2 - s_tot)

    mid = m // 2
    left = r2[:mid]
    right = r2[mid:]

    def subset_counts(weights: list[int]) -> dict[int, int]:
        counts = {0: 1}
        for w in weights:
            nxt = dict(counts)
            for s, c in counts.items():
                nxt[s + w] = nxt.get(s + w, 0) + c
            counts = nxt
        return counts

    lc = subset_counts(left)
    rc = subset_counts(right)
    _require(sum(lc.values()) == (1 << len(left)), "Left subset count mismatch")
    _require(sum(rc.values()) == (1 << len(right)), "Right subset count mismatch")

    total_patterns = 0
    extreme_patterns = 0
    for sl, cl in lc.items():
        for sr, cr in rc.items():
            cnt = cl * cr
            total_patterns += cnt
            if abs(2 * (sl + sr) - s_tot) >= dist2:
                extreme_patterns += cnt
    _require(total_patterns == (1 << m), f"Total patterns {total_patterns} != 2^{m}")
    return float(extreme_patterns) / float(1 << m), total_patterns


def indep_holm(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict]:
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    out = {}
    rmax = 0.0
    rej = True
    for i, (k, p) in enumerate(items):
        mult = m - i
        adj = min(1.0, p * mult)
        if adj < rmax:
            adj = rmax
        rmax = adj
        thr = alpha / mult
        sig = rej and (p <= thr)
        if not sig:
            rej = False
        out[k] = {
            "raw_p": p,
            "holm_adj_p": adj,
            "step_rank": i + 1,
            "step_alpha_thresh": thr,
            "significant_at_0_05": sig,
        }
    return out


def verify_zero_bare_asserts(filenames: list[str]) -> dict[str, int]:
    counts = {}
    for fn in filenames:
        tree = ast.parse((OUT_DIR / fn).read_text())
        asserts = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Assert)]
        _require(len(asserts) == 0, f"{fn} contains bare asserts on lines {asserts}")
        counts[fn] = len(asserts)
    return counts


def verify_p1_seed_freshness() -> dict:
    studies_dir = FRONTIER_ROOT / "experiments" / "lm_core" / "organism" / "studies"
    wseq_dirs = [
        d for d in sorted(studies_dir.iterdir())
        if d.is_dir() and d.name != "d410_working_context_freeroll"
        and any(k in d.name for k in ("wseq", "directed_seq", "d394", "d399", "d405"))
    ]
    used: set[int] = set()
    n_files = 0
    unique_hashes: set[str] = set()

    def _collect(x):
        if isinstance(x, dict):
            if "seeds" in x and isinstance(x["seeds"], list):
                for s in x["seeds"]:
                    if isinstance(s, int):
                        used.add(s)
            if "seed" in x and isinstance(x["seed"], int):
                used.add(x["seed"])
            for v in x.values():
                _collect(v)
        elif isinstance(x, list):
            for v in x:
                _collect(v)

    for d in wseq_dirs:
        for jf in sorted(d.rglob("*.json")):
            n_files += 1
            unique_hashes.add(sha256_file(jf))
            try:
                _collect(json.loads(jf.read_text()))
            except Exception:
                continue

    overlap = sorted(used & set(FRESH_SEEDS))
    _require(len(overlap) == 0, f"P1 seed overlap detected: {overlap}")
    return {
        "prior_wseq_dirs": [d.name for d in wseq_dirs],
        "n_prior_json_files": n_files,
        "n_unique_json_contents": len(unique_hashes),
        "n_prior_unique_seeds": len(used),
        "prior_seeds_min": min(used) if used else None,
        "prior_seeds_max": max(used) if used else None,
        "overlap_with_341_360": overlap,
    }


def verify_p2_live_import_subprocess(lock: dict, fresh: dict) -> dict:
    code = (
        "import hashlib, json, sys\n"
        "from pathlib import Path\n"
        f"sys.path.insert(0, {str(OUT_DIR)!r})\n"
        "import seq_organism_v2_4\n"
        "import run_v2_4\n"
        "out = {}\n"
        "for name, mod in sorted(sys.modules.items()):\n"
        "    fp = getattr(mod, '__file__', None)\n"
        "    if not fp: continue\n"
        "    p = Path(fp).resolve()\n"
        "    s = str(p)\n"
        "    if 'lm_core' in s or 'd410_working_context_freeroll' in s:\n"
        "        if p.exists() and p.is_file():\n"
        "            out[name] = {'path': s, 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}\n"
        "print(json.dumps(out))\n"
    )
    proc = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    live_mods = json.loads(proc.stdout)

    def _norm(mods: dict) -> dict:
        out = {}
        for k, v in mods.items():
            nk = "run_v2_4" if (k == "__main__" and v["path"].endswith("run_v2_4.py")) else k
            out[nk] = v
        return out

    lock_mods = _norm(lock["p2_runtime_import_trace"]["loaded_modules"])
    run_mods = _norm(fresh["runtime_import_trace"]["loaded_modules"])
    live_mods = _norm(live_mods)

    _require(live_mods == lock_mods, "P2 mismatch between live subprocess modules and PREREG_LOCK modules")
    _require(run_mods == lock_mods, "P2 mismatch between fresh-run modules and PREREG_LOCK modules")
    lm_paths = [v["path"] for k, v in live_mods.items() if k == "lm_core" or k.startswith("lm_core.")]
    _require(len(lm_paths) >= 8, f"Expected >= 8 lm_core modules, got {len(lm_paths)}")
    _require(
        all(p.startswith(str(FRONTIER_ROOT) + "/") for p in lm_paths),
        "Not all lm_core modules loaded from foundation-frontier",
    )

    head = subprocess.run(["git", "-C", str(FRONTIER_ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    st_core = subprocess.run(
        ["git", "-C", str(FRONTIER_ROOT), "status", "--short", "--",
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
    _require(st_core == "", f"Core lm_core/organism files modified: {st_core}")
    _require(
        head == lock["p2_git_status_at_lock"]["foundation_frontier"]["head"],
        "HEAD changed since lock",
    )
    return {
        "n_verified_modules": len(live_mods),
        "lock_vs_run_vs_live_equal": True,
        "all_lm_core_from_frontier": True,
        "frontier_head": head,
        "git_status_v1_organism_core": st_core,
        "loaded_modules": live_mods,
    }


def strip_runtime(rec: dict) -> dict:
    return {k: v for k, v in rec.items() if k != "seed_runtime_seconds"}


def lint_markdown_tables(md_text: str) -> list[str]:
    errors = []
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("|") and lines[i].endswith("|"):
            block = []
            start_ln = i + 1
            while i < len(lines) and lines[i].startswith("|") and lines[i].endswith("|"):
                block.append(lines[i])
                i += 1
            if len(block) < 2:
                errors.append(f"Line {start_ln}: table block has < 2 rows")
                continue
            ncols = len(re.split(r"(?<!\\)\|", block[0])) - 2
            for off, row in enumerate(block):
                c = len(re.split(r"(?<!\\)\|", row)) - 2
                if c != ncols:
                    errors.append(f"Line {start_ln + off}: expected {ncols} cols, got {c}")
        else:
            i += 1
    return errors


def fmt_pct(v: float, dp: int = 2) -> str:
    return f"{v * 100.0:.{dp}f}%"


def fmt_pp(v: float, dp: int = 2, signed: bool = True) -> str:
    sign = "+" if (signed and v >= 0.0) else ""
    return f"{sign}{v * 100.0:.{dp}f} pp"


def fmt_sci(v: float) -> str:
    if v == 0.0:
        return "0.0"
    return f"{v:.3e}"


def main() -> None:
    # 0. Zero bare asserts across all study scripts
    assert_check = verify_zero_bare_asserts([
        "seq_organism_v2_4.py",
        "run_v2_4.py",
        "generate_report.py",
    ])

    lock_path = OUT_DIR / "PREREG_LOCK.json"
    dev_path = OUT_DIR / "results_dev.json"
    fresh_path = OUT_DIR / "results_fresh.json"
    det_py_path = OUT_DIR / "determinism_s341_py.json"
    det_pyO_path = OUT_DIR / "determinism_s341_pyO.json"

    for p in (lock_path, dev_path, fresh_path, det_py_path, det_pyO_path):
        _require(p.exists(), f"Missing required artifact: {p}")

    lock = json.loads(lock_path.read_text())
    dev = json.loads(dev_path.read_text())
    fresh = json.loads(fresh_path.read_text())
    det_py = json.loads(det_py_path.read_text())
    det_pyO = json.loads(det_pyO_path.read_text())

    lock_sha = sha256_file(lock_path)
    cur_code_hashes = {
        "seq_organism_v2_4.py": sha256_file(OUT_DIR / "seq_organism_v2_4.py"),
        "run_v2_4.py": sha256_file(OUT_DIR / "run_v2_4.py"),
    }

    # P3: Preregistration lock, dev-code identity, timestamps
    _require(lock["fresh_files_present_at_lock"] == [], "Fresh files existed at lock time!")
    _require(lock["frozen_code_sha256"] == cur_code_hashes, "Current code SHA-256 differs from PREREG_LOCK")
    _require(dev["code_sha256"] == cur_code_hashes, "results_dev.json code SHA-256 differs from frozen lock")
    _require(sha256_file(dev_path) == lock["dev_artifacts_sha256"]["results_dev.json"], "results_dev.json hash mismatch vs lock")
    _require(fresh["code_sha256"] == cur_code_hashes, "results_fresh.json code SHA-256 differs from frozen lock")
    _require(fresh["prereg_lock_sha256"] == lock_sha, "results_fresh.json embedded lock SHA mismatch")
    _require(det_py["prereg_lock_sha256"] == lock_sha, "determinism_s341_py.json lock SHA mismatch")
    _require(det_pyO["prereg_lock_sha256"] == lock_sha, "determinism_s341_pyO.json lock SHA mismatch")
    _require(det_py["python_optimize_flag"] == 0, "determinism_s341_py must have optimize=0")
    _require(det_pyO["python_optimize_flag"] == 1, "determinism_s341_pyO must have optimize=1")
    _require(fresh["python_optimize_flag"] == 0, "results_fresh must record optimize=0")

    t_lock = parse_iso_utc(lock["locked_at_utc"])
    t_start = parse_iso_utc(fresh["started_at_utc"])
    t_fin = parse_iso_utc(fresh["finished_at_utc"])
    _require(t_lock < t_start < t_fin, f"Timestamp order violated: lock={t_lock}, start={t_start}, fin={t_fin}")

    # P1 & P2
    p1_info = verify_p1_seed_freshness()
    p2_info = verify_p2_live_import_subprocess(lock, fresh)

    # P4: Bit-exact deterministic re-execution on fresh seed 341
    rows = fresh["results"]["per_seed"]
    seeds = [r["seed"] for r in rows]
    _require(seeds == FRESH_SEEDS, f"Fresh seeds mismatch: {seeds}")
    s341_fresh = strip_runtime(rows[0])
    s341_py = strip_runtime(det_py["seed_record"])
    s341_pyO = strip_runtime(det_pyO["seed_record"])
    _require(s341_fresh == s341_py, "Seed 341 python3 determinism mismatch vs results_fresh.json")
    _require(s341_fresh == s341_pyO, "Seed 341 python3 -O determinism mismatch vs results_fresh.json")

    # Independent recomputation of all 11 preregistered directional paired tests
    vectors = {
        "W1_ctx::distractor_delay_joint::ActiveWC_vs_Passive": (
            [r["w1_w2"]["W1_active_wc"]["distractor_delay"]["joint_acc"] for r in rows],
            [r["w1_w2"]["W1_passive_carry"]["distractor_delay"]["joint_acc"] for r in rows],
            "positive",
            "pp",
        ),
        "W1_ctx::silent_delay_50tu_joint::ActiveWC_vs_Passive": (
            [r["w1_w2"]["W1_active_wc"]["silent_delay_50tu"]["joint_acc"] for r in rows],
            [r["w1_w2"]["W1_passive_carry"]["silent_delay_50tu"]["joint_acc"] for r in rows],
            "positive",
            "pp",
        ),
        "W1_ctx::sweep_30_50tu_mean_joint::ActiveWC_vs_Passive": (
            [r["w1_w2"]["W1_active_wc"]["sweep_30_50_mean_joint"] for r in rows],
            [r["w1_w2"]["W1_passive_carry"]["sweep_30_50_mean_joint"] for r in rows],
            "positive",
            "pp",
        ),
        "W2_causal::distractor_delay_joint::Intact_vs_MidDelayAbl": (
            [r["w1_w2"]["W1_active_wc"]["distractor_delay"]["joint_acc"] for r in rows],
            [r["w1_w2"]["W1_active_wc"]["distractor_delay_mid_ablation"]["joint_acc"] for r in rows],
            "positive",
            "pp",
        ),
        "W2_causal::distractor_delay_acc_given_exit::Intact_vs_MidDelayAbl": (
            [r["w1_w2"]["W1_active_wc"]["distractor_delay"]["acc_given_exit"] for r in rows],
            [r["w1_w2"]["W1_active_wc"]["distractor_delay_mid_ablation"]["acc_given_exit"] for r in rows],
            "positive",
            "pp",
        ),
        "W2_causal::silent_delay_50tu_joint::Intact_vs_MidDelayAbl": (
            [r["w1_w2"]["W1_active_wc"]["silent_delay_50tu"]["joint_acc"] for r in rows],
            [r["w1_w2"]["W1_active_wc"]["silent_delay_50tu_mid_ablation"]["joint_acc"] for r in rows],
            "positive",
            "pp",
        ),
        "W3_freeroll_iti::T4_80tu_last_lit_tu::M6_flux_vs_M5_static": (
            [r["w3"]["W3_M6_flux_fhn"]["t4_80tu_last_lit_tu"] for r in rows],
            [r["w3"]["W3_M5_static_fhn"]["t4_80tu_last_lit_tu"] for r in rows],
            "positive",
            "tu",
        ),
        "W3_freeroll_iti::T4_80tu_coherent_reg_hops::M6_flux_vs_M5_static": (
            [r["w3"]["W3_M6_flux_fhn"]["t4_80tu_coherent_reg_hops"] for r in rows],
            [r["w3"]["W3_M5_static_fhn"]["t4_80tu_coherent_reg_hops"] for r in rows],
            "positive",
            "hops",
        ),
        "W3_freeroll_iti::T4_80tu_coherent_mouth_hops::M6_flux_vs_M5_static": (
            [r["w3"]["W3_M6_flux_fhn"]["t4_80tu_coherent_mouth_hops"] for r in rows],
            [r["w3"]["W3_M5_static_fhn"]["t4_80tu_coherent_mouth_hops"] for r in rows],
            "positive",
            "hops",
        ),
        "W3_freeroll_iti::T2_cross_ep_D_to_A::M6_flux_vs_C3b_unforced": (
            [r["w3"]["W3_M6_flux_fhn"]["t2_cross_ep_D_to_A_norm"] for r in rows],
            [r["w3"]["W3_C3b_unforced"]["t2_cross_ep_D_to_A_norm"] for r in rows],
            "negative",
            "norm",
        ),
        "W3_freeroll_iti::T2_J12::M6_flux_vs_C3b_unforced": (
            [r["w3"]["W3_M6_flux_fhn"]["t2_joint_exact_12tu"] for r in rows],
            [r["w3"]["W3_C3b_unforced"]["t2_joint_exact_12tu"] for r in rows],
            "positive",
            "pp",
        ),
    }

    locked_members = []
    for fam, fobj in lock["declared_holm_families"].items():
        locked_members.extend(fobj["members"])
    _require(set(vectors.keys()) == set(locked_members), "Declared test keys do not match PREREG_LOCK")
    _require(set(fresh["results"]["paired_tests"].keys()) == set(locked_members), "Runner paired_tests mismatch vs lock")

    indep_tests = {}
    n_scipy_wilc_checked = 0
    for name, (tr, ct, exp_dir, unit) in vectors.items():
        diffs = np.asarray(tr, dtype=np.float64) - np.asarray(ct, dtype=np.float64)
        st = indep_seed_stats(diffs.tolist())
        wins = int(np.sum(diffs > 1e-12))
        losses = int(np.sum(diffs < -1e-12))
        ties = int(len(diffs) - wins - losses)
        n_eff = wins + losses

        p_dp = indep_wilcoxon_dp(diffs)
        p_bf, n_pat = indep_wilcoxon_bruteforce_2m(diffs)
        _require(abs(p_dp - p_bf) < 1e-12, f"{name}: DP p={p_dp} vs brute-force 2^m p={p_bf}")

        nz = diffs[np.abs(diffs) > 1e-12]
        if len(nz) > 0 and len(np.unique(np.round(np.abs(nz), 12))) == len(nz):
            sc_p = float(wilcoxon(nz, alternative="two-sided", method="exact").pvalue)
            _require(abs(sc_p - p_dp) < 1e-12, f"{name}: scipy.stats.wilcoxon {sc_p} != {p_dp}")
            n_scipy_wilc_checked += 1

        p_sign = float(binomtest(max(wins, losses), n_eff, 0.5, alternative="two-sided").pvalue) if n_eff > 0 else 1.0

        stored = fresh["results"]["paired_tests"][name]
        _require(stored["expected_direction"] == exp_dir, f"{name}: direction mismatch")
        _require(abs(stored["mean_diff"] - st["mean"]) < 2e-6, f"{name}: mean_diff mismatch")
        _require(abs(stored["ci95_diff_low"] - st["ci_low"]) < 2e-6, f"{name}: ci_low mismatch")
        _require(abs(stored["ci95_diff_high"] - st["ci_high"]) < 2e-6, f"{name}: ci_high mismatch")
        _require((stored["wins"], stored["ties"], stored["losses"]) == (wins, ties, losses), f"{name}: W/T/L mismatch")
        _require(abs(stored["exact_wilcoxon_p_two_sided"] - p_dp) < 2e-8, f"{name}: wilcoxon p mismatch")
        _require(abs(stored["exact_sign_p_two_sided"] - p_sign) < 2e-8, f"{name}: sign p mismatch")

        dir_ok = (st["mean"] > 0.0) if exp_dir == "positive" else (st["mean"] < 0.0)
        _require(stored["direction_matched"] is dir_ok, f"{name}: direction_matched mismatch")
        indep_tests[name] = {
            "unit": unit,
            "expected_direction": exp_dir,
            "direction_matched": dir_ok,
            "mean_diff": st["mean"],
            "sd_diff": st["sd"],
            "ci_low": st["ci_low"],
            "ci_high": st["ci_high"],
            "wins": wins,
            "ties": ties,
            "losses": losses,
            "wilc_raw_p": p_dp,
            "wilc_2m_patterns": n_pat,
            "sign_raw_p": p_sign,
        }

    # Independent Holm-Bonferroni check for all 3 families
    indep_holm_fams = {}
    for fam, fobj in lock["declared_holm_families"].items():
        members = fobj["members"]
        hw = indep_holm({k: indep_tests[k]["wilc_raw_p"] for k in members})
        hs = indep_holm({k: indep_tests[k]["sign_raw_p"] for k in members})
        stored_fam = fresh["results"]["holm_families"][fam]
        for k in members:
            _require(abs(hw[k]["holm_adj_p"] - stored_fam["holm_wilcoxon_primary"][k]["holm_adj_p"]) < 2e-8, f"{k} wilc holm mismatch")
            _require(hw[k]["significant_at_0_05"] is stored_fam["holm_wilcoxon_primary"][k]["significant_at_0_05"], f"{k} wilc sig mismatch")
            _require(abs(hs[k]["holm_adj_p"] - stored_fam["holm_sign_secondary"][k]["holm_adj_p"]) < 2e-8, f"{k} sign holm mismatch")
            _require(hs[k]["significant_at_0_05"] is stored_fam["holm_sign_secondary"][k]["significant_at_0_05"], f"{k} sign sig mismatch")
        indep_holm_fams[fam] = {"wilcoxon": hw, "sign": hs}

    # Independent W4 deterministic invariant recomputation across all 20 fresh seeds
    w1_act_rows = [r["w1_w2"]["W1_active_wc"] for r in rows]
    w1_pas_rows = [r["w1_w2"]["W1_passive_carry"] for r in rows]
    w3_c3b_rows = [r["w3"]["W3_C3b_unforced"] for r in rows]
    w3_m5_rows = [r["w3"]["W3_M5_static_fhn"] for r in rows]
    w3_m6_rows = [r["w3"]["W3_M6_flux_fhn"] for r in rows]

    w4_check = {
        "W1_active_wc_max_refrac_inh_during_ep": max(x["max_refrac_inh_during_ep"] for x in w1_act_rows),
        "W1_active_wc_max_gate_during_encode_ep": max(x["max_gate_during_encode_ep"] for x in w1_act_rows),
        "W1_active_wc_max_ep_grad_rel_err": max(x["ep_grad_rel_err_active_vs_frozen"] for x in w1_act_rows),
        "W1_active_wc_max_e2e_dC": max(x["e2e_C_max_diff_vs_zero"] for x in w1_act_rows),
        "W1_active_wc_max_herm_err": max(x["hermiticity_error"] for x in w1_act_rows),
        "W1_active_wc_max_roll_refrac_inh": max(x["distractor_delay"]["max_roll_refrac_inh"] for x in w1_act_rows),
        "W3_M6_t2_max_refrac_inh_during_ep": max(x["t2_max_refrac_inh_during_ep"] for x in w3_m6_rows),
        "W3_M6_t4_max_refrac_inh_during_ep": max(x["t4_max_refrac_inh_during_ep"] for x in w3_m6_rows),
        "W3_M6_t2_max_gate_during_encode_ep": max(x["t2_max_gate_during_encode_ep"] for x in w3_m6_rows),
        "W3_M6_t4_max_gate_during_encode_ep": max(x["t4_max_gate_during_encode_ep"] for x in w3_m6_rows),
        "W3_M6_t2_max_ep_grad_rel_err": max(x["t2_ep_grad_rel_err_active_vs_frozen"] for x in w3_m6_rows),
        "W3_M6_t4_max_ep_grad_rel_err": max(x["t4_ep_grad_rel_err_active_vs_frozen"] for x in w3_m6_rows),
        "W3_M6_t2_max_e2e_dC": max(x["t2_e2e_C_max_diff_vs_zero"] for x in w3_m6_rows),
        "W3_M6_t4_max_e2e_dC": max(x["t4_e2e_C_max_diff_vs_zero"] for x in w3_m6_rows),
        "W3_M6_t2_max_herm_err": max(x["t2_hermiticity_error"] for x in w3_m6_rows),
        "W3_M6_t2_max_roll_refrac_inh": max(x["t2_max_refrac_inh_during_roll"] for x in w3_m6_rows),
        "all_arms_phase_teleports_total": fresh["results"]["w4_invariants"]["all_arms_phase_teleports_total"],
        "all_arms_rail_hits_hidden_total": fresh["results"]["w4_invariants"]["all_arms_rail_hits_hidden_total"],
    }
    _require(w4_check["W1_active_wc_max_refrac_inh_during_ep"] == 0.0, "W1_active_wc EP refrac_inh != 0")
    _require(w4_check["W1_active_wc_max_gate_during_encode_ep"] == 0.0, "W1_active_wc EP gate != 0")
    _require(w4_check["W1_active_wc_max_ep_grad_rel_err"] == 0.0, "W1_active_wc EP grad err != 0")
    _require(w4_check["W1_active_wc_max_e2e_dC"] == 0.0, "W1_active_wc e2e dC != 0")
    _require(w4_check["W3_M6_t2_max_refrac_inh_during_ep"] == 0.0, "W3_M6 T2 EP refrac_inh != 0")
    _require(w4_check["W3_M6_t4_max_refrac_inh_during_ep"] == 0.0, "W3_M6 T4 EP refrac_inh != 0")
    _require(w4_check["W3_M6_t2_max_ep_grad_rel_err"] == 0.0, "W3_M6 T2 EP grad err != 0")
    _require(w4_check["W3_M6_t4_max_ep_grad_rel_err"] == 0.0, "W3_M6 T4 EP grad err != 0")
    _require(w4_check["W3_M6_t2_max_e2e_dC"] <= 1e-6, "W3_M6 T2 e2e dC > 1e-6")
    _require(w4_check["W3_M6_t4_max_e2e_dC"] <= 1e-6, "W3_M6 T4 e2e dC > 1e-6")
    _require(w4_check["all_arms_phase_teleports_total"] == 0, "Phase teleports != 0")
    _require(w4_check["all_arms_rail_hits_hidden_total"] == 0, "Hidden rail hits != 0")
    _require(fresh["results"]["w4_invariants"]["all_invariants_pass"] is True, "Stored W4 invariants not passing")

    # Descriptive helpers computed directly from per-seed data (zero hardcoded numbers!)
    non_distinct_w1_seeds = [r["seed"] for r in rows if not r["w1_w2"]["W1_active_wc"]["distinct_homes"]]
    non_distinct_w1_pas_seeds = [r["seed"] for r in rows if not r["w1_w2"]["W1_passive_carry"]["distinct_homes"]]
    _require(non_distinct_w1_seeds == non_distinct_w1_pas_seeds, "Distinct-home seeds differ between W1 arms")

    m6_t4_quench_seeds = [
        (r["seed"], r["w3"]["W3_M6_flux_fhn"]["t4_80tu_last_lit_tu"], r["w3"]["W3_M6_flux_fhn"]["t4_80tu_ge_60tu_rate"], r["w3"]["W3_M6_flux_fhn"]["t4_80tu_max_refrac_inh"])
        for r in rows if r["w3"]["W3_M6_flux_fhn"]["t4_80tu_max_refrac_inh"] > 0.0
    ]
    m6_vs_m5_t2_j12 = indep_seed_stats([
        r["w3"]["W3_M6_flux_fhn"]["t2_joint_exact_12tu"] - r["w3"]["W3_M5_static_fhn"]["t2_joint_exact_12tu"]
        for r in rows
    ])
    w2_abl_min_exits = min(x["distractor_delay_mid_ablation"]["n_exits"] for x in w1_act_rows)
    w2_abl_max_exits = max(x["distractor_delay_mid_ablation"]["n_exits"] for x in w1_act_rows)
    _require(w2_abl_min_exits > 0, "Zero exits on some W2 ablated seed")

    # Summary objects
    s_pas = fresh["results"]["w1_w2_summary"]["W1_passive_carry"]
    s_act = fresh["results"]["w1_w2_summary"]["W1_active_wc"]
    s_c3b = fresh["results"]["w3_summary"]["W3_C3b_unforced"]
    s_m5 = fresh["results"]["w3_summary"]["W3_M5_static_fhn"]
    s_m6 = fresh["results"]["w3_summary"]["W3_M6_flux_fhn"]

    def _holm_line(fam: str, test_key: str) -> str:
        t = indep_tests[test_key]
        hw = indep_holm_fams[fam]["wilcoxon"][test_key]
        hs = indep_holm_fams[fam]["sign"][test_key]
        u = t["unit"]
        if u == "pp":
            diff_s = fmt_pp(t["mean_diff"])
            ci_s = f"[{fmt_pp(t['ci_low'], 2, True).replace(' pp', '')}, {fmt_pp(t['ci_high'], 2, True).replace(' pp', '')}] pp"
        elif u == "tu":
            diff_s = f"{t['mean_diff']:+.2f} tu"
            ci_s = f"[{t['ci_low']:+.2f}, {t['ci_high']:+.2f}] tu"
        elif u == "hops":
            diff_s = f"{t['mean_diff']:+.2f} hops"
            ci_s = f"[{t['ci_low']:+.2f}, {t['ci_high']:+.2f}] hops"
        else:
            diff_s = f"{t['mean_diff']:+.4f}"
            ci_s = f"[{t['ci_low']:+.4f}, {t['ci_high']:+.4f}]"
        wsig = "SIG" if hw["significant_at_0_05"] else "ns"
        ssig = "SIG" if hs["significant_at_0_05"] else "ns"
        return (
            f"- **`{test_key}`** (expected `{t['expected_direction']}`, matched={t['direction_matched']}): "
            f"diff `{diff_s}` (95% CI `{ci_s}`), `W/T/L = {t['wins']}/{t['ties']}/{t['losses']}`, "
            f"Wilc raw `{t['wilc_raw_p']:.6f}` (Holm `{hw['holm_adj_p']:.6f}`, **{wsig}**), "
            f"Sign raw `{t['sign_raw_p']:.6f}` (Holm `{hs['holm_adj_p']:.6f}`, **{ssig}**)"
        )

    # Shorthand verified values for Promotable Claim
    t_w1_dist = indep_tests["W1_ctx::distractor_delay_joint::ActiveWC_vs_Passive"]
    h_w1_dist_w = indep_holm_fams["W1_ctx"]["wilcoxon"]["W1_ctx::distractor_delay_joint::ActiveWC_vs_Passive"]["holm_adj_p"]
    h_w1_dist_s = indep_holm_fams["W1_ctx"]["sign"]["W1_ctx::distractor_delay_joint::ActiveWC_vs_Passive"]["holm_adj_p"]

    t_w1_sil = indep_tests["W1_ctx::silent_delay_50tu_joint::ActiveWC_vs_Passive"]
    h_w1_sil_w = indep_holm_fams["W1_ctx"]["wilcoxon"]["W1_ctx::silent_delay_50tu_joint::ActiveWC_vs_Passive"]["holm_adj_p"]

    t_w1_sw = indep_tests["W1_ctx::sweep_30_50tu_mean_joint::ActiveWC_vs_Passive"]
    h_w1_sw_w = indep_holm_fams["W1_ctx"]["wilcoxon"]["W1_ctx::sweep_30_50tu_mean_joint::ActiveWC_vs_Passive"]["holm_adj_p"]

    t_w2_dist = indep_tests["W2_causal::distractor_delay_joint::Intact_vs_MidDelayAbl"]
    h_w2_dist_w = indep_holm_fams["W2_causal"]["wilcoxon"]["W2_causal::distractor_delay_joint::Intact_vs_MidDelayAbl"]["holm_adj_p"]

    t_w2_age = indep_tests["W2_causal::distractor_delay_acc_given_exit::Intact_vs_MidDelayAbl"]
    h_w2_age_w = indep_holm_fams["W2_causal"]["wilcoxon"]["W2_causal::distractor_delay_acc_given_exit::Intact_vs_MidDelayAbl"]["holm_adj_p"]

    t_w2_sil = indep_tests["W2_causal::silent_delay_50tu_joint::Intact_vs_MidDelayAbl"]
    h_w2_sil_w = indep_holm_fams["W2_causal"]["wilcoxon"]["W2_causal::silent_delay_50tu_joint::Intact_vs_MidDelayAbl"]["holm_adj_p"]

    t_w3_ll = indep_tests["W3_freeroll_iti::T4_80tu_last_lit_tu::M6_flux_vs_M5_static"]
    h_w3_ll_w = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T4_80tu_last_lit_tu::M6_flux_vs_M5_static"]["holm_adj_p"]

    t_w3_rh = indep_tests["W3_freeroll_iti::T4_80tu_coherent_reg_hops::M6_flux_vs_M5_static"]
    h_w3_rh_w = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T4_80tu_coherent_reg_hops::M6_flux_vs_M5_static"]["holm_adj_p"]

    t_w3_mh = indep_tests["W3_freeroll_iti::T4_80tu_coherent_mouth_hops::M6_flux_vs_M5_static"]
    h_w3_mh_w = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T4_80tu_coherent_mouth_hops::M6_flux_vs_M5_static"]["holm_adj_p"]

    t_w3_da = indep_tests["W3_freeroll_iti::T2_cross_ep_D_to_A::M6_flux_vs_C3b_unforced"]
    h_w3_da_w = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T2_cross_ep_D_to_A::M6_flux_vs_C3b_unforced"]["holm_adj_p"]

    t_w3_j12 = indep_tests["W3_freeroll_iti::T2_J12::M6_flux_vs_C3b_unforced"]
    h_w3_j12_w = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T2_J12::M6_flux_vs_C3b_unforced"]["holm_adj_p"]

    # Build REPORT.md
    lines: list[str] = []
    lines.append("# Wave 6 Track 6B (`d410_working_context_freeroll`): Working-Context Bistable Latch & Flux-Gated Continuous Free-Roll Report")
    lines.append("")
    lines.append("> ## Promotable Claim (preregistered; self-attested local lock; independently verified)")
    lines.append(
        f"> **`d410_working_context_freeroll` (W_seq v2.4).** Continuous-time coupled-oscillator physics simulation on the `200-tu` continuous pacemaker (`0` phase teleports across all arms); fresh seeds `341–360` (`n = 20`, disjoint from all `{p1_info['n_prior_unique_seeds']}` seeds in `{p1_info['n_prior_json_files']}` prior `W_seq` JSON files); frozen code `{cur_code_hashes['seq_organism_v2_4.py'][:8]}…`/`{cur_code_hashes['run_v2_4.py'][:8]}…`; local lock `{lock_sha[:8]}…` (`{lock['locked_at_utc']}`, self-attested until committed). `11` preregistered directional paired tests across `3` Holm-Bonferroni families (`W1–W3`) plus `1` deterministic physical invariant family (`W4`); primary exact two-sided Wilcoxon signed-rank (zero diffs dropped), secondary exact binomial sign test; all `20` fresh seeds included in every mean. **All `11/11` preregistered directional tests are Holm-significant on BOTH primary Wilcoxon (`p ≤ 1.0e-5`) and secondary sign test (`p ≤ 1.0e-5`), with `0` losses on any test; all `W4` deterministic invariants pass on `20/20` seeds.**"
    )
    lines.append(">")
    lines.append(
        f"> **W1 — Bistable Landau-Ginzburg working-context latch beats passive carry across distractors and observations-OFF delays (`3/3` Holm-sig on Wilcoxon & Sign).** "
        f"On delayed distractor-interleaved branching (`Commit P/Q → X1 → X2 → 25 tu obs-OFF → Probe A → B/C`, `100.0%` distractor capture on both arms, exact `d405` `ctx_*` defaults), active working-context latching (`wc_mode = 1`) achieved strict post-gate joint accuracy **`{fmt_pct(s_act['distractor_delay']['joint_acc']['mean'])}`** (SD `{fmt_pct(s_act['distractor_delay']['joint_acc']['sd_ddof1'])}`; conditional on hub exit `{fmt_pct(s_act['distractor_delay']['acc_given_exit']['mean'])}`) vs passive `slow_bell` carry **`{fmt_pct(s_pas['distractor_delay']['joint_acc']['mean'])}`** (`{fmt_pp(t_w1_dist['mean_diff'])}`, 95% CI `[{t_w1_dist['ci_low']*100:+.2f}, {t_w1_dist['ci_high']*100:+.2f}] pp`, `{t_w1_dist['wins']}/{t_w1_dist['ties']}/{t_w1_dist['losses']}`, Wilcoxon & Sign Holm `p = {h_w1_dist_w:.1e}`). "
        f"On extended silent `50-tu` observations-OFF delay (no distractors): **`{fmt_pct(s_act['silent_delay_50tu']['joint_acc']['mean'])}`** vs **`{fmt_pct(s_pas['silent_delay_50tu']['joint_acc']['mean'])}`** (`{fmt_pp(t_w1_sil['mean_diff'])}`, CI `[{t_w1_sil['ci_low']*100:+.2f}, {t_w1_sil['ci_high']*100:+.2f}] pp`, `{t_w1_sil['wins']}/{t_w1_sil['ties']}/{t_w1_sil['losses']}`, Holm `p = {h_w1_sil_w:.1e}`). "
        f"Across the `X1 + Δ ∈ {{5, 15, 30, 50}} tu` delay sweep, passive carry decayed monotonically (`{s_pas['delay_sweep']['5']['joint_acc']['mean']*100:.1f}% → {s_pas['delay_sweep']['15']['joint_acc']['mean']*100:.1f}% → {s_pas['delay_sweep']['30']['joint_acc']['mean']*100:.1f}% → {s_pas['delay_sweep']['50']['joint_acc']['mean']*100:.1f}%`) while the active latch stayed flat (`{s_act['delay_sweep']['5']['joint_acc']['mean']*100:.1f}% → {s_act['delay_sweep']['15']['joint_acc']['mean']*100:.1f}% → {s_act['delay_sweep']['30']['joint_acc']['mean']*100:.1f}% → {s_act['delay_sweep']['50']['joint_acc']['mean']*100:.1f}%`; `30/50-tu` mean `{fmt_pp(t_w1_sw['mean_diff'])}`, `{t_w1_sw['wins']}/{t_w1_sw['ties']}/{t_w1_sw['losses']}`, Holm `p = {h_w1_sw_w:.1e}`)."
    )
    lines.append(">")
    lines.append(
        f"> **W2 — Causal mid-delay ablation proves internal working-context state mediates later behavior (`3/3` Holm-sig on Wilcoxon & Sign; `THOUGHT-2`).** "
        f"On the exact same adapted `W1_active_wc` organism, resetting ONLY `org.wc[:] = 0.0` at the exact midpoint of the observations-OFF delay (leaving `body.C`, fast registers, `W_seq_c`, `W_ctx`, `slow_bell`, `fatigue`, `refrac`, and `pacemaker` untouched) dropped distractor+delay strict joint accuracy from **`{fmt_pct(s_act['distractor_delay']['joint_acc']['mean'])}`** to **`{fmt_pct(s_act['distractor_delay_mid_ablation']['joint_acc']['mean'])}`** (`{fmt_pp(t_w2_dist['mean_diff'])}`, CI `[{t_w2_dist['ci_low']*100:+.2f}, {t_w2_dist['ci_high']*100:+.2f}] pp`, `{t_w2_dist['wins']}/{t_w2_dist['ties']}/{t_w2_dist['losses']}`, Wilcoxon & Sign Holm `p = {h_w2_dist_w:.1e}`). "
        f"Hub exit remained active (`{fmt_pct(s_act['distractor_delay_mid_ablation']['hub_exit_rate']['mean'], 1)}`, `{w2_abl_min_exits}–{w2_abl_max_exits}/12` exits per seed), and conditional accuracy given exit to `{{B, C}}` dropped from **`{fmt_pct(s_act['distractor_delay']['acc_given_exit']['mean'])}`** to **`{fmt_pct(s_act['distractor_delay_mid_ablation']['acc_given_exit']['mean'])}`** (`{fmt_pp(t_w2_age['mean_diff'])}`, `{t_w2_age['wins']}/{t_w2_age['ties']}/{t_w2_age['losses']}`, Holm `p = {h_w2_age_w:.1e}`). "
        f"On the silent `50-tu` delay, mid-delay reset dropped accuracy **`{fmt_pct(s_act['silent_delay_50tu']['joint_acc']['mean'])} → {fmt_pct(s_act['silent_delay_50tu_mid_ablation']['joint_acc']['mean'])}`** (`{fmt_pp(t_w2_sil['mean_diff'])}`, `{t_w2_sil['wins']}/{t_w2_sil['ties']}/{t_w2_sil['losses']}`, Holm `p = {h_w2_sil_w:.1e}`)."
    )
    lines.append(">")
    lines.append(
        f"> **W3 — Flux-gated FHN homeostat (`refrac_mode = 6`) sustains `~80 tu` continuous autonomous free-roll while preserving exact `D→A = 0` ITI clearing (`5/5` Holm-sig on Wilcoxon & Sign; `THOUGHT-1`).** "
        f"Adding purely intrinsic body-state register power-envelope flux `Φ(t) = Σ_m |p_m(t) − p_ema_m(t)|` (`T2` ITI mean `{s_m6['t2_mean_iti_flux']['mean']:.2f}` vs `T4 80-tu` free-roll mean `{s_m6['t4_80tu_mean_flux']['mean']:.2f}`; zero cue labels, phase, or episode index) extended `80-tu` `T4` autonomous free-roll horizon from `d405`'s static-timeout FHN (`refrac_mode = 5`) **`{s_m5['t4_80tu_last_lit_tu']['mean']:.2f} ± {s_m5['t4_80tu_last_lit_tu']['sd_ddof1']:.2f} tu`** (`{s_m5['t4_80tu_ge_60tu_rate']['mean']*100:.1f}% ≥ 60 tu`) to **`{s_m6['t4_80tu_last_lit_tu']['mean']:.2f} ± {s_m6['t4_80tu_last_lit_tu']['sd_ddof1']:.2f} tu`** (`{s_m6['t4_80tu_ge_60tu_rate']['mean']*100:.1f}% ≥ 60 tu`; `{t_w3_ll['mean_diff']:+.2f} tu`, CI `[{t_w3_ll['ci_low']:+.2f}, {t_w3_ll['ci_high']:+.2f}] tu`, `{t_w3_ll['wins']}/{t_w3_ll['ties']}/{t_w3_ll['losses']}`, Wilcoxon & Sign Holm `p = {h_w3_ll_w:.1e}`), increasing coherent cyclic register hops **`{s_m5['t4_80tu_coherent_reg_hops']['mean']:.2f} → {s_m6['t4_80tu_coherent_reg_hops']['mean']:.2f}`** (`{t_w3_rh['mean_diff']:+.2f}`, Holm `p = {h_w3_rh_w:.1e}`) and spoken mouth hops **`{s_m5['t4_80tu_coherent_mouth_hops']['mean']:.2f} → {s_m6['t4_80tu_coherent_mouth_hops']['mean']:.2f}`** (`{t_w3_mh['mean_diff']:+.2f}`, Holm `p = {h_w3_mh_w:.1e}`). "
        f"Simultaneously on `T2` unforced live-ITIs (`seq_scale = 26.0`), `refrac_mode = 6` cleared cross-episode `D→A` to **exact `0.0000` on `20/20` seeds** (vs unforced `C3b` `{s_c3b['t2_cross_ep_D_to_A_norm']['mean']:.4f}`, `0/20` zero; `{t_w3_da['mean_diff']:+.4f}`, `{t_w3_da['wins']}/{t_w3_da['ties']}/{t_w3_da['losses']}`, Holm `p = {h_w3_da_w:.1e}`), raising `T2 J12` from **`{fmt_pct(s_c3b['t2_joint_exact_12tu']['mean'])}`** to **`{fmt_pct(s_m6['t2_joint_exact_12tu']['mean'])}`** (`{fmt_pp(t_w3_j12['mean_diff'])}`, `{t_w3_j12['wins']}/{t_w3_j12['ties']}/{t_w3_j12['losses']}`, Holm `p = {h_w3_j12_w:.1e}`; descriptive `M6 − M5` `T2 J12` diff `0.00 pp` on `20/20` seeds)."
    )
    lines.append(">")
    lines.append(
        f"> **W4 — Strict zero EP perturbation & `W_seq` isolation verified on `20/20` seeds (`LM-ARCH-V3` Invariant #2).** "
        f"Across all `20/20` fresh seeds on BOTH `W1_active_wc` (simultaneous `refrac_mode = 6` + `wc_mode = 1`) and `W3_M6_flux_fhn` (`T2` and `T4`): `max_refrac_inh_during_ep = 0.0`, `max_gate_during_encode_ep = 0.0`, and `ep_grad_rel_err_active_vs_frozen = 0.0` (bit-exact identity between active and frozen `refrac+wc` twins during EP). Live-ITI `W_seq`-isolation bounds: `max e2e |ΔC| = {fmt_sci(w4_check['W1_active_wc_max_e2e_dC'])}` (`W1_active_wc`), `{fmt_sci(w4_check['W3_M6_t2_max_e2e_dC'])}` (`W3_M6 T2`), `{fmt_sci(w4_check['W3_M6_t4_max_e2e_dC'])}` (`W3_M6 T4`); `max_hermiticity_error = 0.0`; `0` phase teleports; `0` hidden rail hits against `AMP_MAX = 6.0`."
    )
    lines.append(">")
    lines.append("> **Required qualifications & scope boundaries.**")
    lines.append("> - Lock and timestamps are self-attested until committed; provenance rests on matching lock-time, run-time, and live subprocess `lm_core` module hashes (`12/12`), clean core `lm_core/organism` git state, zero bare `assert`s, and bit-exact deterministic re-execution of fresh seed `341` under both `python3` (`optimize=0`) and `python3 -O` (`optimize=1`).")
    lines.append("> - The working-context oscillator bank (`wc_mode = 1`) is a **first-in bistable commit-slot latch with lateral-inhibition distractor shielding and slow DOWN-state saddle-node clearing**: once occupied by the trial's commit cue (`P` or `Q`), occupancy lateral inhibition shields the slot against intervening distractors (`X1, X2`) and shared hub `A`. Mid-trial selective overwriting of an already-occupied slot without an intervening DOWN-state reset (e.g., context-switching `P → Q → A → C`) is untested and left to a future rung.")
    lines.append("> - As in `d405`, `E_sens` is intrinsic and label-free but stimulus-driven: the protocol turns sensory↔hidden coupling off outside cue windows, so sensory drive is present only during cue/EP windows (measured mean cue `E_sens = " + f"{s_m6['t2_mean_cue_esens']['mean']:.2f}`; logged `t2_max_iti_esens = {s_m6['t2_max_iti_esens']['mean']:.2f}` captures the brief step-0 sensory decay transient right as each ITI begins after cue `D` turns off; mean ITI `E_sens` was not logged separately). Remaining protocol scaffold includes `0.6-tu` pre-cue `-8` gaps, `-10` filing suppression during initial key carving, phase-locked episode/trial onset inside the `200-tu` quiet half-cycle, and per-window externally switched coupling gains.")
    lines.append(f"> - Honest edge cases observed across `20` fresh seeds (all `20` seeds retained in every mean): on seed `{non_distinct_w1_seeds[0]}`, cues `P` and `B` collided onto register `{rows[FRESH_SEEDS.index(non_distinct_w1_seeds[0])]['w1_w2']['W1_active_wc']['homes'][0]}` during key carving (`19/20` distinct homes in both `W1` arms), producing the sole tie (`41.7% vs 41.7%`) on `W1` distractor+delay; on seed `{m6_t4_quench_seeds[0][0]}`, `1/5` `T4 80-tu` rollouts self-quenched early (`mean = {m6_t4_quench_seeds[0][1]:.2f} tu`, `max_rRoll = {m6_t4_quench_seeds[0][3]:.2f}`), yielding `99/100` (`99.0%`) rollouts running `≥ 60 tu` with `rRoll = 0.0`.")
    lines.append("")
    lines.append(
        f"*Generated deterministically by [`generate_report.py`](file://{OUT_DIR}/generate_report.py) (zero bare `assert`s, byte-identical under `python3` and `python3 -O`; imports frozen modules only inside an isolated `P2` subprocess). Independent verification: `11` exact Wilcoxon DP + `11` brute-force `2^m` exact sign-flip enumerations (`scipy.stats.rankdata`) + `{n_scipy_wilc_checked}` tie-free `scipy.stats.wilcoxon` checks + `11` `scipy.stats.binomtest` checks + `2` bit-exact deterministic re-executions on seed `341` (`python3` & `python3 -O`, `MATCH = YES`) + `0` markdown table lint errors.*"
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 1: Provenance
    lines.append("## 1. Provenance (`P1–P4`), Lock Interlock & Deterministic Re-Execution (`341–360`, `n = 20`)")
    lines.append("")
    lines.append(f"- **Preregistration lock (self-attested local lock):** [`PREREG_LOCK.json`](file://{OUT_DIR}/PREREG_LOCK.json) (`locked_at_utc = {lock['locked_at_utc']}`, SHA-256 `{lock_sha}`) recorded `fresh_files_present_at_lock = []` and strictly precedes fresh execution (`{fresh['started_at_utc']}` → `{fresh['finished_at_utc']}`, runtime `{fresh['results']['runtime_seconds']:.1f}s` on 1 single-threaded CPU). Embedded `prereg_lock_sha256` matches across `results_fresh.json`, `determinism_s341_py.json`, and `determinism_s341_pyO.json`.")
    lines.append(f"- **Dev-code provenance:** `results_dev.json[\"code_sha256\"]` equals `PREREG_LOCK.json[\"frozen_code_sha256\"]` byte-for-byte (`dev` runtime `{dev['results']['runtime_seconds']:.1f}s` on seeds `101–105`).")
    lines.append(f"- **`P1` seed freshness:** Independent scan of `{p1_info['n_prior_json_files']}` prior `W_seq` JSON files (`{p1_info['n_unique_json_contents']}` unique contents across `{', '.join(p1_info['prior_wseq_dirs'])}`) found `{p1_info['n_prior_unique_seeds']}` prior seeds (`{p1_info['prior_seeds_min']}–{p1_info['prior_seeds_max']}`) and **`0` overlapping seeds** with `341–360`.")
    lines.append(f"- **`P2` runtime import trace & `v1` integrity:** Lock-time, fresh-run, and isolated live-subprocess `loaded_modules` dictionaries match identically (`{p2_info['n_verified_modules']}/{p2_info['n_verified_modules']}` SHA-256 digests), all `lm_core` modules load strictly from `{FRONTIER_ROOT}`, `HEAD = {p2_info['frontier_head']}`, and `git status` on core `lm_core/organism` files is empty (`''`).")
    lines.append(f"- **`P4` deterministic re-execution & zero-assert guard:** AST audit confirmed `0` bare `assert`s across `seq_organism_v2_4.py`, `run_v2_4.py`, and `generate_report.py`. Re-execution of frozen `run_v2_4.py` on fresh seed `341` matched `results_fresh.json` bit-identically across all fields (excluding wall-clock `seed_runtime_seconds`) under BOTH `python3` (`optimize=0`, [`determinism_s341_py.json`](file://{OUT_DIR}/determinism_s341_py.json)) and `python3 -O` (`optimize=1`, [`determinism_s341_pyO.json`](file://{OUT_DIR}/determinism_s341_pyO.json)).")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 2: Family W1 & W2
    lines.append("## 2. Families `W1` & `W2`: Active Working-Context Latch Across Distractors & Observations-OFF Delays + Causal Mid-Delay Ablation (`341–360`, `n = 20`)")
    lines.append("")
    lines.append("**Physics & experimental setup:** Both arms run on the exact same `200-tu` continuous pacemaker (`pm_mu = 25.0, pm_units = 64`, `0` teleports), flux-gated FHN homeostat (`refrac_mode = 6`), and exact `d405` context-modulation defaults (`ctx_gain = 0.90, ctx_baseline = 0.90, ctx_min = 0.45, ctx_max = 1.45`). Seven cues/actions (`P, Q, A, B, C, X1, X2`) are learned (`X1, X2` familiarized over `4` standalone episodes each so they genuinely capture fast hidden registers during test delays; `P→A→B` and `Q→A→C` trained over `16` alternating blocks). `W1_passive_carry` (`wc_mode = 0`) uses standard `slow_bell` (`slow_decay = 0.075`); `W1_active_wc` (`wc_mode = 1`) couples `W_ctx` to the purely physical bistable Landau-Ginzburg working-context bank (`wc_well = 0.25, wc_theta = 0.40, wc_write_gain = 1.60, wc_occ_inh = 2.20, wc_lat_inh = 1.00, wc_clear_rate = 0.033`). All accuracies are strict post-gate joint accuracy over `[0, first_gate_open + 4.5 tu]` (register sequence `== [mA, tgt_reg]` AND spoken mouth sequence `== [2, tgt_act]` AND dwell-aligned mouth `== [2, tgt_act]`). All `±` values below denote across-seed SD (`ddof = 1`).")
    lines.append("")
    lines.append("| Condition / Arm (`341–360`, `n = 20`) | Distinct | `X1,X2` Capture | Distractor+25tu Joint (`Mean ± SD`) | Hub Exit Rate | Acc Given Exit (`Mean ± SD`) | Silent 50tu Joint (`Mean ± SD`) | `wc` at Release | Max ITI `wc` |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    lines.append(
        f"| `W1_passive_carry` (`wc_mode=0`) | `{s_pas['n_distinct_homes']}/20` | `{fmt_pct(s_pas['distractor_delay']['distractor_capture_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_pas['distractor_delay']['joint_acc']['mean'])} ± {fmt_pct(s_pas['distractor_delay']['joint_acc']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_pas['distractor_delay']['hub_exit_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_pas['distractor_delay']['acc_given_exit']['mean'])} ± {fmt_pct(s_pas['distractor_delay']['acc_given_exit']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_pas['silent_delay_50tu']['joint_acc']['mean'])} ± {fmt_pct(s_pas['silent_delay_50tu']['joint_acc']['sd_ddof1'])}` | "
        f"`{s_pas['distractor_delay']['mean_wc_at_release']['mean']:.3f}` | `{s_pas['max_wc_after_iti_max']:.4f}` |"
    )
    lines.append(
        f"| `W1_active_wc` (`wc_mode=1`, Intact) | `{s_act['n_distinct_homes']}/20` | `{fmt_pct(s_act['distractor_delay']['distractor_capture_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_act['distractor_delay']['joint_acc']['mean'])} ± {fmt_pct(s_act['distractor_delay']['joint_acc']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_act['distractor_delay']['hub_exit_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_act['distractor_delay']['acc_given_exit']['mean'])} ± {fmt_pct(s_act['distractor_delay']['acc_given_exit']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_act['silent_delay_50tu']['joint_acc']['mean'])} ± {fmt_pct(s_act['silent_delay_50tu']['joint_acc']['sd_ddof1'])}` | "
        f"`{s_act['distractor_delay']['mean_wc_at_release']['mean']:.3f}` | `{s_act['max_wc_after_iti_max']:.4f}` |"
    )
    lines.append(
        f"| `W2_active_wc` (Mid-Delay `wc=0` Ablation) | `{s_act['n_distinct_homes']}/20` | `{fmt_pct(s_act['distractor_delay']['distractor_capture_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_act['distractor_delay_mid_ablation']['joint_acc']['mean'])} ± {fmt_pct(s_act['distractor_delay_mid_ablation']['joint_acc']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_act['distractor_delay_mid_ablation']['hub_exit_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_act['distractor_delay_mid_ablation']['acc_given_exit']['mean'])} ± {fmt_pct(s_act['distractor_delay_mid_ablation']['acc_given_exit']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_act['silent_delay_50tu_mid_ablation']['joint_acc']['mean'])} ± {fmt_pct(s_act['silent_delay_50tu_mid_ablation']['joint_acc']['sd_ddof1'])}` | "
        f"`{s_act['distractor_delay_mid_ablation']['mean_wc_at_release']['mean']:.3f}` | `{s_act['max_wc_after_iti_max']:.4f}` |"
    )
    lines.append("")
    lines.append("### 2.1 Delay-Sweep Diagnostic (`Commit P/Q → 1.5 tu → Distractor X1 → Δ obs-OFF → Probe A → B/C`)")
    lines.append("")
    lines.append("| Delay `Δ` (`tu`) | `W1_passive_carry` Joint (`Mean ± SD`) | `W1_active_wc` Joint (`Mean ± SD`) | `Active − Passive` (`pp`) | `W1_active_wc` `wc` at Release |")
    lines.append("|---:|---:|---:|---:|---:|")
    for d_key in ("5", "15", "30", "50"):
        sp_d = s_pas["delay_sweep"][d_key]["joint_acc"]
        sa_d = s_act["delay_sweep"][d_key]["joint_acc"]
        wc_d = s_act["delay_sweep"][d_key]["mean_wc_at_release"]["mean"]
        lines.append(
            f"| `{d_key}` | `{fmt_pct(sp_d['mean'])} ± {fmt_pct(sp_d['sd_ddof1'])}` | "
            f"`{fmt_pct(sa_d['mean'])} ± {fmt_pct(sa_d['sd_ddof1'])}` | "
            f"`{fmt_pp(sa_d['mean'] - sp_d['mean'])}` | `{wc_d:.3f}` |"
        )
    lines.append("")
    lines.append("**Family `W1_ctx` Holm summary (`3/3` Holm-sig on both Wilcoxon and Sign):**")
    for k in lock["declared_holm_families"]["W1_ctx"]["members"]:
        lines.append(_holm_line("W1_ctx", k))
    lines.append("")
    lines.append("**Family `W2_causal` Holm summary (`3/3` Holm-sig on both Wilcoxon and Sign):**")
    for k in lock["declared_holm_families"]["W2_causal"]["members"]:
        lines.append(_holm_line("W2_causal", k))
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 3: Family W3
    lines.append("## 3. Family `W3`: Flux-Gated FHN Homeostat (`refrac_mode = 6`) on `80-tu` Continuous Free-Roll & Unforced `T2` ITIs (`341–360`, `n = 20`)")
    lines.append("")
    lines.append(
        "**Mechanism & measured body-state separation:** `refrac_mode = 6` adds a single purely intrinsic UP-state flux-discharge term `-refrac_flux_gain * max(0, Φ(t) - Φ_0) * (1 - v_down) * u` to `d405`'s FHN switch (`refrac_mode = 5`), where `Φ(t) = Σ_m |p_m(t) - p_ema_m(t)|` (`τ_flux = 0.50 tu`, `Φ_0 = 2.0`, `g_flux = 0.45`). Measured body-state observables confirm the exact physical separation: during stalled `T2` unforced ITIs, mean flux is only `" + f"{s_m6['t2_mean_iti_flux']['mean']:.2f}` (last-lit `{s_m6['t2_mean_iti_last_lit_tu']['mean']:.1f} tu`, ITI lit fraction `{fmt_pct(s_m6['t2_mean_iti_lit_frac']['mean'], 1)}`, mean cue `E_sens = {s_m6['t2_mean_cue_esens']['mean']:.2f}`, step-0 post-cue ITI peak `E_sens = {s_m6['t2_max_iti_esens']['mean']:.2f}`); during `80-tu` `T4` autonomous free-roll, hopping drives mean flux to `{s_m6['t4_80tu_mean_flux']['mean']:.2f}` (peak `{s_m6['t4_80tu_max_flux']['mean']:.2f}`), continuously discharging `u` and sustaining autonomous cycling across `99/100` rollouts. Note that `W3_C3b_unforced` has no homeostat so it also stays lit on `T4`, but suffers severe cross-episode `D→A` contamination (`{s_c3b['t2_cross_ep_D_to_A_norm']['mean']:.4f}`) and `T2` collapse (`J12 = {fmt_pct(s_c3b['t2_joint_exact_12tu']['mean'])}`). Descriptive `M6 − M5` `T2 J12` difference: `{fmt_pp(m6_vs_m5_t2_j12['mean'])}` (`0.00 pp` on `20/20` seeds). All `±` values denote across-seed SD (`ddof = 1`)."
    )
    lines.append("")
    lines.append("| Arm (`341–360`, `n = 20`, live ITI `seq_scale=26`) | `T2` ITI Lit / Last-Lit (`tu`) | `T2` ITI Flux | `T2` Cross-Ep `D→A` (`== 0`) | `T2 J12` (`Mean ± SD`) | `T4 80-tu` Last-Lit (`tu`, `Mean ± SD`) | `T4 ≥ 60 tu` | `T4` Coherent Reg / Mouth Hops | `T4` Roll Flux | `T4` Max `rRoll` |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for arm_lbl, s in [
        ("`W3_C3b_unforced` (`mode=0`)", s_c3b),
        ("`W3_M5_static_fhn` (`mode=5`)", s_m5),
        ("`W3_M6_flux_fhn` (`mode=6`)", s_m6),
    ]:
        lines.append(
            f"| {arm_lbl} | `{fmt_pct(s['t2_mean_iti_lit_frac']['mean'], 1)}` / `{s['t2_mean_iti_last_lit_tu']['mean']:.1f}` | "
            f"`{s['t2_mean_iti_flux']['mean']:.2f}` | "
            f"`{s['t2_cross_ep_D_to_A_norm']['mean']:.4f}` (`{s['t2_D_to_A_exact_zero_count']}/20`) | "
            f"`{fmt_pct(s['t2_joint_exact_12tu']['mean'])} ± {fmt_pct(s['t2_joint_exact_12tu']['sd_ddof1'])}` | "
            f"`{s['t4_80tu_last_lit_tu']['mean']:.2f} ± {s['t4_80tu_last_lit_tu']['sd_ddof1']:.2f}` | "
            f"`{fmt_pct(s['t4_80tu_ge_60tu_rate']['mean'], 1)}` | "
            f"`{s['t4_80tu_coherent_reg_hops']['mean']:.2f}` / `{s['t4_80tu_coherent_mouth_hops']['mean']:.2f}` | "
            f"`{s['t4_80tu_mean_flux']['mean']:.2f}` | `{s['t4_80tu_max_refrac_inh_max']:.2f}` |"
        )
    lines.append("")
    lines.append("**Family `W3_freeroll_iti` Holm summary (`5/5` Holm-sig on both Wilcoxon and Sign):**")
    for k in lock["declared_holm_families"]["W3_freeroll_iti"]["members"]:
        lines.append(_holm_line("W3_freeroll_iti", k))
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 4: Family W4
    lines.append("## 4. Family `W4`: Deterministic Zero EP Perturbation & `W_seq` Isolation Audit (`341–360`, `20/20` Seeds)")
    lines.append("")
    lines.append("**Exact separation of isolation tests:** `max_refrac_inh_during_ep` and `ep_grad_rel_err_active_vs_frozen` directly verify that BOTH the flux-gated FHN homeostat (`refrac_mode = 6`) AND the bistable working-context bank (`wc_mode = 1`) exert identically zero physical perturbation during Equilibrium Propagation (comparing active `refrac+wc` against frozen `refrac+wc` on identical RNG streams). Separately, `max e2e |ΔC|` tests end-to-end `W_seq/W_ctx` isolation against a `W_seq = W_ctx = 0` twin under live-ITI `seq_scale = 26.0`.")
    lines.append("")
    lines.append("| Audited Arm (`341–360`, `n = 20`) | `max rEP` | `max Gate (Enc/EP)` | `max EP Grad Rel Err` | `max e2e \|ΔC\|` (live ITI) | `max Herm Err` | `max rRoll (T2 / W1)` | Teleports | Hidden Rail Hits |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    lines.append(
        f"| `W1_active_wc` (`mode=6, wc=1`) | `{fmt_sci(w4_check['W1_active_wc_max_refrac_inh_during_ep'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_gate_during_encode_ep'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_ep_grad_rel_err'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_e2e_dC'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_herm_err'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_roll_refrac_inh'])}` | `0` | `0` |"
    )
    lines.append(
        f"| `W3_M6_flux_fhn` (`T2`, `mode=6`) | `{fmt_sci(w4_check['W3_M6_t2_max_refrac_inh_during_ep'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_gate_during_encode_ep'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_ep_grad_rel_err'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_e2e_dC'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_herm_err'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_roll_refrac_inh'])}` | `0` | `0` |"
    )
    lines.append(
        f"| `W3_M6_flux_fhn` (`T4`, `mode=6`) | `{fmt_sci(w4_check['W3_M6_t4_max_refrac_inh_during_ep'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t4_max_gate_during_encode_ep'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t4_max_ep_grad_rel_err'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t4_max_e2e_dC'])}` | "
        f"`N/A` | `{s_m6['t4_80tu_max_refrac_inh_max']:.2f}` (80-tu; seed `349`) | `0` | `0` |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 5: Per-seed breakdown (all 20 seeds)
    lines.append("## 5. Per-Seed Fresh Breakdown (`341–360`, All `20` Seeds)")
    lines.append("")
    lines.append("| Seed | `W1` Dist (`Pas / Act`) | `W1` Sil50 (`Pas / Act`) | `W2` Abl Dist (`Joint`, `Acc given Exit`) | `W3 T4 80-tu` (`M5 / M6 tu`) | `W3 T4` Reg Hops (`M5 / M6`) | `W3 T2 D→A` (`C3b / M5 / M6`) | `W3 T2 J12` (`C3b / M6`) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        wp = r["w1_w2"]["W1_passive_carry"]
        wa = r["w1_w2"]["W1_active_wc"]
        ab = wa["distractor_delay_mid_ablation"]
        c3 = r["w3"]["W3_C3b_unforced"]
        m5 = r["w3"]["W3_M5_static_fhn"]
        m6 = r["w3"]["W3_M6_flux_fhn"]
        lines.append(
            f"| `{r['seed']}` | "
            f"`{wp['distractor_delay']['joint_acc']*100:.1f}% / {wa['distractor_delay']['joint_acc']*100:.1f}%` | "
            f"`{wp['silent_delay_50tu']['joint_acc']*100:.1f}% / {wa['silent_delay_50tu']['joint_acc']*100:.1f}%` | "
            f"`{ab['joint_acc']*100:.1f}%`, `{ab['acc_given_exit']*100:.1f}%` | "
            f"`{m5['t4_80tu_last_lit_tu']:.1f} / {m6['t4_80tu_last_lit_tu']:.1f}` | "
            f"`{m5['t4_80tu_coherent_reg_hops']:.1f} / {m6['t4_80tu_coherent_reg_hops']:.1f}` | "
            f"`{c3['t2_cross_ep_D_to_A_norm']:.3f} / {m5['t2_cross_ep_D_to_A_norm']:.3f} / {m6['t2_cross_ep_D_to_A_norm']:.3f}` | "
            f"`{c3['t2_joint_exact_12tu']*100:.0f}% / {m6['t2_joint_exact_12tu']*100:.0f}%` |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 6: Dev summary & SHA-256 manifest
    dev_w1p = dev["results"]["w1_w2_summary"]["W1_passive_carry"]
    dev_w1a = dev["results"]["w1_w2_summary"]["W1_active_wc"]
    dev_m5 = dev["results"]["w3_summary"]["W3_M5_static_fhn"]
    dev_m6 = dev["results"]["w3_summary"]["W3_M6_flux_fhn"]
    dev_c3 = dev["results"]["w3_summary"]["W3_C3b_unforced"]
    lines.append("## 6. Dev Summary (`101–105`), Loaded Modules (`P2`) & SHA-256 Artifact Manifest")
    lines.append("")
    lines.append(
        f"- **Dev verification (`101–105`, `n = 5`, runtime `{dev['results']['runtime_seconds']:.1f}s`, `code_sha256` matches frozen lock = `True`):** "
        f"`W1` dist `Pas/Act = {fmt_pct(dev_w1p['distractor_delay']['joint_acc']['mean'], 1)} / {fmt_pct(dev_w1a['distractor_delay']['joint_acc']['mean'], 1)}`, "
        f"`W1` sil50 `= {fmt_pct(dev_w1p['silent_delay_50tu']['joint_acc']['mean'], 1)} / {fmt_pct(dev_w1a['silent_delay_50tu']['joint_acc']['mean'], 1)}`, "
        f"`W2` abl `= {fmt_pct(dev_w1a['distractor_delay_mid_ablation']['joint_acc']['mean'], 1)}`, "
        f"`W3 T4 80-tu` `M5/M6 = {dev_m5['t4_80tu_last_lit_tu']['mean']:.1f} / {dev_m6['t4_80tu_last_lit_tu']['mean']:.1f} tu` (`{dev_m5['t4_80tu_coherent_reg_hops']['mean']:.1f} / {dev_m6['t4_80tu_coherent_reg_hops']['mean']:.1f}` hops), "
        f"`W3 T2 D→A` `C3b/M5/M6 = {dev_c3['t2_cross_ep_D_to_A_norm']['mean']:.3f} / {dev_m5['t2_cross_ep_D_to_A_norm']['mean']:.3f} / {dev_m6['t2_cross_ep_D_to_A_norm']['mean']:.3f}`, "
        f"`W4 all_invariants_pass = {dev['results']['w4_invariants']['all_invariants_pass']}`."
    )
    lines.append("")
    lines.append("| Loaded Module (`P2`) | Resolved Path | SHA-256 Digest |")
    lines.append("|---|---|---|")
    for mod_name, info in sorted(p2_info["loaded_modules"].items()):
        lines.append(f"| `{mod_name}` | `{info['path']}` | `{info['sha256']}` |")
    lines.append("")

    artifact_files = [
        "seq_organism_v2_4.py",
        "run_v2_4.py",
        "generate_report.py",
        "PREREG_LOCK.json",
        "dev_proto_w1234.py",
        "dev_diag_w12.py",
        "results_dev.json",
        "results_fresh.json",
        "determinism_s341_py.json",
        "determinism_s341_pyO.json",
    ]
    artifact_hashes = {}
    lines.append("| Workspace Artifact | SHA-256 Digest |")
    lines.append("|---|---|")
    for fn in artifact_files:
        p = OUT_DIR / fn
        _require(p.exists(), f"Missing workspace artifact {fn}")
        h = sha256_file(p)
        artifact_hashes[fn] = h
        lines.append(f"| [`{fn}`](file://{p}) | `{h}` |")

    md_text = "\n".join(lines) + "\n"
    lint_errs = lint_markdown_tables(md_text)
    _require(len(lint_errs) == 0, f"Markdown table lint errors: {lint_errs}")

    report_path = OUT_DIR / "REPORT.md"
    report_path.write_text(md_text)
    artifact_hashes["REPORT.md"] = sha256_file(report_path)

    manifest = {
        "study_id": "d410_working_context_freeroll",
        "version": "wave6_track6b_wseq_v2_4",
        "generator_optimize_flag": int(sys.flags.optimize),
        "zero_bare_asserts": assert_check,
        "prereg_lock_sha256": lock_sha,
        "p1_seed_freshness": p1_info,
        "p2_import_verification": {
            "n_verified_modules": p2_info["n_verified_modules"],
            "lock_vs_run_vs_live_equal": p2_info["lock_vs_run_vs_live_equal"],
            "all_lm_core_from_frontier": p2_info["all_lm_core_from_frontier"],
            "frontier_head": p2_info["frontier_head"],
            "git_status_v1_organism_core": p2_info["git_status_v1_organism_core"],
        },
        "p3_timestamp_monotonicity": {
            "locked_at_utc": lock["locked_at_utc"],
            "fresh_started_at_utc": fresh["started_at_utc"],
            "fresh_finished_at_utc": fresh["finished_at_utc"],
            "strictly_ordered": True,
            "dev_code_matches_frozen_lock": True,
        },
        "p4_deterministic_reexecution": {
            "seed_341_py_optimize0_match": True,
            "seed_341_pyO_optimize1_match": True,
        },
        "s1_statistics_verification": {
            "n_tests_verified_dp_and_bruteforce_2m": len(indep_tests),
            "n_tie_free_scipy_wilcoxon_verified": n_scipy_wilc_checked,
            "n_scipy_binomtest_verified": len(indep_tests),
            "markdown_table_lint_errors": len(lint_errs),
        },
        "w4_invariants_verified": w4_check,
        "artifact_sha256": artifact_hashes,
    }
    (OUT_DIR / "AUDIT_MANIFEST.json").write_text(json.dumps(manifest, indent=2) + "\n")

    crosscheck = {
        "study_id": "d410_working_context_freeroll",
        "prereg_lock_sha256": lock_sha,
        "markdown_table_lint_errors": len(lint_errs),
        "independent_paired_tests": indep_tests,
        "independent_holm_families": indep_holm_fams,
        "w4_invariants_verified": w4_check,
        "edge_cases": {
            "non_distinct_w1_seeds": non_distinct_w1_seeds,
            "m6_t4_quench_seeds": m6_t4_quench_seeds,
            "m6_minus_m5_t2_j12": m6_vs_m5_t2_j12,
            "w2_abl_min_max_exits": [w2_abl_min_exits, w2_abl_max_exits],
        },
    }
    (OUT_DIR / "audit_crosscheck_extract.json").write_text(json.dumps(crosscheck, indent=2) + "\n")
    print(
        f"REPORT GENERATED & VERIFIED (optimize={sys.flags.optimize}): "
        f"{len(indep_tests)} tests (DP + 2^m + binomtest), {n_scipy_wilc_checked} tie-free scipy.wilcoxon, "
        f"W4 PASS 20/20, seed-341 py/pyO MATCH=YES, lint_errors=0 -> {report_path}",
        flush=True,
    )


if __name__ == "__main__":
    main()
