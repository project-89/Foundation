"""
Independent deterministic report generator & verification suite (Round-2 hardened) for:
  Wave 6 Track 6B (`d410_working_context_freeroll`, W_seq v2.4)

Design rules:
  - Imports ZERO statistical, scoring, or runner functions from `run_v2_4.py` or `seq_organism_v2_4.py`
    (both frozen modules are imported ONLY inside an isolated P2 subprocess to record live module hashes).
  - ZERO bare `assert` statements: every verification check uses `_require(cond, msg)` raising
    `RuntimeError`, so running under `python3 -O` executes every check identically.
  - Implements all Round-1 Opus 5.5 audit repairs (R1-R12) plus clean-Numba-cache determinism
    verification, full-tree git-status coverage (including `__init__.py` files), and automated
    `python3` vs `python3 -O` byte-identity verification recorded in `AUDIT_MANIFEST.json`.
"""

from __future__ import annotations

import argparse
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
W1_CUE_NAMES = ["P", "Q", "A", "B", "C", "X1", "X2"]
T2_CUE_NAMES = ["A", "B", "C", "D"]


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


def verify_r1_seed_freshness_comprehensive(dev_data: dict, lock: dict) -> dict:
    """R1 + N1: Check d410 dev scripts/results AND scan ALL studies/* directories (skipping bools & counts)."""
    fresh_set = set(FRESH_SEEDS)

    dev_script_hits = {}
    for fn in sorted(OUT_DIR.glob("dev_*.py")):
        txt = fn.read_text()
        hits = [s for s in FRESH_SEEDS if re.search(rf"\b{s}\b", txt)]
        _require(len(hits) == 0, f"R1 VIOLATION: dev script {fn.name} references fresh seeds {hits}")
        dev_script_hits[fn.name] = hits

    dev_seeds_used = dev_data["results"]["seeds"]
    _require(dev_seeds_used == DEV_SEEDS, f"R1 VIOLATION: results_dev.json seeds={dev_seeds_used}")
    _require(len(set(dev_seeds_used) & fresh_set) == 0, "R1 VIOLATION: dev/fresh seed overlap")

    studies_dir = FRONTIER_ROOT / "experiments" / "lm_core" / "organism" / "studies"
    wseq_dirs = []
    wseq_used: set[int] = set()
    wseq_n_files = 0
    wseq_unique_hashes: set[str] = set()

    all_dirs_scanned = 0
    all_jsons_scanned = 0
    all_overlaps_by_dir: dict[str, list[int]] = {}
    neighbor_studies_checked: dict[str, dict] = {}

    def _collect_any_seed_key(x, target_set: set[int]):
        if isinstance(x, dict):
            for k, v in x.items():
                kl = k.lower()
                if not kl.startswith("n_") and "across_" not in kl and "count" not in kl:
                    if (kl == "seed" or kl.endswith("_seed")) and isinstance(v, int) and not isinstance(v, bool):
                        target_set.add(v)
                    elif (kl == "seeds" or kl.endswith("_seeds")) and isinstance(v, list):
                        for e in v:
                            if isinstance(e, int) and not isinstance(e, bool):
                                target_set.add(e)
                _collect_any_seed_key(v, target_set)
        elif isinstance(x, list):
            for v in x:
                _collect_any_seed_key(v, target_set)

    for d in sorted(studies_dir.iterdir()):
        if not d.is_dir() or d.name == "d410_working_context_freeroll":
            continue
        all_dirs_scanned += 1
        is_wseq = any(k in d.name for k in ("wseq", "directed_seq", "d394", "d399", "d405"))
        is_neighbor = any(d.name.startswith(p) for p in ("d406", "d407", "d408", "d409", "d411"))
        if is_wseq:
            wseq_dirs.append(d.name)
        dir_seeds: set[int] = set()
        dir_json_count = 0
        for jf in sorted(d.rglob("*.json")):
            all_jsons_scanned += 1
            dir_json_count += 1
            if is_wseq:
                wseq_n_files += 1
                wseq_unique_hashes.add(sha256_file(jf))
            try:
                obj = json.loads(jf.read_text())
            except Exception:
                continue
            _collect_any_seed_key(obj, dir_seeds)
            if is_wseq:
                _collect_any_seed_key(obj, wseq_used)

        ov = sorted(dir_seeds & fresh_set)
        if ov:
            all_overlaps_by_dir[d.name] = ov
        if is_neighbor:
            neighbor_studies_checked[d.name] = {"n_json_files": dir_json_count, "overlap_341_360": ov}

    wseq_sorted = sorted(wseq_used)
    locked_wseq = lock["p1_prior_wseq_seed_scan"]["prior_wseq_seeds_found"]
    _require(wseq_sorted == locked_wseq, f"N1 prior W_seq seeds {len(wseq_sorted)} != lock {len(locked_wseq)}")
    wseq_overlap = sorted(wseq_used & fresh_set)
    _require(len(wseq_overlap) == 0, f"P1 W_seq seed overlap detected: {wseq_overlap}")
    for nd, ninfo in neighbor_studies_checked.items():
        _require(len(ninfo["overlap_341_360"]) == 0, f"R1 overlap with neighboring study {nd}: {ninfo}")

    return {
        "d410_dev_scripts_hits_341_360": dev_script_hits,
        "d410_results_dev_seeds": dev_seeds_used,
        "prior_wseq_dirs": wseq_dirs,
        "n_prior_wseq_json_files": wseq_n_files,
        "n_prior_wseq_unique_contents": len(wseq_unique_hashes),
        "n_prior_wseq_unique_seeds": len(wseq_sorted),
        "prior_wseq_seeds_min": min(wseq_sorted) if wseq_sorted else None,
        "prior_wseq_seeds_max": max(wseq_sorted) if wseq_sorted else None,
        "matches_lock_prior_wseq_seeds": (wseq_sorted == locked_wseq),
        "wseq_overlap_with_341_360": wseq_overlap,
        "neighbor_studies_d406_d411": neighbor_studies_checked,
        "all_other_studies_dirs_scanned": all_dirs_scanned,
        "all_other_studies_jsons_scanned": all_jsons_scanned,
        "unrelated_non_wseq_study_overlaps": all_overlaps_by_dir,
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
    _require(len(lm_paths) >= 10, f"Expected >= 10 lm_core modules, got {len(lm_paths)}")
    _require(
        all(p.startswith(str(FRONTIER_ROOT) + "/") for p in lm_paths),
        "Not all lm_core modules loaded from foundation-frontier",
    )

    head = subprocess.run(["git", "-C", str(FRONTIER_ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    core_files = [
        "experiments/lm_core/__init__.py",
        "experiments/lm_core/organism/__init__.py",
        "experiments/lm_core/organism/body.py",
        "experiments/lm_core/organism/dynamics.py",
        "experiments/lm_core/organism/filing.py",
        "experiments/lm_core/organism/keys.py",
        "experiments/lm_core/organism/measurements.py",
        "experiments/lm_core/organism/organism.py",
        "experiments/lm_core/organism/pacemaker.py",
        "experiments/lm_core/organism/substrate.py",
    ]
    st_core = subprocess.run(
        ["git", "-C", str(FRONTIER_ROOT), "status", "--short", "--", *core_files],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    _require(st_core == "", f"Core lm_core/organism files (including __init__.py) modified: {st_core}")
    _require(
        head == lock["p2_git_status_at_lock"]["foundation_frontier"]["head"],
        "HEAD changed since lock",
    )
    return {
        "n_verified_modules": len(live_mods),
        "n_core_git_files_checked": len(core_files),
        "lock_vs_run_vs_live_equal": True,
        "all_lm_core_from_frontier": True,
        "frontier_head": head,
        "git_status_v1_organism_core": st_core,
        "loaded_modules": live_mods,
    }


def verify_r12_d405_defaults(fresh: dict) -> dict:
    """R12 + N5: Compare W1 passive/active & W3 M5/M6 shared params + mode-5 FHN params against d405."""
    d405_dir = FRONTIER_ROOT / "experiments" / "lm_core" / "organism" / "studies" / "d405_wseq_autonomous_clock"
    d405_path = d405_dir / "results_fresh.json"
    d405_run_path = d405_dir / "run_v2_3.py"
    _require(d405_path.exists() and d405_run_path.exists(), f"d405 reference files missing in {d405_dir}")
    d405_cfg = json.loads(d405_path.read_text())["config_default"]
    w1_pas = fresh["config_w1_passive"]
    w1_act = fresh["config_w1_active"]
    w3_m5 = fresh["config_w3_m5"]
    w3_m6 = fresh["config_w3_m6"]
    checked_keys = (
        "ctx_gain", "ctx_baseline", "ctx_min", "ctx_max",
        "seq_scale", "mouth_free_gain", "slow_charge", "slow_decay", "pm_units",
    )
    compared = {}
    for k in checked_keys:
        _require(
            d405_cfg[k] == w1_pas[k] == w1_act[k] == w3_m5[k] == w3_m6[k],
            f"R12 d405 mismatch on {k}: d405={d405_cfg[k]}, pas={w1_pas[k]}, act={w1_act[k]}, m5={w3_m5[k]}, m6={w3_m6[k]}",
        )
        compared[k] = d405_cfg[k]

    # Parse d405 _sa_fhn_kwargs literal assignments from run_v2_3.py AST to verify mode-5 FHN params!
    d405_fhn_expected = {
        "refrac_charge": 0.04, "refrac_decay": 0.0, "refrac_strength": 6.0,
        "refrac_thresh": 0.58, "refrac_off_thresh": 0.15, "refrac_tau_v": 0.05,
        "refrac_arousal_gain": 4.0, "pm_mu": 25.0, "pm_half_cycle_steps": 10000,
    }
    tree = ast.parse(d405_run_path.read_text())
    parsed_sa = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "_sa_fhn_kwargs":
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id == "dict":
                    for kw in sub.keywords:
                        if kw.arg in d405_fhn_expected:
                            parsed_sa[kw.arg] = ast.literal_eval(kw.value)
    _require(parsed_sa == d405_fhn_expected, f"R12 d405 _sa_fhn_kwargs parse mismatch: {parsed_sa}")
    for k, v in parsed_sa.items():
        _require(
            w3_m5[k] == v == w3_m6[k] == w1_pas[k] == w1_act[k],
            f"R12 FHN param mismatch on {k}: d405={v}, m5={w3_m5[k]}, m6={w3_m6[k]}",
        )
    return {
        "d405_results_sha256": sha256_file(d405_path),
        "d405_run_v2_3_sha256": sha256_file(d405_run_path),
        "verified_identical_default_params": compared,
        "verified_identical_fhn_params": parsed_sa,
    }


def strip_runtime(rec: dict) -> dict:
    return {k: v for k, v in rec.items() if k != "seed_runtime_seconds"}


def find_home_collisions(homes: list[int], cue_names: list[str]) -> list[tuple[str, str, int]]:
    by_reg: dict[int, list[str]] = {}
    for idx, reg in enumerate(homes):
        by_reg.setdefault(reg, []).append(cue_names[idx])
    cols = []
    for reg, names in sorted(by_reg.items()):
        if len(names) > 1:
            cols.append((names[0], names[1], reg))
    return cols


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


def build_verified_report(emit_only: bool = False) -> None:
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
    det_clean_path = OUT_DIR / "determinism_s341_clean_cache.json"

    for p in (lock_path, dev_path, fresh_path, det_py_path, det_pyO_path, det_clean_path):
        _require(p.exists(), f"Missing required artifact: {p}")

    lock = json.loads(lock_path.read_text())
    dev = json.loads(dev_path.read_text())
    fresh = json.loads(fresh_path.read_text())
    det_py = json.loads(det_py_path.read_text())
    det_pyO = json.loads(det_pyO_path.read_text())
    det_clean = json.loads(det_clean_path.read_text())

    lock_sha = sha256_file(lock_path)
    cur_code_hashes = {
        "seq_organism_v2_4.py": sha256_file(OUT_DIR / "seq_organism_v2_4.py"),
        "run_v2_4.py": sha256_file(OUT_DIR / "run_v2_4.py"),
    }

    # P3: Lock, dev-code identity, timestamps
    _require(lock["fresh_files_present_at_lock"] == [], "Fresh files existed at lock time!")
    _require(lock["frozen_code_sha256"] == cur_code_hashes, "Current code SHA-256 differs from PREREG_LOCK")
    _require(dev["code_sha256"] == cur_code_hashes, "results_dev.json code SHA-256 differs from frozen lock")
    _require(sha256_file(dev_path) == lock["dev_artifacts_sha256"]["results_dev.json"], "results_dev.json hash mismatch vs lock")
    _require(fresh["code_sha256"] == cur_code_hashes, "results_fresh.json code SHA-256 differs from frozen lock")
    _require(fresh["prereg_lock_sha256"] == lock_sha, "results_fresh.json embedded lock SHA mismatch")
    _require(det_py["prereg_lock_sha256"] == lock_sha, "determinism_s341_py.json lock SHA mismatch")
    _require(det_pyO["prereg_lock_sha256"] == lock_sha, "determinism_s341_pyO.json lock SHA mismatch")
    _require(det_clean["prereg_lock_sha256"] == lock_sha, "determinism_s341_clean_cache.json lock SHA mismatch")
    _require(det_py["python_optimize_flag"] == 0, "determinism_s341_py must have optimize=0")
    _require(det_pyO["python_optimize_flag"] == 1, "determinism_s341_pyO must have optimize=1")
    _require(det_clean["python_optimize_flag"] == 0, "determinism_s341_clean_cache must have optimize=0")
    _require(fresh["python_optimize_flag"] == 0, "results_fresh must record optimize=0")

    t_lock = parse_iso_utc(lock["locked_at_utc"])
    t_start = parse_iso_utc(fresh["started_at_utc"])
    t_fin = parse_iso_utc(fresh["finished_at_utc"])
    _require(t_lock < t_start < t_fin, f"Timestamp order violated: lock={t_lock}, start={t_start}, fin={t_fin}")

    # R1, P2, R12
    r1_info = verify_r1_seed_freshness_comprehensive(dev, lock)
    p2_info = verify_p2_live_import_subprocess(lock, fresh)
    r12_info = verify_r12_d405_defaults(fresh)

    # P4: Bit-exact deterministic re-execution on fresh seed 341 across 3 runs (py, pyO, clean Numba cache)
    rows = fresh["results"]["per_seed"]
    seeds = [r["seed"] for r in rows]
    _require(seeds == FRESH_SEEDS, f"Fresh seeds mismatch: {seeds}")
    s341_fresh = strip_runtime(rows[0])
    _require(s341_fresh == strip_runtime(det_py["seed_record"]), "Seed 341 python3 determinism mismatch")
    _require(s341_fresh == strip_runtime(det_pyO["seed_record"]), "Seed 341 python3 -O determinism mismatch")
    _require(s341_fresh == strip_runtime(det_clean["seed_record"]), "Seed 341 clean-Numba-cache determinism mismatch")

    # Independent recomputation of all 11 preregistered directional paired tests
    vectors = {
        "W1_ctx::distractor_delay_joint::ActiveWC_vs_Passive": (
            [r["w1_w2"]["W1_active_wc"]["distractor_delay"]["joint_acc"] for r in rows],
            [r["w1_w2"]["W1_passive_carry"]["distractor_delay"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
        "W1_ctx::silent_delay_50tu_joint::ActiveWC_vs_Passive": (
            [r["w1_w2"]["W1_active_wc"]["silent_delay_50tu"]["joint_acc"] for r in rows],
            [r["w1_w2"]["W1_passive_carry"]["silent_delay_50tu"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
        "W1_ctx::sweep_30_50tu_mean_joint::ActiveWC_vs_Passive": (
            [r["w1_w2"]["W1_active_wc"]["sweep_30_50_mean_joint"] for r in rows],
            [r["w1_w2"]["W1_passive_carry"]["sweep_30_50_mean_joint"] for r in rows],
            "positive", "pp",
        ),
        "W2_causal::distractor_delay_joint::Intact_vs_MidDelayAbl": (
            [r["w1_w2"]["W1_active_wc"]["distractor_delay"]["joint_acc"] for r in rows],
            [r["w1_w2"]["W1_active_wc"]["distractor_delay_mid_ablation"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
        "W2_causal::distractor_delay_acc_given_exit::Intact_vs_MidDelayAbl": (
            [r["w1_w2"]["W1_active_wc"]["distractor_delay"]["acc_given_exit"] for r in rows],
            [r["w1_w2"]["W1_active_wc"]["distractor_delay_mid_ablation"]["acc_given_exit"] for r in rows],
            "positive", "pp",
        ),
        "W2_causal::silent_delay_50tu_joint::Intact_vs_MidDelayAbl": (
            [r["w1_w2"]["W1_active_wc"]["silent_delay_50tu"]["joint_acc"] for r in rows],
            [r["w1_w2"]["W1_active_wc"]["silent_delay_50tu_mid_ablation"]["joint_acc"] for r in rows],
            "positive", "pp",
        ),
        "W3_freeroll_iti::T4_80tu_last_lit_tu::M6_flux_vs_M5_static": (
            [r["w3"]["W3_M6_flux_fhn"]["t4_80tu_last_lit_tu"] for r in rows],
            [r["w3"]["W3_M5_static_fhn"]["t4_80tu_last_lit_tu"] for r in rows],
            "positive", "tu",
        ),
        "W3_freeroll_iti::T4_80tu_coherent_reg_hops::M6_flux_vs_M5_static": (
            [r["w3"]["W3_M6_flux_fhn"]["t4_80tu_coherent_reg_hops"] for r in rows],
            [r["w3"]["W3_M5_static_fhn"]["t4_80tu_coherent_reg_hops"] for r in rows],
            "positive", "hops",
        ),
        "W3_freeroll_iti::T4_80tu_coherent_mouth_hops::M6_flux_vs_M5_static": (
            [r["w3"]["W3_M6_flux_fhn"]["t4_80tu_coherent_mouth_hops"] for r in rows],
            [r["w3"]["W3_M5_static_fhn"]["t4_80tu_coherent_mouth_hops"] for r in rows],
            "positive", "hops",
        ),
        "W3_freeroll_iti::T2_cross_ep_D_to_A::M6_flux_vs_C3b_unforced": (
            [r["w3"]["W3_M6_flux_fhn"]["t2_cross_ep_D_to_A_norm"] for r in rows],
            [r["w3"]["W3_C3b_unforced"]["t2_cross_ep_D_to_A_norm"] for r in rows],
            "negative", "norm",
        ),
        "W3_freeroll_iti::T2_J12::M6_flux_vs_C3b_unforced": (
            [r["w3"]["W3_M6_flux_fhn"]["t2_joint_exact_12tu"] for r in rows],
            [r["w3"]["W3_C3b_unforced"]["t2_joint_exact_12tu"] for r in rows],
            "positive", "pp",
        ),
    }

    locked_members = []
    for fam, fobj in lock["declared_holm_families"].items():
        locked_members.extend(fobj["members"])
    _require(set(vectors.keys()) == set(locked_members), "Declared test keys do not match PREREG_LOCK")
    _require(set(fresh["results"]["paired_tests"].keys()) == set(locked_members), "Runner paired_tests mismatch vs lock")

    indep_tests = {}
    n_scipy_wilc_checked = 0
    total_opposed_seeds = 0
    for name, (tr, ct, exp_dir, unit) in vectors.items():
        diffs = np.asarray(tr, dtype=np.float64) - np.asarray(ct, dtype=np.float64)
        st = indep_seed_stats(diffs.tolist())
        wins = int(np.sum(diffs > 1e-12))
        losses = int(np.sum(diffs < -1e-12))
        ties = int(len(diffs) - wins - losses)
        n_eff = wins + losses
        opposed = losses if exp_dir == "positive" else wins
        total_opposed_seeds += opposed

        p_dp = indep_wilcoxon_dp(diffs)
        p_bf, n_pat = indep_wilcoxon_bruteforce_2m(diffs)
        _require(abs(p_dp - p_bf) < 1e-12, f"{name}: DP p={p_dp} vs 2^m p={p_bf}")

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
            "opposed_seeds": opposed,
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

    indep_holm_fams = {}
    max_holm_p = 0.0
    n_sig_wilc = 0
    n_sig_sign = 0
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
            max_holm_p = max(max_holm_p, hw[k]["holm_adj_p"], hs[k]["holm_adj_p"])
            if hw[k]["significant_at_0_05"]:
                n_sig_wilc += 1
            if hs[k]["significant_at_0_05"]:
                n_sig_sign += 1
        indep_holm_fams[fam] = {"wilcoxon": hw, "sign": hs}

    # R6: Comprehensive per-arm & ALL-condition rail-hit and teleport recomputation directly from per_seed
    w1_act_rows = [r["w1_w2"]["W1_active_wc"] for r in rows]
    w1_pas_rows = [r["w1_w2"]["W1_passive_carry"] for r in rows]
    w3_c3b_rows = [r["w3"]["W3_C3b_unforced"] for r in rows]
    w3_m5_rows = [r["w3"]["W3_M5_static_fhn"] for r in rows]
    w3_m6_rows = [r["w3"]["W3_M6_flux_fhn"] for r in rows]

    def _sum_w1_rail_and_tp(arm_rows: list[dict], expect_abl: bool) -> tuple[int, int]:
        rh = 0
        tp = 0
        req_keys = ("distractor_delay", "silent_delay_50tu")
        abl_keys = ("distractor_delay_mid_ablation", "silent_delay_50tu_mid_ablation")
        for x in arm_rows:
            tp += int(x["phase_teleports_train"])
            for ck in req_keys:
                _require(ck in x and x[ck] is not None, f"Missing required W1 condition {ck}")
                rh += int(x[ck]["rail_hits_hidden"])
                tp += int(x[ck]["teleports_in_eval"])
            if expect_abl:
                for ck in abl_keys:
                    _require(ck in x and x[ck] is not None, f"Missing required W2 ablation condition {ck}")
                    rh += int(x[ck]["rail_hits_hidden"])
                    tp += int(x[ck]["teleports_in_eval"])
            for d_key in ("5", "15", "30", "50"):
                _require(d_key in x["delay_sweep"], f"Missing delay_sweep {d_key}")
                dc = x["delay_sweep"][d_key]
                rh += int(dc["rail_hits_hidden"])
                tp += int(dc["teleports_in_eval"])
        return rh, tp

    w1_pas_rh, w1_pas_tp = _sum_w1_rail_and_tp(w1_pas_rows, expect_abl=False)
    w1_act_rh, w1_act_tp = _sum_w1_rail_and_tp(w1_act_rows, expect_abl=True)
    w3_c3b_rh = sum(int(x["t2_rail_hits_hidden"]) + int(x["t4_80tu_rail_hits_hidden"]) for x in w3_c3b_rows)
    w3_c3b_tp = sum(int(x["t2_phase_teleports_total"]) + int(x["t4_phase_teleports_total"]) for x in w3_c3b_rows)
    w3_m5_rh = sum(int(x["t2_rail_hits_hidden"]) + int(x["t4_80tu_rail_hits_hidden"]) for x in w3_m5_rows)
    w3_m5_tp = sum(int(x["t2_phase_teleports_total"]) + int(x["t4_phase_teleports_total"]) for x in w3_m5_rows)
    w3_m6_t2_rh = sum(int(x["t2_rail_hits_hidden"]) for x in w3_m6_rows)
    w3_m6_t4_rh = sum(int(x["t4_80tu_rail_hits_hidden"]) for x in w3_m6_rows)
    w3_m6_t2_tp = sum(int(x["t2_phase_teleports_total"]) for x in w3_m6_rows)
    w3_m6_t4_tp = sum(int(x["t4_phase_teleports_total"]) for x in w3_m6_rows)

    all_cond_rail_hits = w1_pas_rh + w1_act_rh + w3_c3b_rh + w3_m5_rh + w3_m6_t2_rh + w3_m6_t4_rh
    all_cond_teleports = w1_pas_tp + w1_act_tp + w3_c3b_tp + w3_m5_tp + w3_m6_t2_tp + w3_m6_t4_tp

    w4_check = {
        "W1_active_wc_max_refrac_inh_during_ep": max(x["max_refrac_inh_during_ep"] for x in w1_act_rows),
        "W1_active_wc_max_gate_during_encode_ep": max(x["max_gate_during_encode_ep"] for x in w1_act_rows),
        "W1_active_wc_max_ep_grad_rel_err": max(x["ep_grad_rel_err_active_vs_frozen"] for x in w1_act_rows),
        "W1_active_wc_max_e2e_dC": max(x["e2e_C_max_diff_vs_zero"] for x in w1_act_rows),
        "W1_active_wc_max_herm_err": max(x["hermiticity_error"] for x in w1_act_rows),
        "W1_active_wc_max_roll_refrac_inh": max(x["distractor_delay"]["max_roll_refrac_inh"] for x in w1_act_rows),
        "W1_active_wc_all_cond_rail_hits": w1_act_rh,
        "W1_active_wc_all_cond_teleports": w1_act_tp,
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
        "W3_M6_t2_rail_hits": w3_m6_t2_rh,
        "W3_M6_t4_rail_hits": w3_m6_t4_rh,
        "W3_M6_t2_teleports": w3_m6_t2_tp,
        "W3_M6_t4_teleports": w3_m6_t4_tp,
        "all_conditions_phase_teleports_total": all_cond_teleports,
        "all_conditions_rail_hits_hidden_total": all_cond_rail_hits,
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
    _require(all_cond_teleports == 0, f"All-condition phase teleports != 0: {all_cond_teleports}")
    _require(all_cond_rail_hits == 0, f"All-condition hidden rail hits != 0: {all_cond_rail_hits}")
    _require(fresh["results"]["w4_invariants"]["all_invariants_pass"] is True, "Stored W4 invariants not passing")

    # R5, R7, R8, R9, N5: Derive EVERY edge-case fact directly from raw per_seed records (including passive & all 3 W3 arms)
    w1_collisions = []
    for r in rows:
        wa = r["w1_w2"]["W1_active_wc"]
        wp = r["w1_w2"]["W1_passive_carry"]
        _require(wa["distinct_homes"] == wp["distinct_homes"], f"W1 distinct_homes mismatch on seed {r['seed']}")
        _require(wa["homes"] == wp["homes"], f"W1 homes mismatch between passive and active on seed {r['seed']}")
        if not wa["distinct_homes"]:
            cols = find_home_collisions(wa["homes"], W1_CUE_NAMES)
            w1_collisions.append({
                "seed": r["seed"],
                "homes": wa["homes"],
                "collisions": cols,
                "pas_dist": wp["distractor_delay"]["joint_acc"],
                "act_dist": wa["distractor_delay"]["joint_acc"],
            })
    _require(len(w1_collisions) == 1, f"Expected 1 W1 collision seed, got {w1_collisions}")
    w1_col = w1_collisions[0]
    w1_col_c1, w1_col_c2, w1_col_reg = w1_col["collisions"][0]

    t2_collisions = []
    for r in rows:
        c3 = r["w3"]["W3_C3b_unforced"]
        m5 = r["w3"]["W3_M5_static_fhn"]
        m6 = r["w3"]["W3_M6_flux_fhn"]
        _require(
            c3["t2_distinct_homes"] == m5["t2_distinct_homes"] == m6["t2_distinct_homes"],
            f"W3 T2 distinct_homes mismatch across arms on seed {r['seed']}",
        )
        if not m6["t2_distinct_homes"]:
            cols_c3 = find_home_collisions(c3["t2_homes"], T2_CUE_NAMES)
            cols_m5 = find_home_collisions(m5["t2_homes"], T2_CUE_NAMES)
            cols_m6 = find_home_collisions(m6["t2_homes"], T2_CUE_NAMES)
            _require(cols_c3 == cols_m5 == cols_m6, f"W3 T2 collision mismatch across arms on seed {r['seed']}")
            t2_collisions.append({
                "seed": r["seed"],
                "homes": m6["t2_homes"],
                "collisions": cols_m6,
                "c3b_j12": c3["t2_joint_exact_12tu"],
                "m5_j12": m5["t2_joint_exact_12tu"],
                "m6_j12": m6["t2_joint_exact_12tu"],
                "m6_da": m6["t2_cross_ep_D_to_A_norm"],
            })
    _require(len(t2_collisions) == 1, f"Expected 1 T2 collision seed, got {t2_collisions}")
    t2_col = t2_collisions[0]
    t2_col_c1, t2_col_c2, t2_col_reg = t2_col["collisions"][0]
    _require(total_opposed_seeds == 0, f"Expected 0 opposed seeds for Wilcoxon/sign coincidence note, got {total_opposed_seeds}")

    # R3: Seed 349 early quench calculation
    m6_t4_quench_rows = [
        {
            "seed": r["seed"],
            "mean_last_lit_tu": r["w3"]["W3_M6_flux_fhn"]["t4_80tu_last_lit_tu"],
            "ge_60tu_rate": r["w3"]["W3_M6_flux_fhn"]["t4_80tu_ge_60tu_rate"],
            "max_rRoll": r["w3"]["W3_M6_flux_fhn"]["t4_80tu_max_refrac_inh"],
            "implied_single_quench_tu": round(5.0 * r["w3"]["W3_M6_flux_fhn"]["t4_80tu_last_lit_tu"] - 4.0 * 80.0, 2),
        }
        for r in rows if r["w3"]["W3_M6_flux_fhn"]["t4_80tu_max_refrac_inh"] > 0.0
    ]
    _require(len(m6_t4_quench_rows) == 1, f"Expected 1 M6 T4 early-quench seed, got {m6_t4_quench_rows}")
    q349 = m6_t4_quench_rows[0]
    n_t4_rollouts_total = len(rows) * 5
    n_t4_rollouts_ge60 = int(round(sum(x["t4_80tu_ge_60tu_rate"] * 5.0 for x in w3_m6_rows)))
    n_t4_seeds_at_80 = sum(1 for x in w3_m6_rows if abs(x["t4_80tu_last_lit_tu"] - 80.0) < 1e-9)

    # R5: W2 ablation distractor capture computed directly from ablation records
    w2_abl_dcap_stats = indep_seed_stats([
        x["distractor_delay_mid_ablation"]["distractor_capture_rate"] for x in w1_act_rows
    ])

    # R7: M6 vs M5 T2 J12 exact comparison
    m6_vs_m5_t2_j12 = indep_seed_stats([
        r["w3"]["W3_M6_flux_fhn"]["t2_joint_exact_12tu"] - r["w3"]["W3_M5_static_fhn"]["t2_joint_exact_12tu"]
        for r in rows
    ])
    n_m6_m5_j12_equal = sum(
        1 for r in rows
        if abs(r["w3"]["W3_M6_flux_fhn"]["t2_joint_exact_12tu"] - r["w3"]["W3_M5_static_fhn"]["t2_joint_exact_12tu"]) < 1e-12
    )

    w2_abl_min_exits = min(x["distractor_delay_mid_ablation"]["n_exits"] for x in w1_act_rows)
    w2_abl_max_exits = max(x["distractor_delay_mid_ablation"]["n_exits"] for x in w1_act_rows)
    w2_abl_n_trials = w1_act_rows[0]["distractor_delay_mid_ablation"]["n_trials"]
    _require(w2_abl_min_exits > 0, "Zero exits on some W2 ablated seed")

    # Config-derived constants (zero hardcoding!)
    amp_max_val = float(fresh["amp_max_rail"])
    w1_cfg = fresh["config_w1_active"]
    m6_cfg = fresh["config_w3_m6"]
    pm_units_val = int(w1_cfg["pm_units"])
    pm_mu_val = float(w1_cfg["pm_mu"])
    pm_period_tu = int(round(2 * int(w1_cfg["pm_half_cycle_steps"]) * 0.01))
    slow_decay_val = float(fresh["config_w1_passive"]["slow_decay"])
    slow_tau_val = 1.0 / slow_decay_val
    n_mods = p2_info["n_verified_modules"]
    n_unrel_studies = len(r1_info["unrelated_non_wseq_study_overlaps"])
    n_w1_sig = sum(1 for v in indep_holm_fams["W1_ctx"]["wilcoxon"].values() if v["significant_at_0_05"])
    n_w1_tot = len(indep_holm_fams["W1_ctx"]["wilcoxon"])
    n_w2_sig = sum(1 for v in indep_holm_fams["W2_causal"]["wilcoxon"].values() if v["significant_at_0_05"])
    n_w2_tot = len(indep_holm_fams["W2_causal"]["wilcoxon"])
    n_w3_sig = sum(1 for v in indep_holm_fams["W3_freeroll_iti"]["wilcoxon"].values() if v["significant_at_0_05"])
    n_w3_tot = len(indep_holm_fams["W3_freeroll_iti"]["wilcoxon"])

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

    t_w1_dist = indep_tests["W1_ctx::distractor_delay_joint::ActiveWC_vs_Passive"]
    h_w1_dist = indep_holm_fams["W1_ctx"]["wilcoxon"]["W1_ctx::distractor_delay_joint::ActiveWC_vs_Passive"]["holm_adj_p"]
    t_w1_sil = indep_tests["W1_ctx::silent_delay_50tu_joint::ActiveWC_vs_Passive"]
    h_w1_sil = indep_holm_fams["W1_ctx"]["wilcoxon"]["W1_ctx::silent_delay_50tu_joint::ActiveWC_vs_Passive"]["holm_adj_p"]
    t_w1_sw = indep_tests["W1_ctx::sweep_30_50tu_mean_joint::ActiveWC_vs_Passive"]
    h_w1_sw = indep_holm_fams["W1_ctx"]["wilcoxon"]["W1_ctx::sweep_30_50tu_mean_joint::ActiveWC_vs_Passive"]["holm_adj_p"]

    t_w2_dist = indep_tests["W2_causal::distractor_delay_joint::Intact_vs_MidDelayAbl"]
    h_w2_dist = indep_holm_fams["W2_causal"]["wilcoxon"]["W2_causal::distractor_delay_joint::Intact_vs_MidDelayAbl"]["holm_adj_p"]
    t_w2_age = indep_tests["W2_causal::distractor_delay_acc_given_exit::Intact_vs_MidDelayAbl"]
    h_w2_age = indep_holm_fams["W2_causal"]["wilcoxon"]["W2_causal::distractor_delay_acc_given_exit::Intact_vs_MidDelayAbl"]["holm_adj_p"]
    t_w2_sil = indep_tests["W2_causal::silent_delay_50tu_joint::Intact_vs_MidDelayAbl"]
    h_w2_sil = indep_holm_fams["W2_causal"]["wilcoxon"]["W2_causal::silent_delay_50tu_joint::Intact_vs_MidDelayAbl"]["holm_adj_p"]

    t_w3_ll = indep_tests["W3_freeroll_iti::T4_80tu_last_lit_tu::M6_flux_vs_M5_static"]
    h_w3_ll = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T4_80tu_last_lit_tu::M6_flux_vs_M5_static"]["holm_adj_p"]
    t_w3_rh = indep_tests["W3_freeroll_iti::T4_80tu_coherent_reg_hops::M6_flux_vs_M5_static"]
    h_w3_rh = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T4_80tu_coherent_reg_hops::M6_flux_vs_M5_static"]["holm_adj_p"]
    t_w3_mh = indep_tests["W3_freeroll_iti::T4_80tu_coherent_mouth_hops::M6_flux_vs_M5_static"]
    h_w3_mh = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T4_80tu_coherent_mouth_hops::M6_flux_vs_M5_static"]["holm_adj_p"]
    t_w3_da = indep_tests["W3_freeroll_iti::T2_cross_ep_D_to_A::M6_flux_vs_C3b_unforced"]
    h_w3_da = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T2_cross_ep_D_to_A::M6_flux_vs_C3b_unforced"]["holm_adj_p"]
    t_w3_j12 = indep_tests["W3_freeroll_iti::T2_J12::M6_flux_vs_C3b_unforced"]
    h_w3_j12 = indep_holm_fams["W3_freeroll_iti"]["wilcoxon"]["W3_freeroll_iti::T2_J12::M6_flux_vs_C3b_unforced"]["holm_adj_p"]

    lines: list[str] = []
    lines.append("# Wave 6 Track 6B (`d410_working_context_freeroll`): Working-Context Bistable Latch & Flux-Gated Continuous Free-Roll Report")
    lines.append("")
    lines.append("> ## Promotable Claim (preregistered; self-attested local lock; independently audited)")
    lines.append(
        f"> **`d410_working_context_freeroll` (W_seq v2.4).** Continuous-time coupled-oscillator simulation on the `{pm_period_tu}-tu` continuous pacemaker (`pm_mu = {pm_mu_val}`, `pm_units = {pm_units_val}`). Fresh seeds `341–360` (`n = {len(rows)}`), verified disjoint from all `{r1_info['n_prior_wseq_unique_seeds']}` seeds (`{r1_info['prior_wseq_seeds_min']}–{r1_info['prior_wseq_seeds_max']}`) in `{r1_info['n_prior_wseq_json_files']}` prior `W_seq` JSON files, all `d410` dev scripts/results (`{DEV_SEEDS[0]}–{DEV_SEEDS[-1]}`), and all neighboring studies `d406–d409`/`d411` (`0` overlap; full `{r1_info['all_other_studies_dirs_scanned']}`-study scan found seed reuse only in `{n_unrel_studies}` unrelated non-`W_seq` earlier studies: `{', '.join(sorted(r1_info['unrelated_non_wseq_study_overlaps'].keys()))}`). Frozen code `{cur_code_hashes['seq_organism_v2_4.py'][:8]}…`/`{cur_code_hashes['run_v2_4.py'][:8]}…`; self-attested local lock `{lock_sha[:8]}…` (`{lock['locked_at_utc']}`, uncommitted). `{len(indep_tests)}` preregistered directional paired tests across `3` Holm-Bonferroni families (`W1–W3`), plus deterministic invariants (`W4`); all `{len(rows)}` fresh seeds included in every mean. **All `{n_sig_wilc}/{len(indep_tests)}` tests are Holm-significant on exact Wilcoxon and `{n_sig_sign}/{len(indep_tests)}` on exact sign tests (largest Holm-adjusted `p = {max_holm_p:.1e}`), with `{total_opposed_seeds}` seeds opposite to the preregistered direction across all `{len(indep_tests)}` tests** (because every non-tied seed moves in the preregistered direction, the two tests coincide at `p = 2^(1−m)` and are not independent corroboration)."
    )
    lines.append(">")
    lines.append(
        f"> **W1 — Bistable Landau-Ginzburg working-context latch beats `d405`'s default passive `slow_bell` (`τ ≈ {slow_tau_val:.1f} tu`, `{n_w1_sig}/{n_w1_tot}` Holm-sig).** "
        f"Matched arms (`refrac_mode = 6`, identical `d405` `ctx_*` and mode-5 FHN parameters verified against `d405`); only `wc_mode` differs (`0` vs `1`). "
        f"Distractor+25 tu (`X1, X2` capture `{fmt_pct(s_pas['distractor_delay']['distractor_capture_rate']['mean'], 1)}` / `{fmt_pct(s_act['distractor_delay']['distractor_capture_rate']['mean'], 1)}`): strict post-gate joint accuracy **`{fmt_pct(s_act['distractor_delay']['joint_acc']['mean'])}`** vs **`{fmt_pct(s_pas['distractor_delay']['joint_acc']['mean'])}`** (`{fmt_pp(t_w1_dist['mean_diff'])}`, 95% CI `[{t_w1_dist['ci_low']*100:+.2f}, {t_w1_dist['ci_high']*100:+.2f}] pp`, `{t_w1_dist['wins']}/{t_w1_dist['ties']}/{t_w1_dist['losses']}`, Holm `p = {h_w1_dist:.1e}`; accuracy given hub exit `{fmt_pct(s_act['distractor_delay']['acc_given_exit']['mean'])}` vs `{fmt_pct(s_pas['distractor_delay']['acc_given_exit']['mean'])}`, passive at chance). "
        f"Extended silent `50-tu` obs-OFF delay (no distractors): **`{fmt_pct(s_act['silent_delay_50tu']['joint_acc']['mean'])}`** vs **`{fmt_pct(s_pas['silent_delay_50tu']['joint_acc']['mean'])}`** (`{fmt_pp(t_w1_sil['mean_diff'])}`, CI `[{t_w1_sil['ci_low']*100:+.2f}, {t_w1_sil['ci_high']*100:+.2f}] pp`, `{t_w1_sil['wins']}/{t_w1_sil['ties']}/{t_w1_sil['losses']}`, Holm `p = {h_w1_sil:.1e}`; intact `wc` at release `{s_act['silent_delay_50tu']['mean_wc_at_release']['mean']:.3f}`). "
        f"Delay sweep (`X1 + Δ ∈ {{5, 15, 30, 50}} tu`): passive `{s_pas['delay_sweep']['5']['joint_acc']['mean']*100:.1f}% → {s_pas['delay_sweep']['15']['joint_acc']['mean']*100:.1f}% → {s_pas['delay_sweep']['30']['joint_acc']['mean']*100:.1f}% → {s_pas['delay_sweep']['50']['joint_acc']['mean']*100:.1f}%` vs latch `{s_act['delay_sweep']['5']['joint_acc']['mean']*100:.1f}% → {s_act['delay_sweep']['15']['joint_acc']['mean']*100:.1f}% → {s_act['delay_sweep']['30']['joint_acc']['mean']*100:.1f}% → {s_act['delay_sweep']['50']['joint_acc']['mean']*100:.1f}%` (`30/50-tu` mean `{fmt_pp(t_w1_sw['mean_diff'])}`, `{t_w1_sw['wins']}/{t_w1_sw['ties']}/{t_w1_sw['losses']}`, Holm `p = {h_w1_sw:.1e}`; latched `wc` at release `{s_act['delay_sweep']['5']['mean_wc_at_release']['mean']:.3f}, {s_act['delay_sweep']['15']['mean_wc_at_release']['mean']:.3f}, {s_act['delay_sweep']['30']['mean_wc_at_release']['mean']:.3f}, {s_act['delay_sweep']['50']['mean_wc_at_release']['mean']:.3f}`). "
        f"Scope: no decay-matched passive arm; shielding is order-based (distractor before commit and mid-trial switching untested); DOWN-state clearing has begun by `50 tu` (`wc = {s_act['delay_sweep']['50']['mean_wc_at_release']['mean']:.3f}` / `{s_act['silent_delay_50tu']['mean_wc_at_release']['mean']:.3f}`), so latch horizon is finite and delays `> 50 tu` are untested."
    )
    lines.append(">")
    lines.append(
        f"> **W2 — Resetting `wc` mid-delay removes the context effect, showing causal mediation by internal working-context state (`{n_w2_sig}/{n_w2_tot}` Holm-sig; `THOUGHT-2`).** "
        f"On the exact same adapted `W1_active_wc` organism with identical RNG streams, zeroing ONLY `org.wc[:] = 0.0` at the obs-OFF delay midpoint (leaving `body.C`, fast registers, `W_seq_c`, `W_ctx`, `fatigue`, `refrac`, and `pacemaker` untouched; `slow_bell` has no readout pathway in `wc_mode = 1`) dropped distractor+delay strict joint accuracy **`{fmt_pct(s_act['distractor_delay']['joint_acc']['mean'])} → {fmt_pct(s_act['distractor_delay_mid_ablation']['joint_acc']['mean'])}`** (`{fmt_pp(t_w2_dist['mean_diff'])}`, CI `[{t_w2_dist['ci_low']*100:+.2f}, {t_w2_dist['ci_high']*100:+.2f}] pp`, `{t_w2_dist['wins']}/{t_w2_dist['ties']}/{t_w2_dist['losses']}`, Holm `p = {h_w2_dist:.1e}`). "
        f"Hub exit stayed active (`{fmt_pct(s_act['distractor_delay_mid_ablation']['hub_exit_rate']['mean'], 1)}`, `{w2_abl_min_exits}–{w2_abl_max_exits}/{w2_abl_n_trials}` exits/seed) while accuracy given exit to `{{B, C}}` fell **`{fmt_pct(s_act['distractor_delay']['acc_given_exit']['mean'])} → {fmt_pct(s_act['distractor_delay_mid_ablation']['acc_given_exit']['mean'])}`** (`{fmt_pp(t_w2_age['mean_diff'])}`, `{t_w2_age['wins']}/{t_w2_age['ties']}/{t_w2_age['losses']}`, Holm `p = {h_w2_age:.1e}`), consistent with erasure followed by capture of the reopened slot by a non-context register. "
        f"On the silent `50-tu` delay, mid-delay reset dropped accuracy **`{fmt_pct(s_act['silent_delay_50tu']['joint_acc']['mean'])} → {fmt_pct(s_act['silent_delay_50tu_mid_ablation']['joint_acc']['mean'])}`** (`{fmt_pp(t_w2_sil['mean_diff'])}`, `{t_w2_sil['wins']}/{t_w2_sil['ties']}/{t_w2_sil['losses']}`, Holm `p = {h_w2_sil:.1e}`); ablated silent-50 `wc` at release rebounded partially to `{s_act['silent_delay_50tu_mid_ablation']['mean_wc_at_release']['mean']:.3f}` (vs `{s_act['distractor_delay_mid_ablation']['mean_wc_at_release']['mean']:.3f}` after distractors) because residual fast-register activity partially re-seeds `wc` before FHN quenching, making the silent `W2` drop a lower bound on `wc`'s role."
    )
    lines.append(">")
    lines.append(
        f"> **W3 — Flux-gated FHN homeostat (`refrac_mode = 6`) sustains `≥ 60 tu` continuous free-roll on `{n_t4_rollouts_ge60}/{n_t4_rollouts_total}` rollouts while preserving `d405`'s `D→A = 0` ITI clearing (`{n_w3_sig}/{n_w3_tot}` Holm-sig; `THOUGHT-1`).** "
        f"Adding purely body-state register power-envelope flux `Φ(t) = Σ_m |p_m(t) − p_ema_m(t)|` (`g_flux = {m6_cfg['refrac_flux_gain']}`, `Φ_0 = {m6_cfg['refrac_flux_thresh']}`, UP-state ramp `(1 − clamp(v, 0, 1))`) extended `T4 80-tu` last-lit time from `d405`'s static-timeout FHN (`mode = 5`) **`{s_m5['t4_80tu_last_lit_tu']['mean']:.2f} ± {s_m5['t4_80tu_last_lit_tu']['sd_ddof1']:.2f} tu`** (`{s_m5['t4_80tu_ge_60tu_rate']['mean']*100:.1f}% ≥ 60 tu`) to **`{s_m6['t4_80tu_last_lit_tu']['mean']:.2f} ± {s_m6['t4_80tu_last_lit_tu']['sd_ddof1']:.2f} tu`** (`{t_w3_ll['mean_diff']:+.2f} tu`, CI `[{t_w3_ll['ci_low']:+.2f}, {t_w3_ll['ci_high']:+.2f}] tu` on right-censored `80-tu` cap, `{t_w3_ll['wins']}/{t_w3_ll['ties']}/{t_w3_ll['losses']}`, Holm `p = {h_w3_ll:.1e}`): **`≥ 60 tu` on `{n_t4_rollouts_ge60}/{n_t4_rollouts_total}` rollouts (`{s_m6['t4_80tu_ge_60tu_rate']['mean']*100:.1f}%`); at the `80-tu` cap on all `5` rollouts for `{n_t4_seeds_at_80}/{len(rows)}` seeds** (seed `{q349['seed']}` had `1/5` rollout quench early, implied `{q349['implied_single_quench_tu']:.1f} tu` if the other `4/5` reached `80.0 tu`, strictly in `[{q349['implied_single_quench_tu']:.1f}, 60.0) tu`, `max_rRoll = {q349['max_rRoll']:.2f}`). "
        f"Discharge occurs in bursts at hops (mean `T4` rollout flux `{s_m6['t4_80tu_mean_flux']['mean']:.2f}` vs threshold `{m6_cfg['refrac_flux_thresh']}`, peak `{s_m6['t4_80tu_max_flux']['mean']:.2f}`), increasing coherent cyclic register hops **`{s_m5['t4_80tu_coherent_reg_hops']['mean']:.2f} → {s_m6['t4_80tu_coherent_reg_hops']['mean']:.2f}`** (`{t_w3_rh['mean_diff']:+.2f}`, Holm `p = {h_w3_rh:.1e}`) and spoken mouth hops **`{s_m5['t4_80tu_coherent_mouth_hops']['mean']:.2f} → {s_m6['t4_80tu_coherent_mouth_hops']['mean']:.2f}`** (`{t_w3_mh['mean_diff']:+.2f}`, Holm `p = {h_w3_mh:.1e}`). "
        f"On `T2` live ITIs (`seq_scale = {m6_cfg['seq_scale']}`), `mode = 6` preserves `d405`'s clearing: `D→A = 0.0000` on `{s_m6['t2_D_to_A_exact_zero_count']}/{len(rows)}` seeds (identical to `mode = 5`, vs `C3b` `{s_c3b['t2_cross_ep_D_to_A_norm']['mean']:.4f}`, `{t_w3_da['mean_diff']:+.4f}`, `{t_w3_da['wins']}/{t_w3_da['ties']}/{t_w3_da['losses']}`, Holm `p = {h_w3_da:.1e}`) and `T2 J12 = {fmt_pct(s_m6['t2_joint_exact_12tu']['mean'])}` vs `C3b` `{fmt_pct(s_c3b['t2_joint_exact_12tu']['mean'])}` (`{fmt_pp(t_w3_j12['mean_diff'])}`, `{t_w3_j12['wins']}/{t_w3_j12['ties']}/{t_w3_j12['losses']}`, Holm `p = {h_w3_j12:.1e}`; `M6 − M5` `T2 J12 = {fmt_pp(m6_vs_m5_t2_j12['mean'])}` on `{n_m6_m5_j12_equal}/{len(rows)}` seeds). "
        f"Scope: `W1` training-ITI stalls fall in the closed-gate half while `T2` sits near the gate-opening boundary (inferred from protocol timing) and `T4` rollouts are entirely gate-open, so gate-open stall quenching is supported only indirectly."
    )
    lines.append(">")
    lines.append(
        f"> **W4 — Deterministic invariants verified on `{len(rows)}/{len(rows)}` seeds (`LM-ARCH-V3` Invariant #2).** "
        f"Across all `{len(rows)}` seeds on `W1_active_wc`, `W3_M6 T2`, and `W3_M6 T4`: `max_refrac_inh_during_ep = {fmt_sci(w4_check['W1_active_wc_max_refrac_inh_during_ep'])}` across every training EP window, `max_gate_during_encode_ep = {fmt_sci(w4_check['W1_active_wc_max_gate_during_encode_ep'])}`, and `ep_grad_rel_err_active_vs_frozen = {fmt_sci(w4_check['W1_active_wc_max_ep_grad_rel_err'])}` on the end-of-training snapshot per arm (the `wc` half holds by construction because `g_roll = 0` during EP). Live-ITI `W_seq`-isolation bounds vs `W = 0` twin: `max e2e |ΔC| = {fmt_sci(w4_check['W1_active_wc_max_e2e_dC'])}` (`W1_active_wc`), `{fmt_sci(w4_check['W3_M6_t2_max_e2e_dC'])}` (`W3_M6 T2`), `{fmt_sci(w4_check['W3_M6_t4_max_e2e_dC'])}` (`W3_M6 T4`). Hermiticity error = `{fmt_sci(w4_check['W1_active_wc_max_herm_err'])}` on `W1` and `T2` (`T4` Hermiticity not measured). Across all training and evaluation conditions (including delay sweep and ablations), `{all_cond_teleports}` phase teleports (home-probe clones are phase-set by design) and `{all_cond_rail_hits}` hidden rail hits in readout rollouts against `AMP_MAX = {amp_max_val}`."
    )
    lines.append(">")
    lines.append("> **Required qualifications & edge-case disclosures.**")
    lines.append(
        f"> - Lock and timestamps are self-attested until committed; provenance rests on identical lock-time, fresh-run, and live subprocess module hashes (`{n_mods}/{n_mods}`), clean git state on all `{p2_info['n_core_git_files_checked']}` core `lm_core/organism` files (including both `__init__.py` files), `0` bare `assert`s, and `3` bit-exact deterministic re-executions of fresh seed `341` (`python3`, `python3 -O`, and clean-Numba-cache `python3`)."
    )
    lines.append(
        f"> - Home collisions (all `{len(rows)}` seeds retained in every mean): on `W1` seed `{w1_col['seed']}` (`{s_act['n_distinct_homes']}/{len(rows)}` distinct in both `W1` arms), cues `{w1_col_c1}` and `{w1_col_c2}` collided onto register `{w1_col_reg}` (causing the sole distractor+delay tie `{fmt_pct(w1_col['pas_dist'], 1)} vs {fmt_pct(w1_col['act_dist'], 1)}`); on `W3 T2` seed `{t2_col['seed']}` (`{s_m6['n_t2_distinct_homes']}/{len(rows)}` distinct across all `3` `W3` arms; `T4` `{s_m6['n_t4_distinct_homes']}/{len(rows)}` distinct), cues `{t2_col_c1}` and `{t2_col_c2}` collided onto register `{t2_col_reg}`, causing `J12 = {fmt_pct(t2_col['m6_j12'], 0)}` on `C3b`, `M5`, and `M6` even with `D→A = {t2_col['m6_da']:.1f}`."
    )
    lines.append(
        f"> - Remaining protocol scaffold: `E_sens` is label-free but stimulus-driven (cue mean `{s_m6['t2_mean_cue_esens']['mean']:.2f}`; step-0 ITI entry decay peak `{s_m6['t2_max_iti_esens']['mean']:.2f}`; mean ITI `E_sens` and test-trial pre-commit `wc` were not logged); `0.6-tu` pre-cue `-8` gaps; `-10` filing suppression during initial carving; phase-locked onset; per-window switched coupling gains."
    )
    lines.append("")
    lines.append(
        f"*Generated deterministically by [`generate_report.py`](file://{OUT_DIR}/generate_report.py) (zero bare `assert`s; imports frozen modules only inside an isolated `P2` subprocess). Independent verification: `{len(indep_tests)}` exact Wilcoxon DP + `{len(indep_tests)}` meet-in-the-middle `2^m` subset-sum enumerations (`scipy.stats.rankdata`) + `{n_scipy_wilc_checked}` tie-free `scipy.stats.wilcoxon` checks + `{len(indep_tests)}` `scipy.stats.binomtest` checks + `3` bit-exact deterministic re-executions on seed `341` (`python3`, `python3 -O`, and clean-Numba-cache `python3`, `MATCH = YES`) + `0` markdown table lint errors.*"
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 1: Provenance
    lines.append("## 1. Provenance (`P1–P4`, `R1`, `R12`), Lock Interlock & Deterministic Re-Execution (`341–360`, `n = 20`)")
    lines.append("")
    lines.append(f"- **Preregistration lock (self-attested local lock):** [`PREREG_LOCK.json`](file://{OUT_DIR}/PREREG_LOCK.json) (`locked_at_utc = {lock['locked_at_utc']}`, SHA-256 `{lock_sha}`) recorded `fresh_files_present_at_lock = []` and strictly precedes fresh execution (`{fresh['started_at_utc']}` → `{fresh['finished_at_utc']}`, runtime `{fresh['results']['runtime_seconds']:.1f}s` on 1 single-threaded CPU). Embedded `prereg_lock_sha256` matches across `results_fresh.json` and all `3` determinism files.")
    lines.append(f"- **Dev-code provenance:** `results_dev.json[\"code_sha256\"]` equals `PREREG_LOCK.json[\"frozen_code_sha256\"]` byte-for-byte (`dev` runtime `{dev['results']['runtime_seconds']:.1f}s` on seeds `101–105`).")
    nbr_summary = ", ".join(
        f"{k} ({v['n_json_files']} JSONs)"
        for k, v in sorted(r1_info["neighbor_studies_d406_d411"].items())
    )
    unrel_summary = ", ".join(
        f"{k}: {len(v)} seeds"
        for k, v in sorted(r1_info["unrelated_non_wseq_study_overlaps"].items())
    )
    lines.append(f"- **`R1` comprehensive seed freshness:** (a) Grep of `d410` dev scripts (`{', '.join(sorted(r1_info['d410_dev_scripts_hits_341_360'].keys()))}`) found `0` mentions of seeds `341–360`, and `results_dev.json` ran strictly `{r1_info['d410_results_dev_seeds']}`. (b) Prior `W_seq` scan (`{r1_info['n_prior_wseq_json_files']}` JSON files across `{', '.join(r1_info['prior_wseq_dirs'])}`, `{r1_info['n_prior_wseq_unique_seeds']}` seeds `{r1_info['prior_wseq_seeds_min']}–{r1_info['prior_wseq_seeds_max']}`, exact match with `PREREG_LOCK.json`) found `0` overlaps with `341–360`. (c) Neighboring studies `d406–d409` and `d411` (`{nbr_summary}`) found `0` overlaps with `341–360`. (d) Full scan of all `{r1_info['all_other_studies_dirs_scanned']}` other `studies/*` directories (`{r1_info['all_other_studies_jsons_scanned']}` JSON files) found integer reuse only in `{n_unrel_studies}` unrelated non-`W_seq` earlier studies (`{unrel_summary}`).")
    lines.append(f"- **`P2` runtime import trace & `v1` integrity:** Lock-time, fresh-run, and isolated live-subprocess `loaded_modules` match identically (`{n_mods}/{n_mods}` SHA-256 digests); all `lm_core` modules load from `{FRONTIER_ROOT}`; `HEAD = {p2_info['frontier_head']}`; `git status` on all `{p2_info['n_core_git_files_checked']}` core `lm_core/organism` files (including both `__init__.py` files) is empty (`''`).")
    lines.append(f"- **`R12` `d405` baseline match:** Programmatically verified identical against `d405_wseq_autonomous_clock/results_fresh.json` (SHA-256 `{r12_info['d405_results_sha256'][:12]}…`) and `run_v2_3.py` (`{r12_info['d405_run_v2_3_sha256'][:12]}…`) across `W1` passive/active and `W3` `M5`/`M6` for all `{len(r12_info['verified_identical_default_params'])}` shared default parameters and all `{len(r12_info['verified_identical_fhn_params'])}` mode-5 FHN parameters.")
    lines.append(f"- **`P4` deterministic re-execution & zero-assert guard:** AST audit confirmed `0` bare `assert`s across `seq_organism_v2_4.py`, `run_v2_4.py`, and `generate_report.py`. Three re-executions of frozen `run_v2_4.py` on fresh seed `341` matched `results_fresh.json` bit-identically across all fields (excluding wall-clock `seed_runtime_seconds`): `python3` (`optimize=0`, [`determinism_s341_py.json`](file://{OUT_DIR}/determinism_s341_py.json)), `python3 -O` (`optimize=1`, [`determinism_s341_pyO.json`](file://{OUT_DIR}/determinism_s341_pyO.json)), and clean empty-Numba-cache `python3` ([`determinism_s341_clean_cache.json`](file://{OUT_DIR}/determinism_s341_clean_cache.json)).")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 2: W1 & W2
    lines.append("## 2. Families `W1` & `W2`: Active Working-Context Latch Across Distractors & Observations-OFF Delays + Causal Mid-Delay Ablation (`341–360`, `n = 20`)")
    lines.append("")
    lines.append(
        f"**Physics & scope:** Matched `{pm_period_tu}-tu` continuous-clock arms (`pm_mu = {pm_mu_val}`, `pm_units = {pm_units_val}`, `refrac_mode = 6`, verified `d405` `ctx_*` defaults `ctx_gain = {w1_cfg['ctx_gain']}, ctx_baseline = {w1_cfg['ctx_baseline']}, ctx_min = {w1_cfg['ctx_min']}, ctx_max = {w1_cfg['ctx_max']}`); only `wc_mode` differs (`0` = `d405` passive `slow_bell`, `slow_decay = {slow_decay_val}`, `τ ≈ {slow_tau_val:.1f} tu`, no decay-matched passive arm; `1` = Landau-Ginzburg working-context bank `wc_well = {w1_cfg['wc_well']}, wc_theta = {w1_cfg['wc_theta']}, wc_write_gain = {w1_cfg['wc_write_gain']}, wc_occ_inh = {w1_cfg['wc_occ_inh']}, wc_lat_inh = {w1_cfg['wc_lat_inh']}, wc_clear_rate = {w1_cfg['wc_clear_rate']}`). Because write shielding (`max(0, 1 − {w1_cfg['wc_occ_inh']}·W_other)`) is occupancy/order-based, distractors arriving *after* the commit cue are excluded while a distractor *before* commit or mid-trial context switching is untested. All accuracies are strict post-gate joint accuracy over `[0, first_gate_open + {fresh['post_gate_branch_window_tu']} tu]`. On `W2`, resetting `org.wc[:] = 0.0` at the delay midpoint leaves `body.C`, fast registers, `W_seq_c`, `W_ctx`, `fatigue`, `refrac`, and `pacemaker` untouched (`slow_bell` has no readout pathway in `wc_mode = 1`); the post-reset accuracy drop to chance (`{fmt_pct(s_act['distractor_delay_mid_ablation']['acc_given_exit']['mean'])}`) is consistent with erasure followed by capture of the reopened slot by a subsequent non-context register. `Distinct` and `Max Training-ITI wc` on the `W2` row are shared by construction with the cloned `W1_active_wc` trained arm (test-trial pre-commit `wc` was not logged). All `±` values denote across-seed SD (`ddof = 1`)."
    )
    lines.append("")
    lines.append("| Condition / Arm (`341–360`, `n = 20`) | Distinct (Trained) | `X1,X2` Capture | Distractor+25tu Joint (`Mean ± SD`) | Hub Exit Rate | Acc Given Exit (`Mean ± SD`) | Silent 50tu Joint (`Mean ± SD`) | `wc` at Rel (Dist / Sil50) | Max Train-ITI `wc` |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    lines.append(
        f"| `W1_passive_carry` (`wc_mode=0`) | `{s_pas['n_distinct_homes']}/{len(rows)}` | `{fmt_pct(s_pas['distractor_delay']['distractor_capture_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_pas['distractor_delay']['joint_acc']['mean'])} ± {fmt_pct(s_pas['distractor_delay']['joint_acc']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_pas['distractor_delay']['hub_exit_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_pas['distractor_delay']['acc_given_exit']['mean'])} ± {fmt_pct(s_pas['distractor_delay']['acc_given_exit']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_pas['silent_delay_50tu']['joint_acc']['mean'])} ± {fmt_pct(s_pas['silent_delay_50tu']['joint_acc']['sd_ddof1'])}` | "
        f"`{s_pas['distractor_delay']['mean_wc_at_release']['mean']:.3f}` / `{s_pas['silent_delay_50tu']['mean_wc_at_release']['mean']:.3f}` | `{s_pas['max_wc_after_iti_max']:.4f}` |"
    )
    lines.append(
        f"| `W1_active_wc` (`wc_mode=1`, Intact) | `{s_act['n_distinct_homes']}/{len(rows)}` | `{fmt_pct(s_act['distractor_delay']['distractor_capture_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_act['distractor_delay']['joint_acc']['mean'])} ± {fmt_pct(s_act['distractor_delay']['joint_acc']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_act['distractor_delay']['hub_exit_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_act['distractor_delay']['acc_given_exit']['mean'])} ± {fmt_pct(s_act['distractor_delay']['acc_given_exit']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_act['silent_delay_50tu']['joint_acc']['mean'])} ± {fmt_pct(s_act['silent_delay_50tu']['joint_acc']['sd_ddof1'])}` | "
        f"`{s_act['distractor_delay']['mean_wc_at_release']['mean']:.3f}` / `{s_act['silent_delay_50tu']['mean_wc_at_release']['mean']:.3f}` | `{s_act['max_wc_after_iti_max']:.4f}` |"
    )
    lines.append(
        f"| `W2_active_wc` (Mid-Delay `wc=0` Ablation) | `{s_act['n_distinct_homes']}/{len(rows)}` (shared) | `{fmt_pct(w2_abl_dcap_stats['mean'], 1)}` | "
        f"`{fmt_pct(s_act['distractor_delay_mid_ablation']['joint_acc']['mean'])} ± {fmt_pct(s_act['distractor_delay_mid_ablation']['joint_acc']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_act['distractor_delay_mid_ablation']['hub_exit_rate']['mean'], 1)}` | "
        f"`{fmt_pct(s_act['distractor_delay_mid_ablation']['acc_given_exit']['mean'])} ± {fmt_pct(s_act['distractor_delay_mid_ablation']['acc_given_exit']['sd_ddof1'])}` | "
        f"`{fmt_pct(s_act['silent_delay_50tu_mid_ablation']['joint_acc']['mean'])} ± {fmt_pct(s_act['silent_delay_50tu_mid_ablation']['joint_acc']['sd_ddof1'])}` | "
        f"`{s_act['distractor_delay_mid_ablation']['mean_wc_at_release']['mean']:.3f}` / `{s_act['silent_delay_50tu_mid_ablation']['mean_wc_at_release']['mean']:.3f}` | `{s_act['max_wc_after_iti_max']:.4f}` (shared) |"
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
        f"**Mechanism & qualifications (`R3`, `R4`, `R7`, `N2`, `N4`):** `refrac_mode = 6` adds a purely intrinsic UP-state flux-discharge term `-refrac_flux_gain * max(0, Φ(t) - Φ_0) * (1 - v_down) * u` to `d405`'s FHN switch (`refrac_mode = 5`), where `Φ(t) = Σ_m |p_m(t) - p_ema_m(t)|` (`τ_flux = {m6_cfg['refrac_flux_tau']} tu`, `Φ_0 = {m6_cfg['refrac_flux_thresh']}`, `g_flux = {m6_cfg['refrac_flux_gain']}`) and the UP-state factor `(1 - v_down)` with `v_down = clamp(v, 0, 1)` is a linear ramp (`0.5` at `v = 0.5`, vanishing at `v ≥ 1.0`, DOWN fixed point `v* ≈ 1.08`). Discharge occurs **in bursts at hops**: mean `T4` rollout flux is `{s_m6['t4_80tu_mean_flux']['mean']:.2f}` (below `Φ_0 = {m6_cfg['refrac_flux_thresh']}`), while hop peaks reach `{s_m6['t4_80tu_max_flux']['mean']:.2f}`, discharging `u` at transitions so `M6` stays `≥ 60 tu` on `{n_t4_rollouts_ge60}/{n_t4_rollouts_total}` rollouts and reaches the right-censored `80-tu` cap on all `5` rollouts for `{n_t4_seeds_at_80}/{len(rows)}` seeds (seed `{q349['seed']}` had `1/5` rollout quench early, implied `{q349['implied_single_quench_tu']:.1f} tu` if the other `4/5` reached `80.0 tu`, strictly in `[{q349['implied_single_quench_tu']:.1f}, 60.0) tu`, `max_rRoll = {q349['max_rRoll']:.2f}`). Note that `W3_C3b_unforced` has no homeostat and therefore also remains lit to `{s_c3b['t4_80tu_last_lit_tu']['mean']:.2f} ± {s_c3b['t4_80tu_last_lit_tu']['sd_ddof1']:.2f} tu` on `T4` (`{s_c3b['t4_80tu_coherent_reg_hops']['mean']:.2f}` register hops), but fails ITI clearing (`D→A = {s_c3b['t2_cross_ep_D_to_A_norm']['mean']:.4f}`, `T2 J12 = {fmt_pct(s_c3b['t2_joint_exact_12tu']['mean'])}`); `M6` is the only arm achieving both sustained `T4` free-roll and `T2` ITI clearing. **Confound & credit disclosure:** inferred from protocol step counts, `W1` training-ITI stalls fall in the closed-gate half and `T2` sits near the gate-opening boundary while `T4` rollouts are entirely gate-open (direct gate-open stall quenching is untested and supported only indirectly via `W1` alternating trials); moreover, `T2` `D→A = 0` and `J12` are inherited from `d405`'s `refrac_mode = 5` (`M6 − M5` `T2 J12 = {fmt_pp(m6_vs_m5_t2_j12['mean'])}` on `{n_m6_m5_j12_equal}/{len(rows)}` seeds), so tests 4–5 measure preservation of `d405`'s clearing. **Seed `{t2_col['seed']}` disclosure:** cues `{t2_col_c1}` and `{t2_col_c2}` collided onto register `{t2_col_reg}` across all `3` `W3` arms (verified arm-by-arm; `T2` distinct `{s_m6['n_t2_distinct_homes']}/{len(rows)}`, `T4` distinct `{s_m6['n_t4_distinct_homes']}/{len(rows)}`), causing `J12 = {fmt_pct(t2_col['m6_j12'], 0)}` despite `D→A = {t2_col['m6_da']:.1f}`. All `±` values denote across-seed SD (`ddof = 1`)."
    )
    lines.append("")
    lines.append("| Arm (`341–360`, `n = 20`, live ITI `seq_scale=26`) | Distinct (`T2 / T4`) | `T2` ITI Lit / Last-Lit (`tu`) | `T2` ITI Flux | `T2` Cross-Ep `D→A` (`== 0`) | `T2 J12` (`Mean ± SD`) | `T4 80-tu` Last-Lit (`tu`, `Mean ± SD`, cap `80`) | `T4 ≥ 60 tu` | `T4` Coherent Reg / Mouth Hops | `T4` Roll Flux (Mean / Peak) | `T4` Max `rRoll` |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for arm_lbl, s in [
        ("`W3_C3b_unforced` (`mode=0`)", s_c3b),
        ("`W3_M5_static_fhn` (`mode=5`)", s_m5),
        ("`W3_M6_flux_fhn` (`mode=6`)", s_m6),
    ]:
        lines.append(
            f"| {arm_lbl} | `{s['n_t2_distinct_homes']}/{len(rows)}` / `{s['n_t4_distinct_homes']}/{len(rows)}` | "
            f"`{fmt_pct(s['t2_mean_iti_lit_frac']['mean'], 1)}` / `{s['t2_mean_iti_last_lit_tu']['mean']:.1f}` | "
            f"`{s['t2_mean_iti_flux']['mean']:.2f}` | "
            f"`{s['t2_cross_ep_D_to_A_norm']['mean']:.4f}` (`{s['t2_D_to_A_exact_zero_count']}/{len(rows)}`) | "
            f"`{fmt_pct(s['t2_joint_exact_12tu']['mean'])} ± {fmt_pct(s['t2_joint_exact_12tu']['sd_ddof1'])}` | "
            f"`{s['t4_80tu_last_lit_tu']['mean']:.2f} ± {s['t4_80tu_last_lit_tu']['sd_ddof1']:.2f}` | "
            f"`{fmt_pct(s['t4_80tu_ge_60tu_rate']['mean'], 1)}` | "
            f"`{s['t4_80tu_coherent_reg_hops']['mean']:.2f}` / `{s['t4_80tu_coherent_mouth_hops']['mean']:.2f}` | "
            f"`{s['t4_80tu_mean_flux']['mean']:.2f}` / `{s['t4_80tu_max_flux']['mean']:.2f}` | `{s['t4_80tu_max_refrac_inh_max']:.2f}` |"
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
    lines.append(
        "**Exact coverage & separation (`R6`):** `max rEP = 0.0` covers every training EP window across all `20` seeds; `max EP Grad Rel Err = 0.0` compares active vs frozen `refrac+wc` on one end-of-training snapshot per arm (the `wc` half holds by construction since `g_roll = 0` during EP). `max e2e |ΔC|` tests `W_seq/W_ctx` isolation under live-ITI `seq_scale = 26.0` (the `0.0` value on `W1_active_wc` is consistent with the body quenching before the gate opens during shorter `3`-cue training ITIs, whereas the small nonzero `T2`/`T4` values are the informative live-ITI bounds). Hermiticity is measured on `W1` and `T2` (`T4` not measured). Rail hits are summed over all readout-rollout windows across every condition (including delay sweep and ablations); teleports cover all training and evaluation trajectories (home-probe clones use `continuous_clock = False` by design)."
    )
    lines.append("")
    lines.append("| Audited Arm (`341–360`, `n = 20`) | `max rEP` | `max Gate (Enc/EP)` | `max EP Grad Rel Err` | `max e2e \|ΔC\|` (live ITI) | `max Herm Err` | `max rRoll` | All-Cond Teleports | Readout Rail Hits |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    lines.append(
        f"| `W1_active_wc` (`mode=6, wc=1`) | `{fmt_sci(w4_check['W1_active_wc_max_refrac_inh_during_ep'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_gate_during_encode_ep'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_ep_grad_rel_err'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_e2e_dC'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_herm_err'])}` | "
        f"`{fmt_sci(w4_check['W1_active_wc_max_roll_refrac_inh'])}` | `{w4_check['W1_active_wc_all_cond_teleports']}` | `{w4_check['W1_active_wc_all_cond_rail_hits']}` |"
    )
    lines.append(
        f"| `W3_M6_flux_fhn` (`T2`, `mode=6`) | `{fmt_sci(w4_check['W3_M6_t2_max_refrac_inh_during_ep'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_gate_during_encode_ep'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_ep_grad_rel_err'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_e2e_dC'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_herm_err'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t2_max_roll_refrac_inh'])}` | `{w4_check['W3_M6_t2_teleports']}` | `{w4_check['W3_M6_t2_rail_hits']}` |"
    )
    lines.append(
        f"| `W3_M6_flux_fhn` (`T4`, `mode=6`) | `{fmt_sci(w4_check['W3_M6_t4_max_refrac_inh_during_ep'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t4_max_gate_during_encode_ep'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t4_max_ep_grad_rel_err'])}` | "
        f"`{fmt_sci(w4_check['W3_M6_t4_max_e2e_dC'])}` | "
        f"`Not measured` | `{s_m6['t4_80tu_max_refrac_inh_max']:.2f}` (80-tu; seed `{q349['seed']}`) | `{w4_check['W3_M6_t4_teleports']}` | `{w4_check['W3_M6_t4_rail_hits']}` |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 5: Complete Per-Seed Breakdown (R11: ALL 11 preregistered tests hand-recomputable!)
    lines.append("## 5. Per-Seed Fresh Breakdown (`341–360`, All `20` Seeds — All `11` Preregistered Tests Recomputable)")
    lines.append("")
    lines.append("| Seed | `W1` Dist (`Pas / Act`) | `W1` Sil50 (`Pas / Act`) | `W1` Sw30/50 (`Pas / Act`) | `W2` Abl Dist (`Joint`, `Int/Abl Acc given Exit`) | `W2` Abl Sil50 | `W3 T4 80-tu` (`M5 / M6 tu`) | `W3 T4` Reg Hops (`M5 / M6`) | `W3 T4` Mouth Hops (`M5 / M6`) | `W3 T2 D→A` (`C3b / M6`) | `W3 T2 J12` (`C3b / M6`) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        wp = r["w1_w2"]["W1_passive_carry"]
        wa = r["w1_w2"]["W1_active_wc"]
        ab = wa["distractor_delay_mid_ablation"]
        sab = wa["silent_delay_50tu_mid_ablation"]
        c3 = r["w3"]["W3_C3b_unforced"]
        m5 = r["w3"]["W3_M5_static_fhn"]
        m6 = r["w3"]["W3_M6_flux_fhn"]
        lines.append(
            f"| `{r['seed']}` | "
            f"`{wp['distractor_delay']['joint_acc']*100:.1f}% / {wa['distractor_delay']['joint_acc']*100:.1f}%` | "
            f"`{wp['silent_delay_50tu']['joint_acc']*100:.1f}% / {wa['silent_delay_50tu']['joint_acc']*100:.1f}%` | "
            f"`{wp['sweep_30_50_mean_joint']*100:.1f}% / {wa['sweep_30_50_mean_joint']*100:.1f}%` | "
            f"`{ab['joint_acc']*100:.1f}%`, `{wa['distractor_delay']['acc_given_exit']*100:.1f}%/{ab['acc_given_exit']*100:.1f}%` | "
            f"`{sab['joint_acc']*100:.1f}%` | "
            f"`{m5['t4_80tu_last_lit_tu']:.1f} / {m6['t4_80tu_last_lit_tu']:.1f}` | "
            f"`{m5['t4_80tu_coherent_reg_hops']:.1f} / {m6['t4_80tu_coherent_reg_hops']:.1f}` | "
            f"`{m5['t4_80tu_coherent_mouth_hops']:.1f} / {m6['t4_80tu_coherent_mouth_hops']:.1f}` | "
            f"`{c3['t2_cross_ep_D_to_A_norm']:.3f} / {m6['t2_cross_ep_D_to_A_norm']:.3f}` | "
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
        "determinism_s341_clean_cache.json",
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

    if emit_only:
        sys.stdout.write(md_text)
        return

    report_path = OUT_DIR / "REPORT.md"
    report_path.write_text(md_text)
    report_sha = sha256_file(report_path)
    artifact_hashes["REPORT.md"] = report_sha

    # Verify python3 -O produces byte-identical REPORT.md in an isolated subprocess & record digest!
    pyO_proc = subprocess.run(
        [sys.executable, "-O", str(OUT_DIR / "generate_report.py"), "--emit-report-stdout"],
        capture_output=True, text=True, check=True,
    )
    pyO_report_sha = hashlib.sha256(pyO_proc.stdout.encode("utf-8")).hexdigest()
    _require(pyO_report_sha == report_sha, f"python3 -O REPORT.md SHA mismatch: {pyO_report_sha} != {report_sha}")

    manifest = {
        "study_id": "d410_working_context_freeroll",
        "version": "wave6_track6b_wseq_v2_4",
        "generator_optimize_flag": int(sys.flags.optimize),
        "generator_py_vs_pyO_report_sha256": {
            "python3_report_sha256": report_sha,
            "python3_O_report_sha256": pyO_report_sha,
            "byte_identical": (report_sha == pyO_report_sha),
        },
        "zero_bare_asserts": assert_check,
        "prereg_lock_sha256": lock_sha,
        "r1_comprehensive_seed_freshness": r1_info,
        "p2_import_verification": {
            "n_verified_modules": p2_info["n_verified_modules"],
            "n_core_git_files_checked": p2_info["n_core_git_files_checked"],
            "lock_vs_run_vs_live_equal": p2_info["lock_vs_run_vs_live_equal"],
            "all_lm_core_from_frontier": p2_info["all_lm_core_from_frontier"],
            "frontier_head": p2_info["frontier_head"],
            "git_status_v1_organism_core": p2_info["git_status_v1_organism_core"],
        },
        "r12_d405_defaults_verification": r12_info,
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
            "seed_341_clean_numba_cache_match": True,
        },
        "s1_statistics_verification": {
            "n_tests_verified_dp_and_bruteforce_2m": len(indep_tests),
            "n_tie_free_scipy_wilcoxon_verified": n_scipy_wilc_checked,
            "n_scipy_binomtest_verified": len(indep_tests),
            "total_opposed_seeds": total_opposed_seeds,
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
        "r1_comprehensive_seed_freshness": r1_info,
        "r12_d405_defaults_verification": r12_info,
        "independent_paired_tests": indep_tests,
        "independent_holm_families": indep_holm_fams,
        "w4_invariants_verified": w4_check,
        "edge_cases": {
            "w1_collisions": w1_collisions,
            "t2_collisions": t2_collisions,
            "m6_t4_quench_rows": m6_t4_quench_rows,
            "m6_minus_m5_t2_j12": m6_vs_m5_t2_j12,
            "w2_abl_distractor_capture": w2_abl_dcap_stats,
            "w2_abl_min_max_exits": [w2_abl_min_exits, w2_abl_max_exits],
        },
    }
    (OUT_DIR / "audit_crosscheck_extract.json").write_text(json.dumps(crosscheck, indent=2) + "\n")
    print(
        f"REPORT GENERATED & VERIFIED (optimize={sys.flags.optimize}, py==pyO={report_sha == pyO_report_sha}): "
        f"{len(indep_tests)} tests, R1 clean (0 W_seq/dev/d406-d411 overlap), R12 d405 match, "
        f"W4 PASS 20/20 (0 all-cond rail hits / teleports), 3x seed-341 det MATCH=YES -> {report_path}",
        flush=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-report-stdout", action="store_true")
    args = parser.parse_args()
    build_verified_report(emit_only=args.emit_report_stdout)


if __name__ == "__main__":
    main()
