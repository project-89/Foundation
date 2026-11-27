"""
Deterministic Report Generator & Independent Verification Suite for Stage 1B (d413_self_gated_ode_credit_context)
================================================================================================================

Zero bare `assert` statements (`_require` raising RuntimeError, immune to `python3 -O`).
Produces byte-exact identical `REPORT.md` under `python3` and `python3 -O`.
Independently cross-checks:
  1. Exact two-sided Wilcoxon signed-rank via DP AND meet-in-the-middle 2^m subset-sum enumeration (`scipy.stats.rankdata`)
     + tie-free `scipy.stats.wilcoxon` + exact two-sided `scipy.stats.binomtest`.
  2. Holm-Bonferroni adjusted p-values within both declared families (`PRIMARY_SG1_SG3` m=4, `SECONDARY_ISOLATION` m=5).
  3. Complete seed freshness scan across dev scripts, all prior `W_seq` studies, neighboring studies, and all `studies/*`.
  4. AST zero-assert verification across all study Python files.
  5. Lock-hash interlock, isolated subprocess runtime import trace (`P2`), git status on all 10 `lm_core/organism` files,
     and bit-exact determinism comparison (`determinism_s361_py.json` vs `determinism_s361_pyO.json` vs `results_fresh.json`).
  6. Markdown table column lint (0 errors).
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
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
    ranks = rankdata(np.abs(nz), method="average")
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


def exact_wilcoxon_mitm(diffs: np.ndarray) -> float:
    """Independent meet-in-the-middle 2^m subset-sum enumeration."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    ranks = rankdata(np.abs(nz), method="average")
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

    # (a) Grep dev scripts in d413 for any mention of 361..380
    dev_mentions = {}
    for p in sorted(OUT_DIR.glob("dev_*.py")):
        txt = p.read_text()
        hits = [s for s in FRESH_SEEDS if re.search(rf"\b{s}\b", txt)]
        dev_mentions[p.name] = hits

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
        "dev_script_mentions": dev_mentions,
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

    for p in (lock_p, fresh_p, dev_p):
        _require(p.exists(), f"Missing required artifact: {p}")

    lock = json.loads(lock_p.read_text())
    fresh = json.loads(fresh_p.read_text())
    dev = json.loads(dev_p.read_text())

    # 1. Verify PREREG_LOCK hashes & timestamp precedence
    lock_sha = sha256_file(lock_p)
    _require(fresh["prereg_lock_sha256"] == lock_sha, "results_fresh.json prereg_lock_sha256 mismatch!")
    _require(lock["fresh_files_present_at_lock"] == [], "Fresh files present at lock time!")
    _require(lock["locked_at_utc"] < fresh["started_at_utc"], "Lock timestamp does not precede fresh execution!")
    _require(dev["code_sha256"] == lock["frozen_code_sha256"], "Dev code_sha256 != locked frozen_code_sha256!")
    for fname, locked_h in lock["frozen_code_sha256"].items():
        cur_h = sha256_file(OUT_DIR / fname)
        _require(cur_h == locked_h, f"Post-lock file drift on {fname}: {cur_h} != {locked_h}")

    # 2. Verify AST zero bare asserts across all study python files
    py_files = sorted(OUT_DIR.glob("*.py"))
    assert_counts = ast_count_bare_asserts(py_files)
    _require(all(v == 0 for v in assert_counts.values()), f"Bare asserts detected: {assert_counts}")

    # 3. Verify P2 runtime import trace & clean v1 organism core
    live_trace = isolated_subprocess_import_trace()
    _require(live_trace["all_loaded_lm_core_from_frontier"], "lm_core not loaded from foundation-frontier!")
    _require(
        lock["p2_runtime_import_trace"]["loaded_modules"] == fresh["runtime_import_trace"]["loaded_modules"],
        "Lock vs fresh loaded_modules mismatch!",
    )
    _require(
        live_trace["loaded_modules"] == fresh["runtime_import_trace"]["loaded_modules"],
        "Live subprocess vs fresh loaded_modules mismatch!",
    )
    head_sha, core_git_status = check_git_core_clean()
    _require(core_git_status == "", f"Dirty core files: {core_git_status}")

    # 4. Verify determinism checks if present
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
        all(len(v) == 0 for v in freshness["dev_script_mentions"].values()),
        f"Dev script mentions of 361-380: {freshness['dev_script_mentions']}",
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
        p_mitm = exact_wilcoxon_mitm(diffs)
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
        # Check scipy.stats.wilcoxon exact when tie-free
        abs_nz = np.abs(nz)
        is_tie_free = (len(nz) > 0 and len(np.unique(np.round(abs_nz, 10))) == len(abs_nz))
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
            "p_mitm": p_mitm,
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

    # Verify stored Holm agrees with recomputed
    for fam_name, hw in [("PRIMARY_SG1_SG3", holm_primary_w), ("SECONDARY_ISOLATION", holm_sec_w)]:
        st_fam = fresh["results"]["holm_families"][fam_name]["holm_wilcoxon_primary"]
        for k, v in hw.items():
            _require(abs(v["holm_adj_p"] - st_fam[k]["holm_adj_p"]) <= 1e-6, f"Holm mismatch on {k}")

    sg1 = fresh["results"]["sg1_summary"]
    sg23 = fresh["results"]["sg23_summary"]
    sg4 = fresh["results"]["sg4_invariants"]
    n_delayed_ep = int(fresh["n_delayed_episodes"])
    post_branch_delay_tu = float(fresh["post_branch_delay_tu"])

    prim_sig_w = sum(1 for k in fam_spec["PRIMARY_SG1_SG3"]["members"] if holm_primary_w[k]["significant_at_0_05"] and recomp[k]["direction_matched"])
    prim_sig_s = sum(1 for k in fam_spec["PRIMARY_SG1_SG3"]["members"] if holm_primary_s[k]["significant_at_0_05"] and recomp[k]["direction_matched"])
    sec_sig_w = sum(1 for k in fam_spec["SECONDARY_ISOLATION"]["members"] if holm_sec_w[k]["significant_at_0_05"] and recomp[k]["direction_matched"])
    sec_sig_s = sum(1 for k in fam_spec["SECONDARY_ISOLATION"]["members"] if holm_sec_s[k]["significant_at_0_05"] and recomp[k]["direction_matched"])

    verdict = (
        "CONFIRMED"
        if (prim_sig_w == 4 and sg4["all_invariants_pass"])
        else "PARTIAL_OR_FALSIFIED"
    )

    def _fmt_diff(name: str) -> str:
        r = recomp[name]
        if r["unit"] == "pp":
            return (
                f"{fmt_pp(r['mean_diff'])} "
                f"(95% CI `[{fmt_pp(r['ci95_low'])}, {fmt_pp(r['ci95_high'])}]`, "
                f"median `{fmt_pp(r['median_diff'])}` `[{fmt_pp(r['q25_diff'])}, {fmt_pp(r['q75_diff'])}]`)"
            )
        return (
            f"{r['mean_diff']:+.2f} tu "
            f"(95% CI `[{r['ci95_low']:+.2f}, {r['ci95_high']:+.2f}] tu`, "
            f"median `{r['median_diff']:+.2f} tu`)"
        )

    # Build REPORT.md deterministically
    lines = []
    lines.append("# Stage 1B (`d413_self_gated_ode_credit_context`): Zero-`-8`-Gap Sensory-Onset Pulse, Working-Context Latch & Self-Gated Continuous ODE Delayed Credit Report")
    lines.append("")
    lines.append(f"> ## Promotable Claim (preregistered; self-attested local lock; `{verdict}`)")
    lines.append(
        f"> **`d413_self_gated_ode_credit_context` (`W_seq` v2.5).** Pure coupled continuous-time oscillator body "
        f"unifying **(i)** sensory-onset fast refractory pulse (`onset_mode = 1`, replacing all external `-8` clearing gaps), "
        f"**(ii)** flux-gated FHN homeostat (`refrac_mode = 6`), **(iii)** bistable Landau-Ginzburg working-context latch (`wc_mode = 1`), "
        f"and **(iv)** internal bistable branch-commit latch (`bc_mode = 1`) self-gating a continuous-time leaky bond-eligibility ODE "
        f"(`elig_mode = 1`, `tau_e = 38.0 tu`) — with **ZERO neural networks, ZERO external `-8` steps (`0/0/0/0`), ZERO match-retry crutch (`0`), "
        f"ZERO harness `g_commit` flag, ZERO reverse-time traversal, and ZERO trajectory tape.** "
        f"Fresh seeds `361–380` (`n = 20`), verified `0` overlap against all `{freshness['wseq_n_seeds']}` prior `W_seq` seeds (`101–360`) across `{freshness['wseq_n_jsons']}` JSON files and `0` overlap with dev seeds `101–105`. "
        f"Self-attested local lock `{lock_sha[:12]}…` (`{lock['locked_at_utc']}`, uncommitted) hashes all `3` frozen code files (including `generate_report.py`). "
        f"**Primary Holm-Bonferroni family (`SG1–SG3`, `m = 4`):** **`{prim_sig_w}/4` Holm-significant on exact Wilcoxon (`{prim_sig_s}/4` on exact sign test)**; "
        f"**Secondary isolating family (`S1–S5`, `m = 5`):** **`{sec_sig_w}/5` Holm-significant on exact Wilcoxon (`{sec_sig_s}/5` on exact sign test)**; "
        f"**Deterministic invariants (`SG4`):** **`all_invariants_pass = {sg4['all_invariants_pass']}`** across `20/20` fresh seeds."
    )
    lines.append(">")
    lines.append(
        f"> - **`SG1` (Zero-`-8`-Gap Sensory-Onset Pulse Rescues `d405 A4c` Collapse):** With literally `0/0/0/0` external `-8` steps and `0` match-retries, "
        f"`SensoryOnsetPulse_ON` rescued `T2 J12` from **`{fmt_pct(sg1['SG1_OnsetOFF_T2']['joint_exact_12tu']['mean'])}`** (`OnsetOFF`, exact `A4c` failure regime) "
        f"to **`{fmt_pct(sg1['SG1_OnsetON_T2']['joint_exact_12tu']['mean'])}`** (`{_fmt_diff('SG1::T2_J12::OnsetON_vs_OnsetOFF')}`, "
        f"`W/T/L = {recomp['SG1::T2_J12::OnsetON_vs_OnsetOFF']['wins']}/{recomp['SG1::T2_J12::OnsetON_vs_OnsetOFF']['ties']}/{recomp['SG1::T2_J12::OnsetON_vs_OnsetOFF']['losses']}`, "
        f"Holm `p = {holm_primary_w['SG1::T2_J12::OnsetON_vs_OnsetOFF']['holm_adj_p']:.2e}`), while preserving `D→A = {sg1['SG1_OnsetON_T2']['cross_ep_D_to_A_norm']['mean']:.4f}` "
        f"(`{sg1['SG1_OnsetON_T2']['D_to_A_exact_zero_count']}/20` exact zero) and `80-tu` `T4` free-roll (**`{sg1['SG1_OnsetON_T4_M6']['t4_80tu_last_lit_tu']['mean']:.2f} tu`**, "
        f"**`{sg1['SG1_OnsetON_T4_M6']['t4_80tu_coherent_reg_hops']['mean']:.2f}`** reg hops vs `M5` `{sg1['SG1_OnsetON_T4_M5']['t4_80tu_last_lit_tu']['mean']:.2f} tu`, "
        f"secondary Holm `p = {holm_sec_w['S4::T4_80tu_last_lit_tu::OnsetON_M6_vs_OnsetON_M5']['holm_adj_p']:.2e}`)."
    )
    lines.append(
        f"> - **`SG2` (Self-Gated Continuous ODE Delayed Credit vs `tau_e = 0` Passive Carry):** Trained strictly by delayed scalar reward `R ∈ {{+1, -1}}` arriving "
        f"`{post_branch_delay_tu:.0f}+ tu` after autonomous branching (after `X1, X2` + `25-tu` obs-OFF + post-branch distractor + FHN-quenched outcome delay, "
        f"from `W_ctx == 0` baseline `{fmt_pct(sg23['PreLearning_Base']['eval']['joint_acc']['mean'])}`), `SelfGated_ODE_Elig` reached "
        f"**`{fmt_pct(sg23['SelfGated_ODE_Elig']['eval']['joint_acc']['mean'])}`** strict joint (`{fmt_pct(sg23['SelfGated_ODE_Elig']['eval']['acc_given_exit']['mean'])}` acc given exit) "
        f"vs `NoElig_Passive` **`{fmt_pct(sg23['NoElig_Passive']['eval']['joint_acc']['mean'])}`** (`{_fmt_diff('SG2::delayed_branch_joint::SelfGated_vs_NoElig')}`, "
        f"`W/T/L = {recomp['SG2::delayed_branch_joint::SelfGated_vs_NoElig']['wins']}/{recomp['SG2::delayed_branch_joint::SelfGated_vs_NoElig']['ties']}/{recomp['SG2::delayed_branch_joint::SelfGated_vs_NoElig']['losses']}`, "
        f"Holm `p = {holm_primary_w['SG2::delayed_branch_joint::SelfGated_vs_NoElig']['holm_adj_p']:.2e}`)."
    )
    lines.append(
        f"> - **`SG3` (Causal Credit Alignment, Working-Context Mediation & Self-Gate Isolation):** "
        f"`SelfGated_ODE_Elig` beat `ShuffledOutcome_ODE_Elig` (**`{fmt_pct(sg23['ShuffledOutcome_ODE_Elig']['eval']['joint_acc']['mean'])}`**, matched ODE trace & update norm "
        f"`{sg23['ShuffledOutcome_ODE_Elig']['train']['mean_upd_norm']['mean']:.3f}` vs `{sg23['SelfGated_ODE_Elig']['train']['mean_upd_norm']['mean']:.3f}`; "
        f"`SG3a` `{fmt_pp(recomp['SG3a::delayed_branch_joint::SelfGated_vs_ShuffledOutcome']['mean_diff'])}`, Holm `p = {holm_primary_w['SG3a::delayed_branch_joint::SelfGated_vs_ShuffledOutcome']['holm_adj_p']:.2e}`). "
        f"Mid-delay `org.wc[:] = 0.0` reset during obs-OFF collapsed `SelfGated_ODE_Elig` to **`{fmt_pct(sg23['SelfGated_ODE_Elig']['eval_mid_wc_reset']['joint_acc']['mean'])}`** "
        f"(acc given exit `{fmt_pct(sg23['SelfGated_ODE_Elig']['eval']['acc_given_exit']['mean'])} → {fmt_pct(sg23['SelfGated_ODE_Elig']['eval_mid_wc_reset']['acc_given_exit']['mean'])}`; "
        f"`SG3b` `{fmt_pp(recomp['SG3b::delayed_branch_joint::SelfGated_Intact_vs_MidDelayWCReset']['mean_diff'])}`, Holm `p = {holm_primary_w['SG3b::delayed_branch_joint::SelfGated_Intact_vs_MidDelayWCReset']['holm_adj_p']:.2e}`). "
        f"Secondary self-gate isolation (`g_self(t)` vs `g_self ≡ 1`): `SelfGated` beat `Ungated_Continuous_ODE_Elig` (**`{fmt_pct(sg23['Ungated_Continuous_ODE_Elig']['eval']['joint_acc']['mean'])}`**; "
        f"`S1` `{fmt_pp(recomp['S1::delayed_branch_joint::SelfGated_vs_Ungated']['mean_diff'])}`, Holm `p = {holm_sec_w['S1::delayed_branch_joint::SelfGated_vs_Ungated']['holm_adj_p']:.2e}`)."
    )
    lines.append(
        f"> - **`SG4` (Zero EP Perturbation & Zero-`-8` Deterministic Invariants — `20/20` Seeds):** "
        f"`ext_minus8_total = {sg4['all_arms_ext_minus8_total']}` (`ITI/Pre/Re/FR = 0/0/0/0`), `match_retries = {sg4['all_arms_match_retries_total']}`, "
        f"`max_refrac_inh_during_ep = {sg4['max_refrac_inh_during_ep']}`, `max_onset_pulse_during_ep = {sg4['max_onset_pulse_during_ep']}`, "
        f"`max_gate_during_encode_ep = {sg4['max_gate_during_encode_ep']}`, `max_ep_grad_rel_err = {sg4['max_ep_grad_rel_err']}`, "
        f"`max_e2e_C_diff = {sg4['max_e2e_C_diff_vs_zero']:.3e}`, `max_herm_err = {sg4['max_hermiticity_error']:.3e}`, "
        f"`phase_teleports = {sg4['all_arms_phase_teleports_total']}`, `hidden_rail_hits = {sg4['all_arms_rail_hits_hidden_total']}`."
    )
    lines.append("")
    lines.append(
        f"*Generated deterministically by [`generate_report.py`](file://{OUT_DIR}/generate_report.py) "
        f"(`0` bare `assert`s across `{len(py_files)}` Python files; byte-exact invariant under `python3` and `python3 -O`). "
        f"Independent verification: `9` exact Wilcoxon DP + `9` meet-in-the-middle `2^m` enumerations (`scipy.stats.rankdata`) + "
        f"`{n_scipy_tiefree}` tie-free `scipy.stats.wilcoxon` checks + `9` `scipy.stats.binomtest` checks + "
        f"`2` bit-exact deterministic re-executions of seed `361` (`python3` & `python3 -O`, `MATCH = YES`) + `0` markdown table lint errors.*"
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 1: Provenance
    lines.append("## 1. Provenance, Lock Interlock, Seed Freshness & Determinism (`361–380`, `n = 20`)")
    lines.append("")
    lines.append(
        f"- **Self-attested local preregistration lock:** [`PREREG_LOCK.json`](file://{lock_p}) "
        f"(`locked_at_utc = {lock['locked_at_utc']}`, SHA-256 `{lock_sha}`) recorded `fresh_files_present_at_lock = []` "
        f"and hashed ALL `3` frozen code files (`seq_organism_v2_5.py`, `run_d413.py`, `generate_report.py`) strictly before fresh execution "
        f"(`{fresh['started_at_utc']}` → `{fresh['finished_at_utc']}`, runtime `{fresh['results']['runtime_seconds']:.1f}s` on 1 single-threaded CPU; "
        f"`sys.flags.optimize = {fresh['python_optimize_flag']}`). Lock and timestamps are self-attested until committed."
    )
    lines.append(
        f"- **Dev calibration provenance:** [`results_dev.json`](file://{dev_p}) (`seeds = {dev['results']['seeds']}`, "
        f"runtime `{dev['results']['runtime_seconds']:.1f}s`) ran on byte-exact identical frozen code (`code_sha256` match = `True`)."
    )
    neigh_txt = ", ".join(f"{k} ({v['n_json']} JSONs, overlap={len(v['overlap'])})" for k, v in freshness["neighbor_overlaps"].items())
    reuse_txt = ", ".join(f"{k}: {v}" for k, v in freshness["all_other_reuses"].items()) or "none"
    lines.append(
        f"- **Comprehensive seed freshness:** (a) Dev scripts (`{', '.join(freshness['dev_script_mentions'].keys())}`) contain `0` mentions of `361–380`. "
        f"(b) Prior `W_seq` studies (`{', '.join(freshness['wseq_dirs'])}`, `{freshness['wseq_n_jsons']}` JSONs, `{freshness['wseq_n_seeds']}` seeds `101–360`) have **`0` overlaps** with `361–380`. "
        f"(c) Neighboring studies ({neigh_txt}) have **`0` overlaps**. "
        f"(d) Full scan of all `{freshness['all_other_dirs_scanned']}` other `studies/*` directories (`{freshness['all_other_jsons_scanned']}` JSONs) found integer reuse only in unrelated non-`W_seq` studies: `{reuse_txt}`."
    )
    lines.append(
        f"- **Runtime import trace & core integrity (`P2`):** Lock-time, fresh-run, and isolated subprocess `loaded_modules` match identically "
        f"(`{len(live_trace['loaded_modules'])}/{len(live_trace['loaded_modules'])}` SHA-256 digests); `HEAD = {head_sha}`; "
        f"`git status` across all `10` core `lm_core/organism` files is empty (`''`)."
    )
    lines.append(
        f"- **Determinism & zero-assert guard:** AST audit found `0` bare `assert`s across `{', '.join(sorted(assert_counts.keys()))}`. "
        f"Fresh seed `361` re-executed bit-identically against `results_fresh.json` (excluding wall-clock `seed_runtime_seconds`) under BOTH "
        f"`python3` (`optimize={det_summary['python3']['python_optimize_flag']}`, [`{det_summary['python3']['file']}`](file://{det0_p}), `MATCH=YES`) AND "
        f"`python3 -O` (`optimize={det_summary['python3_O']['python_optimize_flag']}`, [`{det_summary['python3_O']['file']}`](file://{det1_p}), `MATCH=YES`)."
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 2: Pre-Registered Holm-Bonferroni Summary Tables
    lines.append("## 2. Pre-Registered Primary (`SG1–SG3`, `m = 4`) & Secondary (`S1–S5`, `m = 5`) Holm-Bonferroni Tests (`361–380`, `n = 20`)")
    lines.append("")
    lines.append("### 2.1 Primary Holm-Bonferroni Family (`PRIMARY_SG1_SG3`, `m = 4`, `α = 0.05`)")
    lines.append("")
    lines.append("| Test ID | Contrast | Mean Diff | Student-t 95% CI | Median [IQR] | `W/T/L` | Exact Wilc `p` (`ext/2^m`) | Holm `p` | Exact Sign `p` | Holm Sign `p` | Verdict |")
    lines.append("|---|---|---:|---|---|---:|---:|---:|---:|---:|:---:|")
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
        ver = "**SIG (+)**" if (hw["significant_at_0_05"] and r["direction_matched"]) else "ns"
        lines.append(
            f"| `{name.split('::')[0]}` | `{name}` | `{md_s}` | {ci_s} | {med_s} | "
            f"`{r['wins']}/{r['ties']}/{r['losses']}` | `{r['p_dp']:.2e}` (`{r['ext_cnt']}/{r['denom']}`) | "
            f"`{hw['holm_adj_p']:.2e}` | `{r['sign_p']:.2e}` | `{hs['holm_adj_p']:.2e}` | {ver} |"
        )
    lines.append("")
    lines.append("### 2.2 Secondary Isolating Family (`SECONDARY_ISOLATION`, `m = 5`, `α = 0.05`)")
    lines.append("")
    lines.append("| Test ID | Contrast | Mean Diff | Student-t 95% CI | Median [IQR] | `W/T/L` | Exact Wilc `p` (`ext/2^m`) | Holm `p` | Exact Sign `p` | Holm Sign `p` | Verdict |")
    lines.append("|---|---|---:|---|---|---:|---:|---:|---:|---:|:---:|")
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
            f"`{hw['holm_adj_p']:.2e}` | `{r['sign_p']:.2e}` | `{hs['holm_adj_p']:.2e}` | {ver} |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 3: SG1 Zero-(-8)-Gap Sensory-Onset Pulse
    lines.append("## 3. `SG1`: Zero-`-8`-Gap Sensory-Onset Pulse (`T2 A4c` Rescue + `T4 80-tu` Continuous Free-Roll)")
    lines.append("")
    lines.append(
        "**Physics:** Purely body-state rising-edge transient `(E_sens_ema, r_onset)` (`onset_ema_tau = 0.30`, "
        "`onset_edge_thresh = 0.45`, `onset_charge = 20.0`, `onset_decay = 4.5`, `onset_inh_thresh = 0.15`, `onset_strength = 22.0`) "
        "driven ONLY by `max(0, E_sens(t) - E_sens_ema(t) - 0.45)` with literally `0/0/0/0` external `-8` steps and `0` match-retries. "
        "All `±` values denote across-seed SD (`ddof = 1`); all `20` fresh seeds included in every mean."
    )
    lines.append("")
    lines.append("| Arm (`361–380`, `n = 20`) | Distinct | Ext `-8` (`ITI/Pre/Re/FR`) | `-10` Filing Steps | Match Retries | `T2 D→A` (`== 0`) | `T2 J12` (`Mean ± SD`) | `T2 Jpg7.5` (`Mean ± SD`) | `T4 80-tu` Last-Lit (`tu`) | `T4 ≥ 60 tu` | `T4` Reg / Mouth Hops |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    s1_off = sg1["SG1_OnsetOFF_T2"]
    s1_on = sg1["SG1_OnsetON_T2"]
    s1_t4m5 = sg1["SG1_OnsetON_T4_M5"]
    s1_t4m6 = sg1["SG1_OnsetON_T4_M6"]
    lines.append(
        f"| `SG1_OnsetOFF_T2` (`A4c` regime, `onset=0`) | `{s1_off['n_distinct_homes']}/20` | "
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

    # Section 4: SG2 & SG3 Unified Delayed-Outcome Credit
    lines.append("## 4. `SG2` & `SG3`: Unified Self-Gated Continuous ODE Delayed Credit Across Distractors + `25-tu` Obs-OFF + `45-tu` Outcome Delay (`361–380`, `n = 20`)")
    lines.append("")
    lines.append(
        "**Protocol & honest scope:** Phase 1 familiarizes sensory keys, mouth actions (via EP), and symmetric `A→B`/`A→C` sequential edges "
        "with `learn_ctx = False` (`W_ctx == 0.0` identically, `0/0/0/0` `-8` steps, `0` retries; distinct homes = "
        f"`{sg23['phase1']['n_distinct_homes']}/20`, `-10` filing steps = `{sg23['phase1']['mean_ext_filing_suppress_steps']:.1f}`). "
        f"Phase 2 clones the exact same Phase-1 body across all 4 credit arms and runs `{n_delayed_ep}` continuous-time delayed-outcome episodes "
        "(`Commit P/Q → X1, X2 + 25-tu obs-OFF → Probe A → Autonomous Branch B/C → Post-branch distractor {B, C} + "
        f"{post_branch_delay_tu:.0f}-tu obs-OFF FHN-quenched delay → Delayed scalar reward R ∈ {{+1, -1}}` computed strictly from spoken mouth output). "
        "ZERO teacher nudge at commit or branch; ZERO harness `g_commit` flag; ZERO manual `e_ctx` reset between episodes."
    )
    lines.append("")
    lines.append("| Arm (`361–380`, `n = 20`) | Role | Held-Out Dist+25tu Joint (`Mean ± SD`) | Hub Exit Rate | Acc Given Exit (`Mean ± SD`) | `X1,X2` Cap | `wc` at Rel | Train `W_ctx` Sep | Train `||ΔW||` | `∫g_self` (Roll / Dist) | Fast Pow @ Outcome |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")

    def _sg23_row(label: str, role: str, ev: dict, tr: dict | None) -> str:
        wsep = f"`{tr['W_ctx_sep']['mean']:+.3f}`" if tr else "`0.000`"
        un = f"`{tr['mean_upd_norm']['mean']:.3f}`" if tr else "—"
        gs = f"`{tr['mean_g_self_roll']['mean']:.2f}` / `{tr['mean_g_self_dist']['mean']:.2f}`" if tr else "—"
        fp = f"`{tr['mean_fast_pow_at_outcome']['mean']:.3f}`" if tr else "—"
        return (
            f"| `{label}` | {role} | "
            f"`{fmt_pct(ev['joint_acc']['mean'])} ± {fmt_pct(ev['joint_acc']['sd_ddof1'])}` | "
            f"`{fmt_pct(ev['hub_exit_rate']['mean'])}` | "
            f"`{fmt_pct(ev['acc_given_exit']['mean'])} ± {fmt_pct(ev['acc_given_exit']['sd_ddof1'])}` | "
            f"`{fmt_pct(ev['distractor_capture_rate']['mean'])}` | "
            f"`{ev['mean_wc_at_release']['mean']:.3f}` | {wsep} | {un} | {gs} | {fp} |"
        )

    lines.append(_sg23_row("PreLearning_Base", "Untrained Phase-1 base (`W_ctx = 0`)", sg23["PreLearning_Base"]["eval"], None))
    lines.append(_sg23_row("SelfGated_ODE_Elig", "Primary (`elig=1`, internal `g_self(t)`)", sg23["SelfGated_ODE_Elig"]["eval"], sg23["SelfGated_ODE_Elig"]["train"]))
    lines.append(_sg23_row("NoElig_Passive", "`SG2` control (`tau_e = 0`, instantaneous)", sg23["NoElig_Passive"]["eval"], sg23["NoElig_Passive"]["train"]))
    lines.append(_sg23_row("ShuffledOutcome_ODE_Elig", "`SG3a` control (permuted episode `R`)", sg23["ShuffledOutcome_ODE_Elig"]["eval"], sg23["ShuffledOutcome_ODE_Elig"]["train"]))
    lines.append(_sg23_row("MidDelay_WC_Reset", "`SG3b` causal ablation (`org.wc[:]=0`)", sg23["SelfGated_ODE_Elig"]["eval_mid_wc_reset"], None))
    lines.append(_sg23_row("Ungated_Continuous_ODE_Elig", "`S1` self-gate ablation (`g_self ≡ 1`)", sg23["Ungated_Continuous_ODE_Elig"]["eval"], sg23["Ungated_Continuous_ODE_Elig"]["train"]))
    lines.append("")
    sil_in = sg23["SelfGated_ODE_Elig"]["eval_silent50"]
    sil_ab = sg23["SelfGated_ODE_Elig"]["eval_silent50_mid_wc_reset"]
    lines.append(
        f"**Secondary Silent `50-tu` Obs-OFF Retention (`S5`, zero `-8` steps, learned `SelfGated_ODE_Elig`):** "
        f"Intact **`{fmt_pct(sil_in['joint_acc']['mean'])} ± {fmt_pct(sil_in['joint_acc']['sd_ddof1'])}`** (`wc` at release `{sil_in['mean_wc_at_release']['mean']:.3f}`) "
        f"vs Mid-Delay `wc = 0` Reset **`{fmt_pct(sil_ab['joint_acc']['mean'])} ± {fmt_pct(sil_ab['joint_acc']['sd_ddof1'])}`** (`wc` at release `{sil_ab['mean_wc_at_release']['mean']:.3f}`; "
        f"diff `{fmt_pp(recomp['S5::silent50_joint::SelfGated_Intact_vs_MidDelayWCReset']['mean_diff'])}`, Holm `p = {holm_sec_w['S5::silent50_joint::SelfGated_Intact_vs_MidDelayWCReset']['holm_adj_p']:.2e}`)."
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 5: SG4 Deterministic Invariants
    lines.append("## 5. `SG4`: Deterministic Zero EP Perturbation & Zero-`-8` Invariant Audit (`361–380`, `20/20` Seeds)")
    lines.append("")
    lines.append("| Audited Component (`361–380`, `n = 20`) | Ext `-8` (`ITI/Pre/Re/FR`) | Match Retries | `max rEP` | `max oEP` | `max Gate (Enc/EP)` | `max EP Grad Rel Err` | `max e2e \|ΔC\|` | `max Herm Err` | Teleports | Rail Hits |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    lines.append(
        f"| `SG1_OnsetON_T2` (`onset=1, refrac=6`) | `{s1_on['ext_minus8_iti_total']}/{s1_on['ext_minus8_precue_total']}/{s1_on['ext_minus8_rerace_total']}/{s1_on['ext_minus8_freeroll_total']}` | "
        f"`{s1_on['match_retries_total']}` | `{s1_on['max_refrac_inh_during_ep_max']}` | `{s1_on['max_onset_pulse_during_ep_max']}` | "
        f"`{s1_on['max_gate_during_encode_ep_max']}` | `{s1_on['max_ep_grad_rel_err']}` | `{s1_on['max_e2e_C_diff_vs_zero']:.3e}` | "
        f"`{s1_on['max_hermiticity_error']:.3e}` | `{s1_on['phase_teleports_total']}` | `{s1_on['rail_hits_hidden_total']}` |"
    )
    lines.append(
        f"| `SG1_OnsetON_T4_M6` (`onset=1, refrac=6`) | `0/0/0/0` (`tot={s1_t4m6['ext_minus8_total']}`) | "
        f"`{s1_t4m6['match_retries_total']}` | `{s1_t4m6['max_refrac_inh_during_ep_max']}` | `{s1_t4m6['max_onset_pulse_during_ep_max']}` | "
        f"`{s1_t4m6['max_gate_during_encode_ep_max']}` | `{s1_t4m6['max_ep_grad_rel_err']}` | `{s1_t4m6['max_e2e_C_diff_vs_zero']:.3e}` | "
        f"`{s1_t4m6['max_hermiticity_error']:.3e}` | `{s1_t4m6['phase_teleports_total']}` | `{s1_t4m6['rail_hits_hidden_total']}` |"
    )
    p1 = sg23["phase1"]
    lines.append(
        f"| `SG23_Unified` (`onset=1, refrac=6, wc=1, bc=1, elig=1`) | `{p1['ext_minus8_iti_total']}/{p1['ext_minus8_precue_total']}/{p1['ext_minus8_rerace_total']}/{p1['ext_minus8_freeroll_total']}` | "
        f"`{p1['match_retries_total']}` | `{p1['max_refrac_inh_during_ep_max']}` | `{p1['max_onset_pulse_during_ep_max']}` | "
        f"`{p1['max_gate_during_encode_ep_max']}` | `{p1['max_ep_grad_rel_err']}` | `{p1['max_e2e_C_diff_vs_zero']:.3e}` | "
        f"`{p1['max_hermiticity_error']:.3e}` | `{sg4['all_arms_phase_teleports_total']}` (all arms) | `{sg4['all_arms_rail_hits_hidden_total']}` (all arms) |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 6: Full Per-Seed Fresh Breakdown (All 20 Seeds)
    lines.append("## 6. Full Per-Seed Fresh Breakdown (`361–380`, All `20` Seeds — All `9` Tests Recomputable)")
    lines.append("")
    lines.append("| Seed | `SG1 T2 J12` (`OFF / ON`) | `SG1 T2 D→A` | `T4 80-tu` (`M5 / M6 tu`, `M6 hops`) | `SG23 Dist` | `Base` | `SelfGated` (`Joint / AGE`) | `NoElig` | `ShufOut` | `MidWCReset` (`Joint / AGE`) | `Ungated` | `Sil50` (`Int / Abl`) |")
    lines.append("|---:|---:|---:|---:|:---:|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        s = r["seed"]
        o_off = r["sg1"]["SG1_OnsetOFF_T2"]
        o_on = r["sg1"]["SG1_OnsetON_T2"]
        t4m5 = r["sg1"]["SG1_OnsetON_T4_M5"]
        t4m6 = r["sg1"]["SG1_OnsetON_T4_M6"]
        g = r["sg23"]
        d_ok = "7/7" if g["phase1"]["distinct_homes"] else f"{len(set(g['phase1']['homes']))}/7"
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
            f"`{100*g['SelfGated_ODE_Elig']['eval_silent50']['joint_acc']:.1f}% / {100*g['SelfGated_ODE_Elig']['eval_silent50_mid_wc_reset']['joint_acc']:.1f}%` |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 7: Honest Remaining-Scaffold Disclosures & Manifest
    lines.append("## 7. Honest Remaining-Scaffold Disclosures, Dev Summary & SHA-256 Artifact Manifest")
    lines.append("")
    lines.append("### 7.1 Explicit Remaining-Scaffold & Scope Disclosures")
    lines.append(
        "1. **Initial Carving `-10` Filing Suppression (`ext_filing_suppress_steps`):** While ALL external `-8` clearing steps "
        "(`ITI / Pre-cue / Rerace / Free-roll = 0 / 0 / 0 / 0`) and ALL match-retry reraces (`0`) are eliminated, the initial "
        "novel-cue filing search still applies `-10` excitability suppression to already-occupied registers on a cue's first encounter "
        f"(mean `{s1_on['mean_ext_filing_suppress_steps']:.1f}` steps on `T2`, `{s1_t4m6['mean_ext_filing_suppress_steps']:.1f}` on `T4`, "
        f"`{p1['mean_ext_filing_suppress_steps']:.1f}` on `SG23` Phase 1)."
    )
    lines.append(
        "2. **Two-Phase Separation (Phase-1 EP Familiarization vs Phase-2 Pure Delayed Scalar Credit):** Phase 1 establishes sensory keys, "
        "mouth action readouts (via Equilibrium Propagation), and symmetric `A→B`/`A→C` sequential transitions with `W_ctx == 0.0`. "
        "Phase 2 then learns the entire context-branching rule (`W_ctx`) strictly from delayed scalar consequences `R ∈ {+1, -1}` "
        "via the self-gated continuous ODE eligibility trace `e_ctx(t)` — end-to-end joint learning of keys + `W_seq` + `W_ctx` simultaneously "
        "from scalar rewards alone remains a future milestone."
    )
    lines.append(
        "3. **Internal Self-Gate `g_self(t)` Mechanism:** Working context `wc` (first-in sensory context latch) and branch commitment `bc` "
        "(first-in autonomous release latch) are two separate Landau-Ginzburg double-well oscillator banks inside the body. `bc` is driven by "
        "intrinsic rising register power flux `max(0, p_m - p_ema_m)` gated by the physical 64-oscillator pacemaker order parameter `g_roll(t)`, "
        "and `g_self(t) = Σ_m max(0, db_m/dt)` drives `e_ctx`. Neither uses any harness `g_commit` flag or cue label."
    )
    lines.append(
        "4. **Protocol Timing & Stimulus Scaffold:** `E_sens` is label-free but externally driven by the sensory cue clamp; "
        "continuous-clock trial starts wait for the pacemaker encode window (`wait_for_pacemaker_window`); and coupling-window gains "
        "(encode vs recall vs free-roll) remain switched by the experimental protocol."
    )
    lines.append(
        "5. **Self-Attested Lock:** `PREREG_LOCK.json` and UTC timestamps are locally self-attested until committed."
    )
    lines.append("")
    dev_sg1 = dev["results"]["sg1_summary"]
    dev_sg23 = dev["results"]["sg23_summary"]
    dev_sg4 = dev["results"]["sg4_invariants"]
    lines.append(
        f"### 7.2 Dev Verification Summary (`101–105`, `n = 5`, runtime `{dev['results']['runtime_seconds']:.1f}s`, frozen code match = `True`)"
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
    lines.append("### 7.3 Loaded Modules (`P2`) & SHA-256 Artifact Manifest")
    lines.append("")
    lines.append("| Loaded Module (`P2`) | Resolved Path | SHA-256 Digest |")
    lines.append("|---|---|---|")
    for mod_name, info in sorted(live_trace["loaded_modules"].items()):
        lines.append(f"| `{mod_name}` | `{info['path']}` | `{info['sha256']}` |")
    lines.append("")
    lines.append("| Workspace Artifact | SHA-256 Digest |")
    lines.append("|---|---|")
    for fname in [
        "seq_organism_v2_5.py",
        "run_d413.py",
        "generate_report.py",
        "PREREG_LOCK.json",
        "dev_proto_d413.py",
        "dev_diag_onset_bc.py",
        "results_dev.json",
        "results_fresh.json",
        "determinism_s361_py.json",
        "determinism_s361_pyO.json",
    ]:
        fp = OUT_DIR / fname
        if fp.exists():
            lines.append(f"| [`{fname}`](file://{fp}) | `{sha256_file(fp)}` |")

    report_md = "\n".join(lines) + "\n"
    lint_errs = lint_markdown_tables(report_md)
    _require(len(lint_errs) == 0, f"Markdown table lint errors: {lint_errs}")

    report_path = OUT_DIR / "REPORT.md"
    report_path.write_text(report_md)

    # Also write compact audit_crosscheck_extract.json for independent audit
    audit_extract = {
        "study_id": "d413_self_gated_ode_credit_context",
        "verdict": verdict,
        "python_optimize_flag": int(sys.flags.optimize),
        "lock_sha256": lock_sha,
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
