"""
Deterministic Report Generator, Independent Statistical Cross-Checker, Table Linter &
Manifest Writer for Track E v2.2 (`wseq_continuous_clock` / `d399_wseq_v22_falsifiers`).

Implements all Opus 5.5 Round-1 & Round-2 repairs (no simulation reruns; all 10 locked
code/data/lock/dev files remain 100% byte-identical):
1. Genuinely independent verification: imports ZERO statistical functions from `run_v2_2.py`.
   Independently recomputes all 35 preregistered paired tests (+ 2 secondary = 37) from raw
   per-seed vectors in `results_fresh.json` (standalone exact Wilcoxon DP, `scipy.stats.binomtest`,
   `scipy.stats.wilcoxon(method='exact')` when untied and nonzero, `scipy.stats.t.ppf`, standalone
   Holm-Bonferroni), verifies shard_0 + shard_1 bit-for-bit against `results_fresh.json`, and
   recomputes S10 distinct/retry totals from per-seed data.
2. Guarded narrative phrases: every fixed qualitative phrase in `REPORT.md` is guarded by an
   explicit `assert` on the verified data before writing.
3. Provenance P1 (structured scan of 9 JSON files / 5 unique + plain-text integer scan for
   301-320 across prior study directories) and P2 (subprocess runtime inspection of actual
   loaded non-stdlib/non-site modules, byte-identity check against `foundation-organism`,
   `git log --since=2026-11-26T04:09Z`, and Python/numpy/scipy/numba versions).
4. Strict markdown table linter (0 errors required) and byte-identical determinism across runs.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import numba
import numpy as np
import scipy
from scipy.stats import binomtest, t as student_t, wilcoxon as scipy_wilcoxon

OUT_DIR = Path("/Users/parzival/workspace/foundation-scratch/wseq_continuous_clock")
UPSTREAM_REPO = Path("/Users/parzival/workspace/foundation-lean-integrate2")
UPSTREAM_ORG_DIR = UPSTREAM_REPO / "experiments/lm_core/organism"
SIBLING_ORG_DIR = Path("/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism")
PRIOR_STUDY_DIRS = [
    UPSTREAM_ORG_DIR / "studies/d394_directed_seq_v2_1",
    Path("/Users/parzival/workspace/foundation-scratch/directed_seq_v2_1"),
    Path("/Users/parzival/workspace/foundation-scratch/directed_seq_v2"),
]

DETERMINISM_COMMAND_RECONSTRUCTED = (
    "OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1 "
    "PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/Users/parzival/workspace/foundation-scratch/"
    "wseq_continuous_clock/.numba_cache python3 -c "
    "\"import json; from seq_organism_v2_2 import SeqConfigV22; from run_v2_2 import run_seed_all; "
    "s0=json.loads(open('results_fresh_shard_0_of_2.json').read())['per_seed_records'][0]; "
    "re=run_seed_all(301, SeqConfigV22()); "
    "s0.pop('seed_runtime_seconds'); re.pop('seed_runtime_seconds'); "
    "assert json.dumps(s0, sort_keys=True)==json.dumps(re, sort_keys=True)\""
)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# -------------------------------------------------------------------------------------------------
# GENUINELY INDEPENDENT STATISTICAL IMPLEMENTATIONS (NO IMPORTS FROM run_v2_2.py)
# -------------------------------------------------------------------------------------------------
def indep_seed_stats(vals: list[float]) -> dict:
    arr = np.asarray(vals, dtype=np.float64)
    n = int(arr.size)
    if n == 0:
        return {"n_seeds": 0, "mean": 0.0, "sd_ddof1": 0.0, "ci95_half": 0.0, "ci95_low": 0.0, "ci95_high": 0.0, "median": 0.0, "min": 0.0, "max": 0.0}
    mean = float(arr.mean())
    sd = float(arr.std(ddof=1)) if n > 1 else 0.0
    ci_half = float(student_t.ppf(0.975, df=n - 1) * sd / math.sqrt(n)) if n > 1 else 0.0
    return {
        "n_seeds": n,
        "mean": round(mean, 6),
        "sd_ddof1": round(sd, 6),
        "ci95_half": round(ci_half, 6),
        "ci95_low": round(mean - ci_half, 6),
        "ci95_high": round(mean + ci_half, 6),
        "median": round(float(np.median(arr)), 6),
        "min": round(float(arr.min()), 6),
        "max": round(float(arr.max()), 6),
    }


def indep_exact_wilcoxon_p(diffs: np.ndarray) -> tuple[float, float | None]:
    """Standalone exact two-sided Wilcoxon signed-rank p-value (zero diffs dropped, average ranks for ties).
    Returns (p_dp, p_scipy) where p_scipy is None whenever m == 0 (scipy did not run) or ties exist.
    """
    nz = [float(x) for x in diffs if abs(float(x)) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0, None
    indexed = sorted(enumerate(nz), key=lambda kv: abs(kv[1]))
    ranks2 = [0] * m
    has_ties = False
    i = 0
    while i < m:
        j = i
        while j + 1 < m and abs(abs(indexed[j + 1][1]) - abs(indexed[i][1])) <= 1e-12:
            j += 1
        if j > i:
            has_ties = True
        avg2 = (i + j) + 2
        for k in range(i, j + 1):
            ranks2[indexed[k][0]] = avg2
        i = j + 1

    total2 = sum(ranks2)
    w_pos2 = sum(ranks2[k] for k in range(m) if nz[k] > 0.0)
    obs_dev = abs(2 * w_pos2 - total2)

    dist: dict[int, int] = {0: 1}
    for r2 in ranks2:
        nxt = dict(dist)
        for s, c in dist.items():
            nxt[s + r2] = nxt.get(s + r2, 0) + c
        dist = nxt

    extreme = sum(c for s, c in dist.items() if abs(2 * s - total2) >= obs_dev)
    p_dp = extreme / float(1 << m)

    p_scipy = None
    if not has_ties:
        p_scipy = float(scipy_wilcoxon(nz, zero_method="wilcox", alternative="two-sided", method="exact").pvalue)
        assert abs(p_dp - p_scipy) < 1e-12, f"Standalone DP ({p_dp}) != scipy exact ({p_scipy})"
    return p_dp, p_scipy


def indep_paired_test(a: list[float], b: list[float]) -> dict:
    da = np.asarray(a, dtype=np.float64) - np.asarray(b, dtype=np.float64)
    wins = int(np.sum(da > 1e-12))
    losses = int(np.sum(da < -1e-12))
    ties = int(da.size - wins - losses)
    n_eff = wins + losses
    sign_p = 1.0 if n_eff == 0 else float(binomtest(max(wins, losses), n_eff, p=0.5, alternative="two-sided").pvalue)
    wilc_p, wilc_scipy = indep_exact_wilcoxon_p(da)
    st = indep_seed_stats(da.tolist())
    return {
        "n_seeds": int(da.size),
        "mean_diff": st["mean"],
        "sd_diff_ddof1": st["sd_ddof1"],
        "ci95_diff_half": st["ci95_half"],
        "ci95_diff_low": st["ci95_low"],
        "ci95_diff_high": st["ci95_high"],
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "exact_wilcoxon_p_two_sided": round(wilc_p, 8),
        "scipy_exact_wilcoxon_if_untied": None if wilc_scipy is None else round(wilc_scipy, 8),
        "exact_sign_p_two_sided": round(sign_p, 8),
    }


def indep_holm(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict]:
    ordered = sorted(p_map.items(), key=lambda kv: (kv[1], kv[0]))
    m = len(ordered)
    out = {}
    prev_adj = 0.0
    still_sig = True
    for idx, (k, p) in enumerate(ordered):
        mult = m - idx
        adj = max(prev_adj, min(1.0, p * mult))
        prev_adj = adj
        thr = alpha / mult
        sig = still_sig and (p <= thr)
        if not sig:
            still_sig = False
        out[k] = {
            "raw_p": round(p, 8),
            "holm_adj_p": round(adj, 8),
            "step_rank": idx + 1,
            "step_alpha_thresh": round(thr, 8),
            "significant_at_0_05": sig,
        }
    return out


# -------------------------------------------------------------------------------------------------
# PROVENANCE CHECKS P1 (STRUCTURED + PLAIN-TEXT SCAN) & P2 (ACTUAL LOADED MODULES)
# -------------------------------------------------------------------------------------------------
def run_p1_seed_freshness_check(target_seeds: list[int]) -> dict:
    target_set = set(target_seeds)
    scanned_files = []
    any_overlap = False

    def extract_seed_lists(obj, path=""):
        found = []
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k == "seeds" and isinstance(v, list) and all(isinstance(x, int) for x in v):
                    found.append({"json_path": f"{path}.{k}", "seeds": v})
                else:
                    found.extend(extract_seed_lists(v, f"{path}.{k}"))
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                if isinstance(item, dict) and "seed" in item and isinstance(item["seed"], int):
                    continue
                if idx < 10:
                    found.extend(extract_seed_lists(item, f"{path}[{idx}]"))
            per_s = sorted({item["seed"] for item in obj if isinstance(item, dict) and isinstance(item.get("seed"), int)})
            if per_s:
                found.append({"json_path": f"{path}[*].seed", "seeds": per_s})
        return found

    for d in PRIOR_STUDY_DIRS:
        if not d.exists():
            continue
        for jp in sorted(d.glob("*.json")):
            if jp.name in ("AUDIT_MANIFEST.json",):
                continue
            try:
                data = json.loads(jp.read_text())
            except Exception:
                continue
            lists = extract_seed_lists(data)
            all_seen = sorted({s for entry in lists for s in entry["seeds"]})
            overlap = sorted(target_set.intersection(all_seen))
            if overlap:
                any_overlap = True
            scanned_files.append({
                "path": str(jp),
                "sha256": sha256_file(jp),
                "unique_evaluated_seeds": all_seen,
                "overlap_with_301_320": overlap,
            })

    unique_json_count = len({f["sha256"] for f in scanned_files})

    # Plain-text non-float integer scan for 301-320 across prior study dirs (.json, .py, .md)
    int_pat = re.compile(r"(?<![.\d])(?:30[1-9]|31[0-9]|320)(?![.\d])")
    plaintext_json_hits = []
    plaintext_prose_code_hits = []
    for d in PRIOR_STUDY_DIRS:
        if not d.exists():
            continue
        for fp in sorted(d.rglob("*")):
            if not fp.is_file() or fp.suffix not in (".json", ".py", ".md") or ".numba_cache" in str(fp):
                continue
            txt = fp.read_text(errors="ignore")
            hits = []
            for ln_no, line in enumerate(txt.splitlines(), 1):
                if int_pat.search(line):
                    hits.append({"line": ln_no, "text": line.strip()[:140]})
            if hits:
                entry = {"path": str(fp), "hit_count": len(hits), "samples": hits[:3]}
                if fp.suffix == ".json":
                    plaintext_json_hits.append(entry)
                else:
                    plaintext_prose_code_hits.append(entry)

    all_prior_seeds = sorted({s for f in scanned_files for s in f["unique_evaluated_seeds"]})
    return {
        "target_fresh_seeds": target_seeds,
        "prior_study_dirs_scanned": [str(d) for d in PRIOR_STUDY_DIRS if d.exists()],
        "files_scanned_count": len(scanned_files),
        "unique_files_scanned_count": unique_json_count,
        "all_evaluated_seeds_found": all_prior_seeds,
        "any_overlap_with_301_320": any_overlap,
        "plaintext_nonfloat_integer_json_hits_count": len(plaintext_json_hits),
        "plaintext_nonfloat_integer_json_hits": plaintext_json_hits,
        "plaintext_prose_code_hits_count": len(plaintext_prose_code_hits),
        "plaintext_prose_code_hits": plaintext_prose_code_hits,
        "verified_no_structured_or_json_plaintext_overlap": (
            len(scanned_files) > 0 and not any_overlap and len(plaintext_json_hits) == 0
        ),
        "scanned_files": scanned_files,
    }


def run_p2_dependency_provenance(fresh_doc: dict, lock: dict) -> dict:
    head = subprocess.run(["git", "-C", str(UPSTREAM_REPO), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    since_iso = lock["locked_at_utc"]
    git_log_since_lock = subprocess.run(
        ["git", "-C", str(UPSTREAM_REPO), "log", f"--since={since_iso}", "--oneline", "--", "experiments/lm_core/organism"],
        capture_output=True, text=True,
    ).stdout.strip()

    # Subprocess in OUT_DIR using run's environment: import seq_organism_v2_2 and run_v2_2,
    # enumerate EVERY loaded module whose __file__ is outside stdlib and site-packages, and hash it.
    probe_code = """
import hashlib, json, sys, sysconfig
from pathlib import Path
import seq_organism_v2_2
import run_v2_2
stdlib_paths = {Path(sysconfig.get_paths()[k]).resolve() for k in ("stdlib", "platstdlib") if k in sysconfig.get_paths()}
site_paths = {Path(sysconfig.get_paths()[k]).resolve() for k in ("purelib", "platlib") if k in sysconfig.get_paths()}
def is_ext(p):
    rp = p.resolve()
    for base in stdlib_paths | site_paths:
        try:
            rp.relative_to(base)
            return False
        except ValueError:
            pass
    s = str(rp)
    if "site-packages" in s or "dist-packages" in s or "/.pyenv/versions/" in s:
        return False
    return True
out = []
for name, mod in sorted(sys.modules.items()):
    f = getattr(mod, "__file__", None)
    if not f:
        continue
    p = Path(f)
    if p.exists() and is_ext(p):
        out.append({"module": name, "path": str(p.resolve()), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()})
print(json.dumps(out))
"""
    env = dict(os.environ)
    env.update({
        "OMP_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
        "NUMBA_NUM_THREADS": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "NUMBA_CACHE_DIR": str(OUT_DIR / ".numba_cache"),
    })
    proc = subprocess.run(
        [sys.executable, "-c", probe_code],
        cwd=str(OUT_DIR),
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    loaded_modules = json.loads(proc.stdout.strip())

    # Check byte-identity against foundation-organism copies for every loaded lm_core/organism module
    sibling_comparison = {}
    for entry in loaded_modules:
        p = Path(entry["path"])
        try:
            rel = p.relative_to(UPSTREAM_ORG_DIR)
        except ValueError:
            continue
        sib = SIBLING_ORG_DIR / rel
        if sib.exists():
            sh = sha256_file(sib)
            sibling_comparison[str(rel)] = {
                "integrate2_sha256": entry["sha256"],
                "foundation_organism_sha256": sh,
                "byte_identical": (entry["sha256"] == sh),
            }
        else:
            sibling_comparison[str(rel)] = {"integrate2_sha256": entry["sha256"], "foundation_organism_sha256": None, "byte_identical": False}

    # Verify all loaded lm_core modules come exclusively from UPSTREAM_REPO (none from foundation-organism)
    lm_core_loaded = [e for e in loaded_modules if e["module"].startswith("lm_core")]
    all_from_integrate2 = all(e["path"].startswith(str(UPSTREAM_REPO)) for e in lm_core_loaded)
    all_sibling_identical = all(v["byte_identical"] for v in sibling_comparison.values()) and len(sibling_comparison) > 0

    live_scoped = {}
    for k, (repo_p, sub) in {
        "foundation_lean_integrate2_organism": (UPSTREAM_REPO, "experiments/lm_core/organism"),
        "foundation_organism": (Path("/Users/parzival/workspace/foundation-organism"), "experiments/lm_core/organism"),
        "wayfaring_coherence_lattice": (Path("/Users/parzival/workspace/oneirocom/project89/wayfaring"), "06_intelligence/coherence_lattice/foundation"),
    }.items():
        if repo_p.exists():
            pr = subprocess.run(["git", "-C", str(repo_p), "status", "--short", "--", sub], capture_output=True, text=True)
            live_scoped[k] = {"path": str(repo_p), "scope": sub, "returncode": pr.returncode, "git_status_short": pr.stdout.strip()}

    runtime_f2 = fresh_doc.get("readonly_repo_git_status", {}).get("foundation_lean_integrate2", {})
    runtime_org = fresh_doc.get("readonly_repo_git_status", {}).get("foundation_organism", {})
    return {
        "upstream_repo": str(UPSTREAM_REPO),
        "upstream_head_commit_at_report_time": head,
        "git_log_since_lock_on_organism": git_log_since_lock,
        "environment_versions": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "numba": numba.__version__,
        },
        "actual_loaded_non_stdlib_modules": loaded_modules,
        "all_loaded_lm_core_from_integrate2": all_from_integrate2,
        "foundation_organism_byte_identity": sibling_comparison,
        "all_loaded_organism_modules_byte_identical_to_foundation_organism": all_sibling_identical,
        "runtime_git_status_foundation_lean_integrate2": runtime_f2.get("git_status_short", ""),
        "runtime_git_status_foundation_organism": runtime_org.get("git_status_short", ""),
        "live_scoped_git_status_at_report_time": live_scoped,
        "honest_note": (
            "Loaded module paths, hashes, upstream HEAD, git log since lock (empty), and dev-script hashes were "
            "recorded at report time rather than at lock/run time. All loaded lm_core modules resolve strictly to "
            "foundation-lean-integrate2 and are byte-identical to foundation-organism; the run-time git status in "
            "results_fresh.json showed uncommitted Lean files strictly outside experiments/lm_core/organism/, and "
            "the independent bit-exact seed-301 rerun plus empty git log since lock confirm dependency stability."
        ),
    }


# -------------------------------------------------------------------------------------------------
# FULL INDEPENDENT VERIFICATION: SHARDS + 37 PAIRED TESTS + SUMMARIES + S10 TOTALS
# -------------------------------------------------------------------------------------------------
def verify_all_independent(lock: dict, dev_doc: dict, fresh_doc: dict, det_doc: dict, p1: dict, p2: dict) -> dict:
    checks = 0

    def chk(cond: bool, msg: str):
        nonlocal checks
        if not cond:
            raise AssertionError(f"INDEPENDENT VERIFICATION FAILED: {msg}")
        checks += 1

    # 1. Hashes, provenance, and lock consistency
    disk_hashes = {}
    for fname in ("seq_organism_v2_2.py", "run_v2_2.py"):
        h = sha256_file(OUT_DIR / fname)
        disk_hashes[fname] = h
        chk(lock["frozen_code_sha256"][fname] == h, f"{fname} disk hash != PREREG_LOCK")
        chk(fresh_doc["code_sha256"][fname] == h, f"{fname} fresh hash != disk")
        chk(dev_doc["code_sha256"][fname] == h, f"{fname} dev hash != disk")

    lock_hash = sha256_file(OUT_DIR / "PREREG_LOCK.json")
    chk(fresh_doc["prereg_lock_sha256"] == lock_hash, "results_fresh prereg_lock_sha256 != PREREG_LOCK")
    chk(lock["dev_results_sha256_at_lock"] == sha256_file(OUT_DIR / "results_dev.json"), "dev hash mismatch")
    chk(p1["verified_no_structured_or_json_plaintext_overlap"] is True, "P1 seed freshness check failed")
    chk(p2["all_loaded_lm_core_from_integrate2"] is True, "P2 loaded lm_core not all from integrate2")
    chk(p2["all_loaded_organism_modules_byte_identical_to_foundation_organism"] is True, "P2 sibling mismatch")
    chk(p2["git_log_since_lock_on_organism"] == "", "P2 commits occurred on organism since lock")
    chk(det_doc["bit_exact_match"] is True, "determinism_check.json not True")
    chk(fresh_doc["config"]["bell_hold"] is False, "bell_hold must be False")
    chk(lock["frozen_config"] == fresh_doc["config"], "config != PREREG_LOCK")

    lock_mtime = (OUT_DIR / "PREREG_LOCK.json").stat().st_mtime
    chk(lock_mtime < (OUT_DIR / "results_fresh.json").stat().st_mtime, "lock mtime >= results_fresh")

    # 2. Full shard-merge bit-exact verification
    shard_records_by_seed = {}
    shard_block_checks = 0
    for k in (0, 1):
        sp = OUT_DIR / f"results_fresh_shard_{k}_of_2.json"
        chk(lock_mtime < sp.stat().st_mtime, f"lock mtime >= shard {k}")
        sd = json.loads(sp.read_text())
        for fname, h in disk_hashes.items():
            chk(sd["code_sha256"][fname] == h, f"shard {k} {fname} hash != disk")
        for rec in sd["per_seed_records"]:
            s = rec["seed"]
            chk(s not in shard_records_by_seed, f"duplicate seed {s} across shards")
            shard_records_by_seed[s] = rec

    fr = fresh_doc["results"]
    chk(sorted(shard_records_by_seed.keys()) == fr["seeds"], "shard seeds union != results_fresh seeds")
    block_key_map = [
        ("block0_ep", "block0_ep_invariance"),
        ("f1_t2", "f1_t2_chain"),
        ("f1_t3", "f1_t3_context_and_s9_nofat"),
        ("f1_t4", "f1_t4_cyclic"),
        ("f2_gamma", "f2_gamma_f_band_cliff"),
        ("f3_clock", "f3_continuous_clock"),
        ("f4_s2_s10", "f4_s2_and_s10"),
    ]
    for idx, s in enumerate(fr["seeds"]):
        srec = shard_records_by_seed[s]
        for skey, mkey in block_key_map:
            mrec = fr[mkey]["per_seed"][idx]
            chk(json.dumps(srec[skey], sort_keys=True) == json.dumps(mrec, sort_keys=True), f"shard vs merged mismatch seed={s} block={skey}")
            shard_block_checks += 1

    # 3. Independently recompute ALL 35 preregistered + 2 secondary paired tests from raw per_seed vectors
    t2p = fr["f1_t2_chain"]["per_seed"]
    t3p = fr["f1_t3_context_and_s9_nofat"]["per_seed"]
    t4p = fr["f1_t4_cyclic"]["per_seed"]
    f2p = fr["f2_gamma_f_band_cliff"]["per_seed"]
    f3p = fr["f3_continuous_clock"]["per_seed"]
    f4p = fr["f4_s2_and_s10"]["per_seed"]

    raw_pairs: dict[str, tuple[list[float], list[float]]] = {}
    for ctrl in ("scalar_real_naive", "sym_edge", "zero", "shuffled"):
        raw_pairs[f"F1_core::T2_7_5tu::directed_vs_{ctrl}"] = (
            [r["conditions"]["directed_complex"]["joint_exact_7_5tu"] for r in t2p],
            [r["conditions"][ctrl]["joint_exact_7_5tu"] for r in t2p],
        )
    for ctrl in ("scalar_real_naive_ctx", "ctx_off", "sym_both_edge", "zero", "shuffled"):
        raw_pairs[f"F1_core::T3_joint::directed_ctx_vs_{ctrl}"] = (
            [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3p],
            [r["conditions"][ctrl]["joint_exact_both"] for r in t3p],
        )
    for ctrl in ("scalar_real_naive_cycle", "sym_edge", "zero", "shuffled"):
        raw_pairs[f"F1_core::T4_2rev::directed_cycle_vs_{ctrl}"] = (
            [r["conditions"]["directed_cycle"]["joint_ge_2rev_rate"] for r in t4p],
            [r["conditions"][ctrl]["joint_ge_2rev_rate"] for r in t4p],
        )
    raw_pairs["F1_scalar_eq::T2_7_5tu::directed_vs_spp"] = (
        [r["conditions"]["directed_complex"]["joint_exact_7_5tu"] for r in t2p],
        [r["conditions"]["scalar_phase_preserving"]["joint_exact_7_5tu"] for r in t2p],
    )
    raw_pairs["F1_scalar_eq::T2_12tu::directed_vs_spp"] = (
        [r["conditions"]["directed_complex"]["joint_exact_12tu"] for r in t2p],
        [r["conditions"]["scalar_phase_preserving"]["joint_exact_12tu"] for r in t2p],
    )
    raw_pairs["F1_scalar_eq::T3_joint::directed_vs_spp"] = (
        [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3p],
        [r["conditions"]["scalar_phase_preserving_ctx"]["joint_exact_both"] for r in t3p],
    )
    raw_pairs["F1_scalar_eq::T4_2rev::directed_vs_spp"] = (
        [r["conditions"]["directed_cycle"]["joint_ge_2rev_rate"] for r in t4p],
        [r["conditions"]["scalar_phase_preserving_cycle"]["joint_ge_2rev_rate"] for r in t4p],
    )
    raw_pairs["F1_spp_vs_naive::T2_7_5tu::spp_vs_naive"] = (
        [r["conditions"]["scalar_phase_preserving"]["joint_exact_7_5tu"] for r in t2p],
        [r["conditions"]["scalar_real_naive"]["joint_exact_7_5tu"] for r in t2p],
    )
    raw_pairs["F1_spp_vs_naive::T3_joint::spp_vs_naive"] = (
        [r["conditions"]["scalar_phase_preserving_ctx"]["joint_exact_both"] for r in t3p],
        [r["conditions"]["scalar_real_naive_ctx"]["joint_exact_both"] for r in t3p],
    )
    raw_pairs["F1_spp_vs_naive::T4_2rev::spp_vs_naive"] = (
        [r["conditions"]["scalar_phase_preserving_cycle"]["joint_ge_2rev_rate"] for r in t4p],
        [r["conditions"]["scalar_real_naive_cycle"]["joint_ge_2rev_rate"] for r in t4p],
    )
    raw_pairs["F2_band::skip_AC::gf0.10_vs_gf0.13"] = (
        [r["by_gamma_f"]["0.10"]["skip_ac"] for r in f2p],
        [r["by_gamma_f"]["0.13"]["skip_ac"] for r in f2p],
    )
    raw_pairs["F2_band::skip_AC::gf0.11_vs_gf0.13"] = (
        [r["by_gamma_f"]["0.11"]["skip_ac"] for r in f2p],
        [r["by_gamma_f"]["0.13"]["skip_ac"] for r in f2p],
    )
    raw_pairs["F2_band::T2_7_5tu::gf0.13_vs_gf0.75"] = (
        [r["by_gamma_f"]["0.13"]["joint_exact_7_5tu"] for r in f2p],
        [r["by_gamma_f"]["0.75"]["joint_exact_7_5tu"] for r in f2p],
    )
    raw_pairs["F2_band::T3_joint::directed_ctx_vs_nofat_8"] = (
        [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3p],
        [r["conditions"]["directed_ctx_nofat_8"]["joint_exact_both"] for r in t3p],
    )
    raw_pairs["F2_band::T3_joint::directed_ctx_vs_nofat_26"] = (
        [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3p],
        [r["conditions"]["directed_ctx_nofat_26"]["joint_exact_both"] for r in t3p],
    )
    raw_pairs["F3_clock::e2e_dC::C2a_40tu_vs_C0"] = (
        [r["t2_conditions"]["C2a_cont_iti_suppressed_40tu"]["e2e_C_max_diff_vs_zero"] for r in f3p],
        [r["t2_conditions"]["C0_d394_scaffold"]["e2e_C_max_diff_vs_zero"] for r in f3p],
    )
    raw_pairs["F3_clock::e2e_dC::C2a_40tu_vs_C2b_200tu"] = (
        [r["t2_conditions"]["C2a_cont_iti_suppressed_40tu"]["e2e_C_max_diff_vs_zero"] for r in f3p],
        [r["t2_conditions"]["C2b_cont_iti_suppressed_200tu"]["e2e_C_max_diff_vs_zero"] for r in f3p],
    )
    raw_pairs["F3_clock::D_to_A::C3a_unf40_vs_C2a_sup40"] = (
        [r["t2_conditions"]["C3a_cont_iti_unforced_40tu"]["cross_ep_D_to_A_norm"] for r in f3p],
        [r["t2_conditions"]["C2a_cont_iti_suppressed_40tu"]["cross_ep_D_to_A_norm"] for r in f3p],
    )
    raw_pairs["F3_clock::D_to_A::C3b_unf200_vs_C2b_sup200"] = (
        [r["t2_conditions"]["C3b_cont_iti_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in f3p],
        [r["t2_conditions"]["C2b_cont_iti_suppressed_200tu"]["cross_ep_D_to_A_norm"] for r in f3p],
    )
    raw_pairs["F3_clock::D_to_A::C3b_unf200_vs_C4_trough200"] = (
        [r["t2_conditions"]["C3b_cont_iti_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in f3p],
        [r["t2_conditions"]["C4_pm_rest_trough_200tu"]["cross_ep_D_to_A_norm"] for r in f3p],
    )
    raw_pairs["F3_clock::T2_7_5tu::C0_vs_C1_no_clear"] = (
        [r["t2_conditions"]["C0_d394_scaffold"]["joint_exact_7_5tu"] for r in f3p],
        [r["t2_conditions"]["C1_no_free_roll_clear"]["joint_exact_7_5tu"] for r in f3p],
    )
    raw_pairs["F4_s2_s10::S2_T2_7_5tu::clear_mouth_true_vs_false"] = (
        [r["s2_mouth_in_gap"]["clear_mouth_true"]["t2_joint_7_5tu"] for r in f4p],
        [r["s2_mouth_in_gap"]["clear_mouth_false"]["t2_joint_7_5tu"] for r in f4p],
    )
    raw_pairs["F4_s2_s10::S2_T3_joint::clear_mouth_true_vs_false"] = (
        [r["s2_mouth_in_gap"]["clear_mouth_true"]["t3_joint_exact_both"] for r in f4p],
        [r["s2_mouth_in_gap"]["clear_mouth_false"]["t3_joint_exact_both"] for r in f4p],
    )
    raw_pairs["F4_s2_s10::S2_T4_2rev::clear_mouth_true_vs_false"] = (
        [r["s2_mouth_in_gap"]["clear_mouth_true"]["t4_joint_ge_2rev_rate"] for r in f4p],
        [r["s2_mouth_in_gap"]["clear_mouth_false"]["t4_joint_ge_2rev_rate"] for r in f4p],
    )
    raw_pairs["F4_s2_s10::S10_T3_joint::bar65_fix_vs_baseline"] = (
        [r["s10_collision_fix"]["fix_logic_plus_bar65"]["t3_joint_exact_both"] for r in f4p],
        [r["s10_collision_fix"]["baseline_v21"]["t3_joint_exact_both"] for r in f4p],
    )
    raw_pairs["secondary::C1_T3_joint::C0_clear_vs_C1_chained"] = (
        [r["c1_t3_carryover"]["C0_clear"] for r in f3p],
        [r["c1_t3_carryover"]["C1_no_clear_chained"] for r in f3p],
    )
    raw_pairs["secondary::C1_T3_joint::C0_clear_vs_C1_with_iti"] = (
        [r["c1_t3_carryover"]["C0_clear"] for r in f3p],
        [r["c1_t3_carryover"]["C1_no_clear_with_iti"] for r in f3p],
    )

    chk(set(raw_pairs.keys()) == set(fr["paired_tests"].keys()), "paired_tests key set mismatch")
    indep_paired_results = {}
    prereg_keys = {k for spec in lock["pre_declared_holm_families"].values() for k in spec["members"]}
    prereg_matched = 0
    for k, (av, bv) in raw_pairs.items():
        rec = indep_paired_test(av, bv)
        got = fr["paired_tests"][k]
        chk(rec["wins"] == got["wins"] and rec["ties"] == got["ties"] and rec["losses"] == got["losses"], f"wtl {k}")
        chk(abs(rec["mean_diff"] - got["mean_diff"]) < 1e-6, f"mean_diff {k}")
        chk(abs(rec["ci95_diff_half"] - got["ci95_diff_half"]) < 1e-6, f"ci95 {k}")
        chk(abs(rec["exact_wilcoxon_p_two_sided"] - got["exact_wilcoxon_p_two_sided"]) < 1e-8, f"wilc {k}")
        chk(abs(rec["exact_sign_p_two_sided"] - got["exact_sign_p_two_sided"]) < 1e-8, f"sign {k}")
        if k in prereg_keys:
            prereg_matched += 1
        indep_paired_results[k] = rec
    chk(prereg_matched == len(prereg_keys), "prereg_matched != len(prereg_keys)")

    # 4. Independently verify ALL 6 Holm families, core summaries, AND S10 distinct/retry totals from per-seed data
    indep_holm_results = {}
    for tag, doc in (("dev", dev_doc), ("fresh", fresh_doc)):
        res = doc["results"]
        for fam, spec in lock["pre_declared_holm_families"].items():
            got = res["holm_families"][fam]
            chk(got["members"] == spec["members"], f"{tag} holm members {fam}")
            re_w = indep_holm({k: res["paired_tests"][k]["exact_wilcoxon_p_two_sided"] for k in spec["members"]})
            re_s = indep_holm({k: res["paired_tests"][k]["exact_sign_p_two_sided"] for k in spec["members"]})
            for k in spec["members"]:
                chk(abs(re_w[k]["holm_adj_p"] - got["holm_wilcoxon_primary"][k]["holm_adj_p"]) < 1e-8, f"{tag} hw {k}")
                chk(re_w[k]["significant_at_0_05"] == got["holm_wilcoxon_primary"][k]["significant_at_0_05"], f"{tag} hws {k}")
                chk(abs(re_s[k]["holm_adj_p"] - got["holm_sign_secondary"][k]["holm_adj_p"]) < 1e-8, f"{tag} hs {k}")
            if tag == "fresh":
                indep_holm_results[fam] = {"wilcoxon_primary": re_w, "sign_secondary": re_s}

        for cn, cmap in res["f1_t2_chain"]["summary_all_seeds"].items():
            for mn in ("joint_exact_7_5tu", "joint_exact_12tu", "reg_exact_12tu", "reg_prefix4_12tu", "mouth_exact_12tu"):
                st = indep_seed_stats([r["conditions"][cn][mn] for r in res["f1_t2_chain"]["per_seed"]])
                chk(abs(st["mean"] - cmap[mn]["mean"]) < 1e-6, f"{tag} t2 {cn}.{mn}")
                chk(abs(st["sd_ddof1"] - cmap[mn]["sd_ddof1"]) < 1e-6, f"{tag} t2 sd {cn}.{mn}")
                chk(abs(st["ci95_half"] - cmap[mn]["ci95_half"]) < 1e-6, f"{tag} t2 ci {cn}.{mn}")
        for cn, cmap in res["f1_t3_context_and_s9_nofat"]["summary_all_seeds"].items():
            for mn in ("joint_exact_both", "reg_exact_both", "mouth_exact_both"):
                st = indep_seed_stats([r["conditions"][cn][mn] for r in res["f1_t3_context_and_s9_nofat"]["per_seed"]])
                chk(abs(st["mean"] - cmap[mn]["mean"]) < 1e-6, f"{tag} t3 {cn}.{mn}")
        for cn, cmap in res["f1_t4_cyclic"]["summary_all_seeds"].items():
            for mn in ("joint_ge_2rev_rate", "reg_ge_2rev_rate", "mouth_ge_2rev_rate"):
                st = indep_seed_stats([r["conditions"][cn][mn] for r in res["f1_t4_cyclic"]["per_seed"]])
                chk(abs(st["mean"] - cmap[mn]["mean"]) < 1e-6, f"{tag} t4 {cn}.{mn}")
        for gk, gmap in res["f2_gamma_f_band_cliff"]["summary"].items():
            for mn in ("fwd_mean", "skip_ac", "joint_exact_7_5tu", "joint_exact_12tu"):
                st = indep_seed_stats([r["by_gamma_f"][gk][mn] for r in res["f2_gamma_f_band_cliff"]["per_seed"]])
                chk(abs(st["mean"] - gmap[mn]["mean"]) < 1e-6, f"{tag} f2 {gk}.{mn}")
        for cn, cmap in res["f3_continuous_clock"]["summary_all_seeds"].items():
            for mn in ("e2e_C_max_diff_vs_zero", "cross_ep_D_to_A_norm", "joint_exact_7_5tu", "joint_exact_12tu", "joint_exact_post_gate_7_5tu"):
                st = indep_seed_stats([r["t2_conditions"][cn][mn] for r in res["f3_continuous_clock"]["per_seed"]])
                chk(abs(st["mean"] - cmap[mn]["mean"]) < 1e-6, f"{tag} f3 {cn}.{mn}")

        # Recompute S10 distinct counts and retry totals directly from per-seed data
        s10p = res["f4_s2_and_s10"]["per_seed"]
        s10s = res["f4_s2_and_s10"]["s10_collision_fix_summary"]
        for vn in ("baseline_v21", "fix_logic_only_bar50", "fix_logic_plus_bar65"):
            d2 = sum(1 for r in s10p if r["s10_collision_fix"][vn]["t2_distinct"])
            d3 = sum(1 for r in s10p if r["s10_collision_fix"][vn]["t3_distinct"])
            d4 = sum(1 for r in s10p if r["s10_collision_fix"][vn]["t4_distinct"])
            r2 = sum(r["s10_collision_fix"][vn]["t2_rerace_match_retry"] for r in s10p)
            r3 = sum(r["s10_collision_fix"][vn]["t3_rerace_match_retry"] for r in s10p)
            r4 = sum(r["s10_collision_fix"][vn]["t4_rerace_match_retry"] for r in s10p)
            chk(d2 == s10s[vn]["t2_distinct_count"] and d3 == s10s[vn]["t3_distinct_count"] and d4 == s10s[vn]["t4_distinct_count"], f"{tag} s10 dist {vn}")
            chk(d2 + d3 + d4 == s10s[vn]["total_distinct_of_3n"], f"{tag} s10 tot dist {vn}")
            chk(r2 == s10s[vn]["t2_rerace_match_retry_total"] and r3 == s10s[vn]["t3_rerace_match_retry_total"] and r4 == s10s[vn]["t4_rerace_match_retry_total"], f"{tag} s10 retry {vn}")
            st3 = indep_seed_stats([r["s10_collision_fix"][vn]["t3_joint_exact_both"] for r in s10p])
            chk(abs(st3["mean"] - s10s[vn]["t3_joint_exact_both"]["mean"]) < 1e-6, f"{tag} s10 t3j {vn}")

    return {
        "total_independent_checks_passed": checks,
        "preregistered_paired_tests_verified": prereg_matched,
        "total_paired_tests_verified": len(indep_paired_results),
        "shard_block_comparisons_passed": shard_block_checks,
        "independent_paired_results": indep_paired_results,
        "independent_holm_results": indep_holm_results,
    }


def pct(x: float, dec: int = 1) -> str:
    return f"{100.0 * x:.{dec}f}%"


def fmt_mean_sd_ci(st: dict, as_pct: bool = True, dec: int = 1) -> str:
    if as_pct:
        return f"`{100*st['mean']:.{dec}f}% ± {100*st['sd_ddof1']:.{dec}f}%` (`±{100*st['ci95_half']:.{dec}f}%`)"
    return f"`{st['mean']:.4f} ± {st['sd_ddof1']:.4f}` (`±{st['ci95_half']:.4f}`)"


def fmt_ci_pp(pt_entry: dict, dec: int = 1) -> str:
    return f"`[{100*pt_entry['ci95_diff_low']:+.{dec}f}, {100*pt_entry['ci95_diff_high']:+.{dec}f}] pp`"


def fmt_wtl(pt_entry: dict) -> str:
    return f"`{pt_entry['wins']}/{pt_entry['ties']}/{pt_entry['losses']}`"


def fmt_paired(pt_entry: dict, hw: dict | None = None) -> str:
    wtl = fmt_wtl(pt_entry)
    wp = f"`{pt_entry['exact_wilcoxon_p_two_sided']:.6f}`"
    sp = f"`{pt_entry['exact_sign_p_two_sided']:.6f}`"
    if hw is not None:
        sig = "SIG" if hw["significant_at_0_05"] else "ns"
        return f"{wtl}, raw Wilc {wp} (Holm `{hw['holm_adj_p']:.6f}`, {sig}), Sign {sp}"
    return f"{wtl}, raw Wilc {wp}, Sign {sp}"


def lint_markdown_tables(md_text: str) -> list[str]:
    errors = []
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("|"):
            tbl = []
            start_ln = i + 1
            while i < len(lines) and lines[i].startswith("|"):
                tbl.append(lines[i])
                i += 1
            if len(tbl) < 2:
                errors.append(f"Line {start_ln}: table has < 2 rows")
                continue
            header_cols = len([c for c in tbl[0].strip().split("|")[1:-1]])
            sep_cells = [c.strip() for c in tbl[1].strip().split("|")[1:-1]]
            if len(sep_cells) != header_cols:
                errors.append(f"Line {start_ln+1}: separator col count {len(sep_cells)} != header {header_cols}")
            for sc in sep_cells:
                if not re.fullmatch(r":?-{3,}:?", sc):
                    errors.append(f"Line {start_ln+1}: bad separator cell {sc!r}")
            for r_off, row in enumerate(tbl[2:], start=2):
                if not row.strip().endswith("|"):
                    errors.append(f"Line {start_ln+r_off}: row missing trailing pipe")
                rc = len([c for c in row.strip().split("|")[1:-1]])
                if rc != header_cols:
                    errors.append(f"Line {start_ln+r_off}: row col count {rc} != header {header_cols}")
        else:
            i += 1
    for ln_no, line in enumerate(lines, start=1):
        for bad in ("NaN", "None", "inf%", "Infinity"):
            if bad in line and not line.startswith("| [`"):
                errors.append(f"Line {ln_no}: forbidden literal {bad!r}")
    return errors


def build_report(lock: dict, dev_doc: dict, fresh_doc: dict, det_doc: dict, ver: dict, p1: dict, p2: dict) -> tuple[str, dict]:
    fr = fresh_doc["results"]
    dv = dev_doc["results"]
    cfg = fresh_doc["config"]
    n_seeds = fr["n_seeds"]
    b0 = fr["block0_ep_invariance"]["summary"]
    b0_per = fr["block0_ep_invariance"]["per_seed"]
    t2 = fr["f1_t2_chain"]
    t3 = fr["f1_t3_context_and_s9_nofat"]
    t4 = fr["f1_t4_cyclic"]
    f2 = fr["f2_gamma_f_band_cliff"]
    f3 = fr["f3_continuous_clock"]
    f4 = fr["f4_s2_and_s10"]
    pt = fr["paired_tests"]
    hf = fr["holm_families"]
    f3s = f3["summary_all_seeds"]
    s10s = f4["s10_collision_fix_summary"]

    # --- Compute schedule-band intervals dynamically from config (Item 1) ---
    dt_step = 0.01
    dt_adj_tu = (cfg["gap_steps"] + cfg["race_steps"]) * dt_step
    dt_item_tu = (cfg["gap_steps"] + cfg["race_steps"] + cfg["tune_steps"] + cfg["recall_steps"] + 2 * cfg["ep_steps"]) * dt_step
    dt_skip_tu = dt_adj_tu + dt_item_tu
    theta_fast = cfg["fast_floor"]
    ln_inv_theta = math.log(1.0 / theta_fast)
    gf_lo_calc = ln_inv_theta / dt_skip_tu
    gf_hi_calc = ln_inv_theta / dt_adj_tu

    # --- Compute EVERY metric and guard EVERY narrative phrase with explicit assertions (Item 4) ---
    b0_bit_exact_n = sum(
        1 for r in b0_per
        if r["bit_exact_grad_max_diff"] == 0.0 and r["bit_exact_C_max_diff"] == 0.0 and r["e2e_C_max_diff_pm_vs_zero"] == 0.0
    )
    b0_retry_total = sum(r["carving_stats_pm"]["rerace_match_retry_count"] for r in b0_per)
    b0_seed303_carved = [r["carving_stats_pm"]["carved_new_count"] for r in b0_per if r["seed"] == 303]

    f1_eq_keys = hf["F1_scalar_eq"]["members"]
    f1_eq_n_sig = sum(1 for k in f1_eq_keys if hf["F1_scalar_eq"]["holm_wilcoxon_primary"][k]["significant_at_0_05"])
    f1_eq_min_raw_p = min(pt[k]["exact_wilcoxon_p_two_sided"] for k in f1_eq_keys)
    f1_spp_keys = hf["F1_spp_vs_naive"]["members"]
    f1_spp_n_sig = sum(1 for k in f1_spp_keys if hf["F1_spp_vs_naive"]["holm_wilcoxon_primary"][k]["significant_at_0_05"])
    f1_core_n_sig = sum(1 for k in hf["F1_core"]["members"] if hf["F1_core"]["holm_wilcoxon_primary"][k]["significant_at_0_05"])
    f1_core_m = hf["F1_core"]["n_tests"]
    f1_stream_shift_pp = 100.0 * abs(t2["summary_all_seeds"]["directed_complex"]["joint_exact_7_5tu"]["mean"] - f3s["C0_d394_scaffold"]["joint_exact_7_5tu"]["mean"])
    t2_spp_minus_naive_g24 = 100.0 * (t2["mouth_gain_sweep"]["scalar_phase_preserving"]["2.4"]["joint_7_5tu"]["mean"] - t2["mouth_gain_sweep"]["scalar_real_naive"]["2.4"]["joint_7_5tu"]["mean"])
    t2_spp_minus_naive_g40 = 100.0 * (t2["mouth_gain_sweep"]["scalar_phase_preserving"]["4.0"]["joint_7_5tu"]["mean"] - t2["mouth_gain_sweep"]["scalar_real_naive"]["4.0"]["joint_7_5tu"]["mean"])
    f1_t2_reg_p4_c = t2["summary_all_seeds"]["directed_complex"]["reg_prefix4_12tu"]["mean"]
    f1_t2_reg_p4_s = t2["summary_all_seeds"]["scalar_phase_preserving"]["reg_prefix4_12tu"]["mean"]
    t2_rail_total = sum(t2["summary_all_seeds"][cn]["total_rail_hits_hidden"] for cn in t2["summary_all_seeds"])
    t4_rail_total = sum(t4["summary_all_seeds"][cn]["total_rail_hits_hidden"] for cn in t4["summary_all_seeds"])

    f2_dist_counts = {}
    f2_dist_skips = {}
    f2_col_seeds_by_gf = {}
    f2_nonzero_dist_013 = []
    for gf in f2["gamma_f_grid"]:
        gk = f"{gf:.2f}"
        dist_rows = [(r["seed"], r["by_gamma_f"][gk]["skip_ac"]) for r in f2["per_seed"] if r["by_gamma_f"][gk]["distinct_homes"]]
        f2_dist_counts[gk] = len(dist_rows)
        f2_dist_skips[gk] = float(np.mean([v for _, v in dist_rows])) if dist_rows else 0.0
        f2_col_seeds_by_gf[gk] = [r["seed"] for r in f2["per_seed"] if not r["by_gamma_f"][gk]["distinct_homes"]]
        if gk == "0.13":
            f2_nonzero_dist_013 = [(s, v) for s, v in dist_rows if v > 0.01]

    c2a_leaks_n = sum(1 for r in f3["per_seed"] if r["t2_conditions"]["C2a_cont_iti_suppressed_40tu"]["e2e_C_max_diff_vs_zero"] > 0.0)
    c2b_exact_n = sum(1 for r in f3["per_seed"] if r["t2_conditions"]["C2b_cont_iti_suppressed_200tu"]["e2e_C_max_diff_vs_zero"] == 0.0 and r["t2_conditions"]["C2b_cont_iti_suppressed_200tu"]["max_gate_during_encode_ep"] == 0.0)
    c3b_nonzero_da_n = sum(1 for r in f3["per_seed"] if r["t2_conditions"]["C3b_cont_iti_unforced_200tu"]["cross_ep_D_to_A_norm"] > 0.0)
    c4_zero_da_n = sum(1 for r in f3["per_seed"] if r["t2_conditions"]["C4_pm_rest_trough_200tu"]["cross_ep_D_to_A_norm"] == 0.0)
    c4_exact_ep_n = sum(1 for r in f3["per_seed"] if r["t2_conditions"]["C4_pm_rest_trough_200tu"]["e2e_C_max_diff_vs_zero"] == 0.0 and r["t2_conditions"]["C4_pm_rest_trough_200tu"]["max_gate_during_encode_ep"] == 0.0)
    c2b_jpg_drop_pp = 100.0 * (f3s["C2b_cont_iti_suppressed_200tu"]["joint_exact_post_gate_7_5tu"]["mean"] - f3s["C0_d394_scaffold"]["joint_exact_post_gate_7_5tu"]["mean"])
    c4_jpg_drop_pp = 100.0 * (f3s["C4_pm_rest_trough_200tu"]["joint_exact_post_gate_7_5tu"]["mean"] - f3s["C0_d394_scaffold"]["joint_exact_post_gate_7_5tu"]["mean"])
    max_tele_c2_c4 = max(
        f3s[cn]["phase_teleports_total"]
        for cn in ("C2a_cont_iti_suppressed_40tu", "C2b_cont_iti_suppressed_200tu", "C3a_cont_iti_unforced_40tu", "C3b_cont_iti_unforced_200tu", "C4_pm_rest_trough_200tu")
    )
    c2a_vs_c0_dup_c2b = (
        pt["F3_clock::e2e_dC::C2a_40tu_vs_C0"]["mean_diff"] == pt["F3_clock::e2e_dC::C2a_40tu_vs_C2b_200tu"]["mean_diff"]
        and pt["F3_clock::e2e_dC::C2a_40tu_vs_C0"]["exact_wilcoxon_p_two_sided"] == pt["F3_clock::e2e_dC::C2a_40tu_vs_C2b_200tu"]["exact_wilcoxon_p_two_sided"]
    )

    s2_keys = [
        "F4_s2_s10::S2_T2_7_5tu::clear_mouth_true_vs_false",
        "F4_s2_s10::S2_T3_joint::clear_mouth_true_vs_false",
        "F4_s2_s10::S2_T4_2rev::clear_mouth_true_vs_false",
    ]
    s2_n_sig = sum(1 for k in s2_keys if hf["F4_s2_s10"]["holm_wilcoxon_primary"][k]["significant_at_0_05"])
    s10_tot = 3 * n_seeds
    s10_variant_task_draws = 3 * s10_tot  # 3 variants * 60 task draws = 180
    s10_total_retries = sum(
        s10s[vn]["t2_rerace_match_retry_total"] + s10s[vn]["t3_rerace_match_retry_total"] + s10s[vn]["t4_rerace_match_retry_total"]
        for vn in ("baseline_v21", "fix_logic_only_bar50", "fix_logic_plus_bar65")
    )
    s10_carved_dists = {}
    for vn in ("baseline_v21", "fix_logic_only_bar50", "fix_logic_plus_bar65"):
        dist_c = {}
        for r in f4["per_seed"]:
            c = r["s10_collision_fix"][vn]["t3_carved_new"]
            dist_c[c] = dist_c.get(c, 0) + 1
        s10_carved_dists[vn] = dict(sorted(dist_c.items()))

    s10_t3_diff_seeds = []
    s10_t3_non_colliding_ties = 0
    for r in f4["per_seed"]:
        b_j = r["s10_collision_fix"]["baseline_v21"]["t3_joint_exact_both"]
        f_j = r["s10_collision_fix"]["fix_logic_plus_bar65"]["t3_joint_exact_both"]
        b_dist = r["s10_collision_fix"]["baseline_v21"]["t3_distinct"]
        if abs(f_j - b_j) > 1e-12:
            s10_t3_diff_seeds.append({"seed": r["seed"], "baseline_t3_distinct": b_dist, "baseline_j": b_j, "bar65_j": f_j})
        elif b_dist:
            s10_t3_non_colliding_ties += 1
    s10_t3_col_seeds = [r["seed"] for r in f4["per_seed"] if not r["s10_collision_fix"]["baseline_v21"]["t3_distinct"]]
    s10_t2_col_seeds = [r["seed"] for r in f4["per_seed"] if not r["s10_collision_fix"]["baseline_v21"]["t2_distinct"]]
    s10_t4_col_seeds = [r["seed"] for r in f4["per_seed"] if not r["s10_collision_fix"]["baseline_v21"]["t4_distinct"]]
    s10_t3_under_carved_seeds = [r["seed"] for r in f4["per_seed"] if r["s10_collision_fix"]["baseline_v21"]["t3_carved_new"] < 5]
    s10_t3_non_col_n = sum(1 for r in f4["per_seed"] if r["s10_collision_fix"]["baseline_v21"]["t3_distinct"])
    s10_t3_win_seed_list = [x["seed"] for x in s10_t3_diff_seeds if x["bar65_j"] > x["baseline_j"]]
    s10_t3_non_col_rescued = [x["seed"] for x in s10_t3_diff_seeds if x["baseline_t3_distinct"]]

    # --- EXPLICIT GUARDS FOR EVERY FIXED NARRATIVE PHRASE (Item 4) ---
    assert b0["max_pm_end_phase_rad"] < math.pi, "Guard failed: peak end phase >= pi"
    assert b0_bit_exact_n == n_seeds, "Guard failed: not all seeds bit-exact in Block 0"
    assert f1_eq_n_sig == 0, "Guard failed: F1_scalar_eq had a significant test"
    assert pt["F1_scalar_eq::T3_joint::directed_vs_spp"]["ci95_diff_high"] < 0.0, "Guard failed: T3 CI does not exclude 0"
    assert f1_spp_n_sig == len(f1_spp_keys), "Guard failed: not all F1_spp_vs_naive significant"
    assert f1_core_n_sig == f1_core_m, "Guard failed: not all F1_core survive Holm"
    assert f1_t2_reg_p4_c == f1_t2_reg_p4_s, "Guard failed: reg_prefix4_12tu not identical"
    assert f3s["C2a_cont_iti_suppressed_40tu"]["joint_exact_7_5tu"]["mean"] >= f3s["C0_d394_scaffold"]["joint_exact_7_5tu"]["mean"], "Guard failed: C2a J7.5 < C0"
    assert c2b_jpg_drop_pp < -10.0 and c4_jpg_drop_pp < -10.0, "Guard failed: C2b/C4 post-gate deficit"
    assert pt["F3_clock::T2_7_5tu::C0_vs_C1_no_clear"]["wins"] == 0 and pt["F3_clock::T2_7_5tu::C0_vs_C1_no_clear"]["losses"] == 0, "Guard failed: C0 vs C1 not all ties"
    assert s2_n_sig == 0 and all(pt[k]["mean_diff"] < 0.0 for k in s2_keys), "Guard failed: S2 not consistently negative null"
    assert f4["s2_mouth_in_gap_summary"]["clear_mouth_false"]["t2_max_rev_norm"]["mean"] < 0.01, "Guard failed: S2 floor effect"
    assert s10_total_retries == 0 and b0_retry_total == 0, "Guard failed: rerace_match_retry fired"
    assert s10_carved_dists["fix_logic_plus_bar65"] == {5: n_seeds}, "Guard failed: T3 over/under-splitting at bar 0.65"
    assert s10_t3_under_carved_seeds == s10_t3_col_seeds, "Guard failed: under-carved seeds != T3 collisions"
    assert len(f2_nonzero_dist_013) == 1 and f2_nonzero_dist_013[0][0] == 316, "Guard failed: distinct nonzero skip at 0.13"

    f1_status = f"NO SIGNIFICANT DIFFERENCE ({f1_eq_n_sig}/{len(f1_eq_keys)} Holm-sig, min raw p = {f1_eq_min_raw_p:.4f}; NOT an equivalence test)"
    f2_n_sig = sum(1 for k in hf["F2_band"]["members"] if hf["F2_band"]["holm_wilcoxon_primary"][k]["significant_at_0_05"])
    f2_status = f"{f2_n_sig}/{hf['F2_band']['n_tests']} HOLM-SIGNIFICANT (SCHEDULE-ARITHMETIC WEIGHT WALLS; LOWER WALL NO FUNCTIONAL T2 EFFECT; S9 HOLDS ON {{8, 26}})"
    f3_c2a_sig = hf["F3_clock"]["holm_wilcoxon_primary"]["F3_clock::e2e_dC::C2a_40tu_vs_C0"]["significant_at_0_05"]
    f3_c3_sig = (
        hf["F3_clock"]["holm_wilcoxon_primary"]["F3_clock::D_to_A::C3a_unf40_vs_C2a_sup40"]["significant_at_0_05"]
        and hf["F3_clock"]["holm_wilcoxon_primary"]["F3_clock::D_to_A::C3b_unf200_vs_C2b_sup200"]["significant_at_0_05"]
    )
    f3_c4_sig = hf["F3_clock"]["holm_wilcoxon_primary"]["F3_clock::D_to_A::C3b_unf200_vs_C4_trough200"]["significant_at_0_05"]
    f3_status = (
        f"40-TU EP LEAK ({'SIG' if f3_c2a_sig else 'ns'}, {c2a_leaks_n}/{n_seeds} SEEDS, NO T2 COST); "
        f"200-TU BIT-EXACT EP ({c2b_exact_n}/{n_seeds}) WITH {abs(c2b_jpg_drop_pp):.1f} pp POST-GATE DEFICIT; "
        f"UNFORCED D->A ({'SIG' if f3_c3_sig else 'ns'}); PHASE-GATED CLAMP C4 D->A=0 ({c4_zero_da_n}/{n_seeds}, {'SIG' if f3_c4_sig else 'ns'})"
    )
    f4_status = (
        f"S2 {s2_n_sig}/{len(s2_keys)} SIG (FLOOR EFFECT, NEGATIVE TREND); "
        f"S10 RETRY UNEXERCISED ({s10_total_retries}/{s10_variant_task_draws} VARIANTxTASK DRAWS); "
        f"BAR 0.65 DISTINCT {s10s['baseline_v21']['total_distinct_of_3n']}/{s10_tot} -> {s10s['fix_logic_plus_bar65']['total_distinct_of_3n']}/{s10_tot}"
    )

    t2_col = [r["seed"] for r in t2["per_seed"] if not r["distinct_homes"]]
    t3_col = [r["seed"] for r in t3["per_seed"] if not r["distinct_homes"]]
    t4_col = [r["seed"] for r in t4["per_seed"] if not r["distinct_homes"]]
    s0_check = json.loads((OUT_DIR / "results_fresh_shard_0_of_2.json").read_text())["per_seed_records"][0]
    n_eval_blocks = len([k for k in s0_check.keys() if k not in ("seed", "seed_runtime_seconds")])

    c4_wtl = fmt_wtl(pt["F3_clock::D_to_A::C3b_unf200_vs_C4_trough200"])
    c0_c1_wtl = fmt_wtl(pt["F3_clock::T2_7_5tu::C0_vs_C1_no_clear"])
    spp_wtl_str = ", ".join(
        f"{lbl} {fmt_wtl(pt[k])}"
        for lbl, k in (
            ("T2", "F1_spp_vs_naive::T2_7_5tu::spp_vs_naive"),
            ("T3", "F1_spp_vs_naive::T3_joint::spp_vs_naive"),
            ("T4", "F1_spp_vs_naive::T4_2rev::spp_vs_naive"),
        )
    )
    s316_seed, s316_val = f2_nonzero_dist_013[0]
    prior_seed_str = str(p1["all_evaluated_seeds_found"])

    lines: list[str] = []
    a = lines.append

    a("# Next-Wave Physics Track E (`d399_wseq_v22_falsifiers` / `wseq_continuous_clock`): Preregistered `n = 20` Continuous-Clock, Phase-Preserving Scalar & `γ_f` Band-Cliff Falsifier Report")
    a("")
    a("> ## Promotable Claim (Narrowed, Audited, Self-Attested Local Lock)")
    a(f"> **`d399_wseq_v22_falsifiers`.** Preregistered simulation; fresh seeds `{fr['seeds'][0]}–{fr['seeds'][-1]}` (`n = {n_seeds}`, no overlap found in a structured scan of `{p1['files_scanned_count']}` prior local JSON files (`{p1['unique_files_scanned_count']}` unique) plus `{p1['plaintext_nonfloat_integer_json_hits_count']}` plain-text integer hits in those JSONs); frozen code `{fresh_doc['code_sha256']['seq_organism_v2_2.py'][:6]}…`/`{fresh_doc['code_sha256']['run_v2_2.py'][:6]}…`; local lock `{fresh_doc['prereg_lock_sha256'][:8]}…` (`{lock['locked_at_utc']}`, self-attested until committed in git). Primary test: exact two-sided Wilcoxon signed-rank, Holm–Bonferroni within `{len(lock['pre_declared_holm_families'])}` declared families (`{ver['preregistered_paired_tests_verified']}` tests); secondary: exact two-sided binomial sign test. All colliding seeds (`T2: {t2_col}`, `T3: {t3_col}`, `T4: {t4_col}`) are retained in headline means.")
    a(">")
    a(f"> **0. EP isolation.** When the pacemaker gate is closed through all encoding and EP windows (`max_gate = {b0['max_pm_gate_during_encode_ep']:.1f}`), directed sequential couplings have exactly zero effect on EP-learned couplings: bit-identical to a `W = 0` twin on `{b0_bit_exact_n}/{n_seeds}` seeds. This holds by construction. With the gate forced open (`broken_gate`), the cloned EP gradient's relative Frobenius error is `{100*b0['broken_ep_rel_frob_err']['mean']:.1f}% ± {100*b0['broken_ep_rel_frob_err']['sd_ddof1']:.1f}%` (end-to-end `max|ΔC| = {b0['e2e_C_diff_broken_vs_zero']['mean']:.4f}`).")
    a(">")
    a(f"> **1. Readout kernel (Falsifier 1 — {f1_status}).** On a shared trained organism, a scalar weight `W_r[j,i]` injected along a locally learned postsynaptic unit template `w_hat_j` replaced the rank-1 `2×2` complex block `W_seq_c[j,:,i,:]`. This drops exactly one factor: the presynaptic phase projection `f_hat_i^H z_i`.")
    a(f"> - No statistically significant difference in strict joint accuracy: T2 `{pct(t2['summary_all_seeds']['scalar_phase_preserving']['joint_exact_7_5tu']['mean'])}` vs `{pct(t2['summary_all_seeds']['directed_complex']['joint_exact_7_5tu']['mean'])}` (`7.5 tu`, raw Wilc `p = {pt['F1_scalar_eq::T2_7_5tu::directed_vs_spp']['exact_wilcoxon_p_two_sided']:.4f}`) and `{pct(t2['summary_all_seeds']['scalar_phase_preserving']['joint_exact_12tu']['mean'])}` vs `{pct(t2['summary_all_seeds']['directed_complex']['joint_exact_12tu']['mean'])}` (`12.0 tu`, raw Wilc `p = {pt['F1_scalar_eq::T2_12tu::directed_vs_spp']['exact_wilcoxon_p_two_sided']:.4f}`); T3 `{pct(t3['summary_all_seeds']['scalar_phase_preserving_ctx']['joint_exact_both']['mean'], 2)}` vs `{pct(t3['summary_all_seeds']['directed_ctx']['joint_exact_both']['mean'], 2)}` (raw Wilc `p = {pt['F1_scalar_eq::T3_joint::directed_vs_spp']['exact_wilcoxon_p_two_sided']:.4f}`); T4 `{pct(t4['summary_all_seeds']['scalar_phase_preserving_cycle']['joint_ge_2rev_rate']['mean'])}` vs `{pct(t4['summary_all_seeds']['directed_cycle']['joint_ge_2rev_rate']['mean'])}` (raw Wilc `p = {pt['F1_scalar_eq::T4_2rev::directed_vs_spp']['exact_wilcoxon_p_two_sided']:.4f}`). All raw `p ≥ {f1_eq_min_raw_p:.4f}`.")
    a(f"> - 95% t-based CIs for `(complex − scalar)`: T2 `7.5 tu` {fmt_ci_pp(pt['F1_scalar_eq::T2_7_5tu::directed_vs_spp'])}, T2 `12.0 tu` {fmt_ci_pp(pt['F1_scalar_eq::T2_12tu::directed_vs_spp'])}, T3 {fmt_ci_pp(pt['F1_scalar_eq::T3_joint::directed_vs_spp'])} (excludes 0; scalar arm is slightly higher), T4 {fmt_ci_pp(pt['F1_scalar_eq::T4_2rev::directed_vs_spp'])}. For scale: re-scoring the same organisms on a shifted rollout stream moved the complex arm's `J7.5` by `{f1_stream_shift_pp:.1f} pp` (single replicate: `C0` `{pct(f3s['C0_d394_scaffold']['joint_exact_7_5tu']['mean'])}` vs `F1` `{pct(t2['summary_all_seeds']['directed_complex']['joint_exact_7_5tu']['mean'])}`).")
    a(f"> - At mouth gain `2.4`, `scalar_phase_preserving` beat the naive scalar (`scalar_real_naive`, which copies the presynaptic internal phase) on `{f1_spp_n_sig}/{len(f1_spp_keys)}` tasks ({spp_wtl_str}; max Holm `p = {max(v['holm_adj_p'] for v in hf['F1_spp_vs_naive']['holm_wilcoxon_primary'].values()):.6f}`). The naive arm fails in mouth readout rather than register routing (T4: register `≥ 2 rev` `{pct(t4['summary_all_seeds']['scalar_real_naive_cycle']['reg_ge_2rev_rate']['mean'])}` vs mouth `{pct(t4['summary_all_seeds']['scalar_real_naive_cycle']['mouth_ge_2rev_rate']['mean'])}`). All `{f1_core_n_sig}/{f1_core_m}` `d394` control comparisons survive Holm (`Holm p ≤ {max(v['holm_adj_p'] for v in hf['F1_core']['holm_wilcoxon_primary'].values()):.6f}`).")
    a(">")
    a(f"> **2. `γ_f` schedule band (Falsifier 2 — {f2_status}).** At fixed `seq_scale = {cfg['seq_scale']:.0f}`:")
    a(f"> - The `A→C` skip weight rises between `γ_f = 0.13` (`{f2['summary']['0.13']['skip_ac']['mean']:.4f}` all / `{f2_dist_skips['0.13']:.4f}` on `{f2_dist_counts['0.13']}/{n_seeds}` distinct) and `0.11` (`{f2['summary']['0.11']['skip_ac']['mean']:.4f}` / `{f2_dist_skips['0.11']:.4f}`) / `0.10` (`{f2['summary']['0.10']['skip_ac']['mean']:.4f}` / `{f2_dist_skips['0.10']:.4f}`), and the forward weight vanishes between `0.50` (`{f2['summary']['0.50']['fwd_mean']['mean']:.4f}`) and `0.75` (`{f2['summary']['0.75']['fwd_mean']['mean']:.4f}`).")
    a(f"> - This is **consistent with** schedule arithmetic `ln(1/θ_fast)/Δt = ({gf_lo_calc:.3f}, {gf_hi_calc:.3f}) /tu` (`θ_fast = {theta_fast}`, computed `Δt = {dt_skip_tu:.1f}` and `{dt_adj_tu:.1f} tu`, bracketed to `(0.11, 0.13)` and `(0.50, 0.75)`; lower wall moves with `gap_steps`, `race_steps`, `tune_steps`, `recall_steps`, and `ep_steps`, whereas the upper wall moves only with `gap_steps` and `race_steps`; both move with `fast_floor`).")
    a(f"> - The lower wall has **no functional effect on T2** (`J7.5 = {pct(f2['summary']['0.10']['joint_exact_7_5tu']['mean'])}` at `0.10`, `{pct(f2['summary']['0.11']['joint_exact_7_5tu']['mean'])}` at `0.11`, `{pct(f2['summary']['0.13']['joint_exact_7_5tu']['mean'])}` at `0.13`; distinct-home seed `{s316_seed}` still has `A→C = {s316_val:.4f}` at `0.13`). The preregistered upper-wall test (`0.13 vs 0.75` on `J7.5`) cannot locate `{gf_hi_calc:.3f}` because fixed-drive rollout already fails between `0.30` (`{pct(f2['summary']['0.30']['joint_exact_7_5tu']['mean'])}`) and `0.50` (`{pct(f2['summary']['0.50']['joint_exact_7_5tu']['mean'])}`).")
    a(">")
    a(f"> **3. `S9` constant release on T3.** Removing the dwell timer at assigned constant `seq_scale = 8.0` (close to the treatment's instantaneous hop-moment gate amplitude `{t3['summary_all_seeds']['directed_ctx']['effective_drive']['mean']:.2f}`) halved hub dwell (`{t3['summary_all_seeds']['directed_ctx_nofat_8']['mean_hub_dwell_tu']['mean']:.2f}` vs `{t3['summary_all_seeds']['directed_ctx']['mean_hub_dwell_tu']['mean']:.2f} tu`) and reduced joint accuracy from `{pct(t3['summary_all_seeds']['directed_ctx']['joint_exact_both']['mean'], 2)}` to `{pct(t3['summary_all_seeds']['directed_ctx_nofat_8']['joint_exact_both']['mean'], 2)}` ({fmt_wtl(pt['F2_band::T3_joint::directed_ctx_vs_nofat_8'])}, Holm `p = {hf['F2_band']['holm_wilcoxon_primary']['F2_band::T3_joint::directed_ctx_vs_nofat_8']['holm_adj_p']:.6f}`). Only levels `{{8.0, 26.0}}` were tested.")
    a(">")
    a(f"> **4. Clock & episode boundaries (Falsifier 3, T2 only — {f3_status}).**")
    a(f"> - Without per-cue phase resets, a `40 tu` pacemaker (`C2a`) opens the gate during encoding and EP (`e2e max ΔC = {f3s['C2a_cont_iti_suppressed_40tu']['e2e_C_max_diff_vs_zero']['mean']:.4f}` on `{c2a_leaks_n}/{n_seeds}` seeds), with **no measured T2 cost** (`J7.5 = {pct(f3s['C2a_cont_iti_suppressed_40tu']['joint_exact_7_5tu']['mean'])}` / `J12 = {pct(f3s['C2a_cont_iti_suppressed_40tu']['joint_exact_12tu']['mean'])}` vs `C0` `{pct(f3s['C0_d394_scaffold']['joint_exact_7_5tu']['mean'])}` / `{pct(f3s['C0_d394_scaffold']['joint_exact_12tu']['mean'])}`).")
    a(f"> - A `200 tu` pacemaker with `pm_gate_width = 0.03` (changed from `0.14`) and phase-locked cue onsets (`C2b`) keeps `C` bit-identical (`{c2b_exact_n}/{n_seeds}` seeds), but incurs an unexplained **functional rollout deficit**: `J12` falls from `{pct(f3s['C0_d394_scaffold']['joint_exact_12tu']['mean'])}` to `{pct(f3s['C2b_cont_iti_suppressed_200tu']['joint_exact_12tu']['mean'])}`, and latency-corrected `Jpg7.5` falls from `{pct(f3s['C0_d394_scaffold']['joint_exact_post_gate_7_5tu']['mean'])}` to `{pct(f3s['C2b_cont_iti_suppressed_200tu']['joint_exact_post_gate_7_5tu']['mean'])}` (`{c2b_jpg_drop_pp:+.1f} pp`, descriptive / not formally tested). With `pm_gate_thresh` left at `{cfg['pm_gate_thresh']}` on a `5×` slower clock, the gate half-opens about `0.18–0.20 rad` past `π`, which is the `{f3s['C2b_cont_iti_suppressed_200tu']['mean_first_gate_open_tu']['mean']:.2f} tu` delay; a threshold scaled to the clock was not tried. On T2, this `200 tu` configuration (period `200 tu`, gate width `0.03`, threshold left at `{cfg['pm_gate_thresh']}`) is a net functional loss.")
    a(f"> - Unforced `55 tu` training ITIs (`C3a`/`C3b`) stay lit `{pct(f3s['C3a_cont_iti_unforced_40tu']['mean_iti_lit_frac']['mean'])}` / `{pct(f3s['C3b_cont_iti_unforced_200tu']['mean_iti_lit_frac']['mean'])}` of the time and create cross-episode `D→A` couplings (`{f3s['C3a_cont_iti_unforced_40tu']['cross_ep_D_to_A_norm']['mean']:.4f}` / `{f3s['C3b_cont_iti_unforced_200tu']['cross_ep_D_to_A_norm']['mean']:.4f}`, Holm `p ≤ {hf['F3_clock']['holm_wilcoxon_primary']['F3_clock::D_to_A::C3b_unf200_vs_C2b_sup200']['holm_adj_p']:.6f}`).")
    a(f"> - A **protocol-tuned, pacemaker-phase-gated global clamp** (`C4`: `-8.0` on `Φ_pm ∈ [4.20, 6.26] rad`, tuned on dev seeds) gave `D→A` exactly `0` on `{c4_zero_da_n}/{n_seeds}` seeds, whereas `C3b` had nonzero `D→A` on `{c3b_nonzero_da_n}/{n_seeds}` seeds (test result {c4_wtl}, Holm `p = {hf['F3_clock']['holm_wilcoxon_primary']['F3_clock::D_to_A::C3b_unf200_vs_C4_trough200']['holm_adj_p']:.6f}`), while preserving bit-exact `C` on `{c4_exact_ep_n}/{n_seeds}` seeds (similar `{c4_jpg_drop_pp:+.1f} pp` post-gate rollout deficit to `C2b`). External `-8` clamps remain before every cue, every carving re-race, and every `C3b`/`C4` evaluation rollout.")
    a(">")
    a(f"> **5. `S2` & `S10` (Falsifier 4 — {f4_status}).**")
    a(f"> - Clearing mouth oscillators during `run_gap` (`S2`) had no significant effect (`{s2_n_sig}/{len(s2_keys)}` Holm-sig; consistently negative trend, T3 CI {fmt_ci_pp(pt['F4_s2_s10::S2_T3_joint::clear_mouth_true_vs_false'], dec=2)}) and suffers from a baseline floor effect (`max_rev = {f4['s2_mouth_in_gap_summary']['clear_mouth_false']['t2_max_rev_norm']['mean']:.4f}`).")
    a(f"> - `accept_bar = 0.65` yielded `{s10s['fix_logic_plus_bar65']['total_distinct_of_3n']}/{s10_tot}` distinct homes (up from `{s10s['baseline_v21']['total_distinct_of_3n']}/{s10_tot}`) with `t3_carved_new` distribution `{s10_carved_dists['fix_logic_plus_bar65']}` (zero over-splitting in T3) and rescued T3 seeds `{s10_t3_win_seed_list}` (`{pct(s10s['baseline_v21']['t3_joint_exact_both']['mean'], 2)} → {pct(s10s['fix_logic_plus_bar65']['t3_joint_exact_both']['mean'], 2)}`, raw Wilc `p = {pt['F4_s2_s10::S10_T3_joint::bar65_fix_vs_baseline']['exact_wilcoxon_p_two_sided']:.4f}`; note seed `{s10_t3_non_col_rescued}` had distinct homes at baseline).")
    a(f"> - The `rerace_match_retry` branch was **never entered** (`{s10_total_retries}` triggers in `{s10_variant_task_draws}` variant×task draws in `S10`, and `{b0_retry_total}` triggers across `{n_seeds}` seeds in Block 0), so the retry-logic fix is **untested**; observed collisions were false accepts on the first race at `accept_bar = 0.50` (every baseline T3 collision `{s10_t3_col_seeds}` coincided with `t3_carved_new < 5`: `{s10_t3_under_carved_seeds}`).")
    a(">")
    a("> **Required Qualifications:**")
    a(f"> - **Not equivalence:** `F1_scalar_eq` reports non-significance, not an equivalence test. For scale: re-scoring the same organisms on a shifted rollout stream moved the complex arm's `J7.5` by `{f1_stream_shift_pp:.1f} pp` (single replicate).")
    a("> - **Scalar arm scope:** Drive is unmatched (`W_r ≥ ‖W_c‖_F` and `|f_hat^H z| ≤ ‖z‖`, so scalar push `≥` complex push), and `W_r`'s presynaptic eligibility trace is still `‖fast_vec_i‖` (the norm of a complex 2-vector running average).")
    a(f"> - **Substrate scope:** Results apply only to this phase-static gradient-flow substrate (real drift coefficients, Hermitian couplings, zero carrier frequency), `2` units/register, `R = {cfg['registers']}`, tasks T2–T4, `10` rollouts/seed; untested with carrier rotation.")
    a(f"> - **Schedule dependence:** The `γ_f` walls `({gf_lo_calc:.3f}, {gf_hi_calc:.3f}) /tu` are schedule arithmetic (`ln(1/θ_fast)/Δt`): the lower wall moves with `gap_steps`, `race_steps`, `tune_steps`, `recall_steps`, and `ep_steps`; the upper wall moves only with `gap_steps` and `race_steps`; both move with `fast_floor`.")
    a("> - **Scaffold labels:** The carving controller, `argmax`/`accept_bar` bookkeeping, `wait_for_pacemaker_window` phase-locked onsets, the rectangular `C4` trough, per-cue/per-rollout `-8` clamps, and EP are protocol scaffold, not intrinsic substrate physics.")
    a(f"> - **Provenance:** `P1`: no overlap found in a structured scan of `{p1['files_scanned_count']}` prior local JSON files (`{p1['unique_files_scanned_count']}` unique) plus `{p1['plaintext_nonfloat_integer_json_hits_count']}` plain-text integer hits in those JSONs (`{p1['plaintext_prose_code_hits_count']}` prose/review files mention `301+`/`301–320` as future work only). `P2`: actual runtime import trace loads `{len([m for m in p2['actual_loaded_non_stdlib_modules'] if m['module'].startswith('lm_core')])}` `lm_core` files strictly from `foundation-lean-integrate2` (`HEAD = {p2['upstream_head_commit_at_report_time']}`, empty `git log` on `experiments/lm_core/organism` since lock, all `{len(p2['foundation_organism_byte_identity'])}` organism modules byte-identical to `foundation-organism`, run-time `git status` had uncommitted Lean files strictly outside `lm_core/organism/`, plus bit-exact seed-`{det_doc['seed_tested']}` rerun). `PREREG_LOCK.json` is locally self-attested until committed in git and is not embedded in shard JSONs; dev-script hashes were taken at report time.")
    a("")
    a(f"*Generated deterministically by [`generate_report.py`](file://{OUT_DIR}/generate_report.py) with `{ver['total_independent_checks_passed']}` independent checks (zero statistical imports from `run_v2_2.py`; `{ver['preregistered_paired_tests_verified']}/{ver['preregistered_paired_tests_verified']}` preregistered + `{ver['total_paired_tests_verified'] - ver['preregistered_paired_tests_verified']}` secondary paired tests recomputed from raw per-seed vectors; `{ver['shard_block_comparisons_passed']}` shard-vs-merged block checks), `0` markdown table lint errors, and bit-exact seed-`{det_doc['seed_tested']}` full-rerun check (`MATCH = {'YES' if det_doc['bit_exact_match'] else 'NO'}`).*")
    a("")
    a("---")
    a("")

    # Section 1
    a(f"## 1. Provenance (`P1`, `P2`), Lock Scope & Block 0 EP Isolation (`301–320`, `n = {n_seeds}`)")
    a("")
    a(f"- **Local preregistration lock (self-attested):** [`PREREG_LOCK.json`](file://{OUT_DIR}/PREREG_LOCK.json) (`locked_at_utc = {lock['locked_at_utc']}`, SHA-256 `{fresh_doc['prereg_lock_sha256']}`) has filesystem mtime strictly earlier than both shard files and `results_fresh.json`. `run_v2_2.py --suite fresh` checks `seq_organism_v2_2.py` and `run_v2_2.py` SHA-256 digests against `PREREG_LOCK.json` before running. Because no git commit or external timestamp anchors the lock yet, and shard files do not embed `prereg_lock_sha256`, the lock is locally self-attested.")
    a(f"- **`P1` seed freshness check:** Structured scan of `{p1['files_scanned_count']}` prior local JSON files (`{p1['unique_files_scanned_count']}` unique) across `{len(p1['prior_study_dirs_scanned'])}` directories (`d394_directed_seq_v2_1`, `directed_seq_v2_1`, `directed_seq_v2`) found `0` overlapping seeds (evaluated prior seeds found: `{prior_seed_str}`). A supplementary plain-text non-float integer search for `301–320` across all `.json`, `.py`, and `.md` files in those directories found `{p1['plaintext_nonfloat_integer_json_hits_count']}` JSON hits and `{p1['plaintext_prose_code_hits_count']}` prose/review files mentioning `301+`/`301–320` strictly as future-work cohorts. Full scan logged in [`audit_crosscheck_extract.json`](file://{OUT_DIR}/audit_crosscheck_extract.json).")
    a(f"- **`P2` actual loaded modules & dependency provenance:** Running in `OUT_DIR` under the evaluation environment and importing `seq_organism_v2_2` + `run_v2_2` loads `{len([m for m in p2['actual_loaded_non_stdlib_modules'] if m['module'].startswith('lm_core')])}` `lm_core` files strictly from `foundation-lean-integrate2` (`all_loaded_lm_core_from_integrate2 = {p2['all_loaded_lm_core_from_integrate2']}`), and all `{len(p2['foundation_organism_byte_identity'])}` loaded `lm_core/organism/*.py` files are byte-identical to `foundation-organism` (`all_byte_identical = {p2['all_loaded_organism_modules_byte_identical_to_foundation_organism']}`). `foundation-lean-integrate2` `HEAD = {p2['upstream_head_commit_at_report_time']}`; `git log --since={lock['locked_at_utc']} -- experiments/lm_core/organism` is `{p2['git_log_since_lock_on_organism']!r}` (no commits since lock). Run-time `git status` inside `results_fresh.json` showed `{p2['runtime_git_status_foundation_lean_integrate2']!r}` (uncommitted Lean files outside `experiments/lm_core/organism/`, where live scoped `git status` is `{p2['live_scoped_git_status_at_report_time']['foundation_lean_integrate2_organism']['git_status_short']!r}`). Versions: Python `{p2['environment_versions']['python']}`, numpy `{p2['environment_versions']['numpy']}`, scipy `{p2['environment_versions']['scipy']}`, numba `{p2['environment_versions']['numba']}`.")
    a(f"- **Block 0 EP isolation (`301–320`, `n = {n_seeds}`, `18` episodes × `4` cues):** `max_pm_gate_during_encode_ep = {b0['max_pm_gate_during_encode_ep']:.1f}`, peak end phase `{b0['max_pm_end_phase_rad']:.4f} rad < π`, `max_hermiticity_error = {b0['max_hermiticity_error']:.1f}`, `max_bit_exact_grad_diff = {b0['max_bit_exact_grad_diff']:.1f}`, `max_bit_exact_C_diff = {b0['max_bit_exact_C_diff']:.1f}`, `max_bit_exact_state_diff = {b0['max_bit_exact_state_diff']:.1f}`, `max_e2e_C_diff_pm_vs_zero = {b0['max_e2e_C_diff_pm_vs_zero']:.1f}` (`{b0_bit_exact_n}/{n_seeds}` seeds bit-exact by construction), `rerace_match_retry = {b0_retry_total}` triggers across `{n_seeds}` seeds, mean `‖W_seq_c‖_F = {b0['mean_w_seq_c_frobenius']:.4f}`. Under `broken_gate` (`pm_gate_mode = 0`), cloned EP gradient relative error is {fmt_mean_sd_ci(b0['broken_ep_rel_frob_err'], as_pct=True, dec=2)} and end-to-end `max|ΔC|` is {fmt_mean_sd_ci(b0['e2e_C_diff_broken_vs_zero'], as_pct=False)}.")
    a("")
    a("---")
    a("")

    # Section 2
    a("## 2. Falsifier 1: Readout Kernel — Dropping Presynaptic Phase Projection (`d394` §5.3 & Opus `N3`)")
    a("")
    a(f"**What F1 isolates & scope:** `W_seq_c[j,:,i,:]` is rank-1 by construction (`w_max · w_hat_j f_hat_i^H`), pushing `w_hat_j (f_hat_i^H z_i)`, whereas `scalar_phase_preserving` pushes `w_hat_j · W_r[j,i] · ‖z_i‖`. Thus F1 isolates dropping the presynaptic phase projection `f_hat_i^H z_i`. Key scope qualifications: (i) this substrate is a phase-static gradient flow (real drift, Hermitian couplings, zero carrier frequency; global-phase-invariant mouth score), so absolute phase of `w_hat_j` has no carrier to beat against — behavior with a carrier frequency is untested; (ii) `post_vec[j]` vs `W_seq_c`'s left singular vector `|cos| = {t2['post_vec_svd_cos']['mean']:.6f}` (min `{t2['post_vec_svd_cos_min']:.6f}`) is an implementation sanity check (both are running averages of the same normalized `w_j`), not independent evidence; (iii) drive is unmatched (`W_r ≥ ‖W_c‖_F` and `|f_hat^H z| ≤ ‖z‖`, so scalar push `≥` complex push; `W_r` is not separately logged); (iv) `W_r`'s eligibility trace is still `‖fast_vec_i‖` (norm of a complex 2-vector running average). Rail-hit instrumentation covers all T2 main arms (`{t2_rail_total}` hits) and T4 main arms (`{t4_rail_total}` hits) against `AMP_MAX = {fresh_doc['amp_max_rail']:.1f}`; T3 and the T2 mouth-gain sweep are not instrumented for rail hits.")
    a("")
    a(f"### 2.1 Test 2: 4-Step Chain `A→B→C→D` (`301–320`, `n = {n_seeds}`, Distinct Homes: `{t2['n_distinct_homes']}/{n_seeds}`)")
    a("")
    a(f"| Arm (`301–320`, `n = {n_seeds}`) | Strict Joint `7.5 tu` (All / Distinct) | Strict Joint `12.0 tu` (All / Distinct) | Reg `p4` / Exact `12 tu` | Mouth Exact `12 tu` | Gated Peak Unit Amp (`g>0`, Rail Hits) | Paired vs `directed_complex` (`7.5 tu` Primary) |")
    a("|---|---:|---:|---:|---:|---:|---|")
    t2_order = [
        ("directed_complex", "ref"),
        ("scalar_phase_preserving", "F1_scalar_eq::T2_7_5tu::directed_vs_spp"),
        ("scalar_real_naive", "F1_core::T2_7_5tu::directed_vs_scalar_real_naive"),
        ("sym_edge", "F1_core::T2_7_5tu::directed_vs_sym_edge"),
        ("zero", "F1_core::T2_7_5tu::directed_vs_zero"),
        ("shuffled", "F1_core::T2_7_5tu::directed_vs_shuffled"),
    ]
    for cn, pk in t2_order:
        sa = t2["summary_all_seeds"][cn]
        sd = t2["summary_distinct_homes"][cn]
        pcol = f"ref (`{t2['n_distinct_homes']}/{n_seeds}` distinct)" if pk == "ref" else fmt_paired(pt[pk], hf[pk.split("::")[0]]["holm_wilcoxon_primary"][pk])
        a(
            f"| `{cn}` | {fmt_mean_sd_ci(sa['joint_exact_7_5tu'])} / `{pct(sd['joint_exact_7_5tu']['mean'])}` "
            f"| {fmt_mean_sd_ci(sa['joint_exact_12tu'])} / `{pct(sd['joint_exact_12tu']['mean'])}` "
            f"| `{pct(sa['reg_prefix4_12tu']['mean'])}` / `{pct(sa['reg_exact_12tu']['mean'])}` "
            f"| `{pct(sa['mouth_exact_12tu']['mean'])}` | `{sa['gated_peak_unit_amp']:.3f}` (`{sa['total_rail_hits_hidden']}`) | {pcol} |"
        )
    a("")
    pk_t2_75 = "F1_scalar_eq::T2_7_5tu::directed_vs_spp"
    pk_t2_12 = "F1_scalar_eq::T2_12tu::directed_vs_spp"
    pk_t2_sn = "F1_spp_vs_naive::T2_7_5tu::spp_vs_naive"
    a(f"- **T2 `7.5 tu` (`complex − scalar`):** diff `{100*pt[pk_t2_75]['mean_diff']:+.2f} pp`, 95% CI {fmt_ci_pp(pt[pk_t2_75])}, {fmt_paired(pt[pk_t2_75], hf['F1_scalar_eq']['holm_wilcoxon_primary'][pk_t2_75])}.")
    a(f"- **T2 `12.0 tu` (`complex − scalar`):** diff `{100*pt[pk_t2_12]['mean_diff']:+.2f} pp`, 95% CI {fmt_ci_pp(pt[pk_t2_12])}, {fmt_paired(pt[pk_t2_12], hf['F1_scalar_eq']['holm_wilcoxon_primary'][pk_t2_12])}. Note `reg_prefix4_12tu` is `{pct(f1_t2_reg_p4_c)}` vs `{pct(f1_t2_reg_p4_s)}` (identical chain completion; the `{100*pt[pk_t2_12]['mean_diff']:.1f} pp` difference comes from extra post-`D` activity). For scale: re-scoring the same organisms on a shifted rollout stream moved the complex arm's `J7.5` by `{f1_stream_shift_pp:.1f} pp` (single replicate).")
    a(f"- **T2 `7.5 tu` (`scalar_phase_preserving` vs `scalar_real_naive`):** diff `{100*pt[pk_t2_sn]['mean_diff']:+.2f} pp`, {fmt_paired(pt[pk_t2_sn], hf['F1_spp_vs_naive']['holm_wilcoxon_primary'][pk_t2_sn])}.")
    a("")
    a(f"#### Test 2 Mouth-Gain Sweep (`1.0 / 1.6 / 2.4 / 3.2 / 4.0`, `n = {n_seeds}`, 5 Rollouts/Seed, Separate Noise Stream, `J7.5 / J12 / M12`)")
    a("")
    a("| Arm | Gain `1.0` | Gain `1.6` | Gain `2.4` | Gain `3.2` | Gain `4.0` |")
    a("|---|---:|---:|---:|---:|---:|")
    for an in ("directed_complex", "scalar_phase_preserving", "scalar_real_naive"):
        gm = t2["mouth_gain_sweep"][an]
        cells = [
            f"`{pct(gm[g]['joint_7_5tu']['mean'],0)} / {pct(gm[g]['joint_12tu']['mean'],0)} / {pct(gm[g]['mouth_12tu']['mean'],0)}`"
            for g in ("1.0", "1.6", "2.4", "3.2", "4.0")
        ]
        a(f"| `{an}` | " + " | ".join(cells) + " |")
    a("")
    a(f"- **Mouth-gain dependence:** `scalar_real_naive` is still climbing at gain `4.0` (`{pct(t2['mouth_gain_sweep']['scalar_real_naive']['1.0']['joint_7_5tu']['mean'],0)} → {pct(t2['mouth_gain_sweep']['scalar_real_naive']['4.0']['joint_7_5tu']['mean'],0)}`), shrinking the `scalar_phase_preserving` advantage from `{t2_spp_minus_naive_g24:.0f} pp` at gain `2.4` to `{t2_spp_minus_naive_g40:.0f} pp` at gain `4.0`. Note also that at gain `2.4`, `scalar_real_naive` scores `{pct(t2['summary_all_seeds']['scalar_real_naive']['joint_exact_7_5tu']['mean'])}` on the 10-rollout headline stream vs `{pct(t2['mouth_gain_sweep']['scalar_real_naive']['2.4']['joint_7_5tu']['mean'],0)}` on the 5-rollout gain-sweep stream.")
    a("")

    # 2.2 Test 3
    a(f"### 2.2 Test 3: Context-Branched `P→A→B` vs `Q→A→C` & `S9` Constant Release (`301–320`, `n = {n_seeds}`, Distinct Homes: `{t3['n_distinct_homes']}/{n_seeds}`)")
    a("")
    a(f"| Arm (`301–320`, `n = {n_seeds}`) | Strict Joint Both (All / Distinct) | Reg / Mouth Exact | Hub Dwell | Inst. Hop-Moment Gate Amp. | Paired vs `directed_ctx` |")
    a("|---|---:|---:|---:|---:|---|")
    t3_order = [
        ("directed_ctx", "ref", False),
        ("scalar_phase_preserving_ctx", "F1_scalar_eq::T3_joint::directed_vs_spp", False),
        ("scalar_real_naive_ctx", "F1_core::T3_joint::directed_ctx_vs_scalar_real_naive_ctx", False),
        ("directed_ctx_nofat_8", "F2_band::T3_joint::directed_ctx_vs_nofat_8", True),
        ("directed_ctx_nofat_26", "F2_band::T3_joint::directed_ctx_vs_nofat_26", True),
        ("ctx_off", "F1_core::T3_joint::directed_ctx_vs_ctx_off", False),
        ("sym_both_edge", "F1_core::T3_joint::directed_ctx_vs_sym_both_edge", False),
        ("zero", "F1_core::T3_joint::directed_ctx_vs_zero", False),
        ("shuffled", "F1_core::T3_joint::directed_ctx_vs_shuffled", False),
    ]
    for cn, pk, is_assigned in t3_order:
        sa = t3["summary_all_seeds"][cn]
        sd = t3["summary_distinct_homes"][cn]
        pcol = f"ref (`{t3['n_distinct_homes']}/{n_seeds}` distinct)" if pk == "ref" else fmt_paired(pt[pk], hf[pk.split("::")[0]]["holm_wilcoxon_primary"][pk])
        amp_str = f"`{sa['effective_drive']['mean']:.2f}` (assigned)" if is_assigned else f"`{sa['effective_drive']['mean']:.2f}`"
        a(
            f"| `{cn}` | {fmt_mean_sd_ci(sa['joint_exact_both'], dec=2)} / `{pct(sd['joint_exact_both']['mean'], 2)}` "
            f"| `{pct(sa['reg_exact_both']['mean'])}` / `{pct(sa['mouth_exact_both']['mean'])}` "
            f"| `{sa['mean_hub_dwell_tu']['mean']:.2f} tu` | {amp_str} | {pcol} |"
        )
    a("")
    pk_t3_eq = "F1_scalar_eq::T3_joint::directed_vs_spp"
    pk_t3_sn = "F1_spp_vs_naive::T3_joint::spp_vs_naive"
    a(f"- **T3 (`complex − scalar`):** diff `{100*pt[pk_t3_eq]['mean_diff']:+.2f} pp`, 95% CI {fmt_ci_pp(pt[pk_t3_eq])} (excludes 0; scalar arm slightly higher), {fmt_paired(pt[pk_t3_eq], hf['F1_scalar_eq']['holm_wilcoxon_primary'][pk_t3_eq])}.")
    a(f"- **T3 (`scalar_phase_preserving_ctx` vs `scalar_real_naive_ctx`):** diff `{100*pt[pk_t3_sn]['mean_diff']:+.2f} pp`, {fmt_paired(pt[pk_t3_sn], hf['F1_spp_vs_naive']['holm_wilcoxon_primary'][pk_t3_sn])}.")
    a(f"- **`S9` scope note:** `Inst. Hop-Moment Gate Amp.` is `seq_scale × rel_gate` at the single sample preceding a hop (not time-integrated drive; omits `W` and projection). For `nofat` arms, `8.00` and `26.00` are assigned constants rather than measured values; because `nofat_8` delivers `8.0` from the first gated step (whereas the dwell timer ramps from `0` after `fatigue > {cfg['fat_rel_thresh']}`), hops fire earlier (`{t3['summary_all_seeds']['directed_ctx_nofat_8']['mean_hub_dwell_tu']['mean']:.2f}` vs `{t3['summary_all_seeds']['directed_ctx']['mean_hub_dwell_tu']['mean']:.2f} tu`). Because only constant levels `{{8.0, 26.0}}` were tested, this shows failure at the hop-moment amplitude rather than proving no constant drive could substitute.")
    a("")

    # 2.3 Test 4
    a(f"### 2.3 Test 4: Sustained Forward Cyclic Hopping (`301–320`, `n = {n_seeds}`, Distinct Homes: `{t4['n_distinct_homes']}/{n_seeds}`)")
    a("")
    a(f"| Arm (`301–320`, `n = {n_seeds}`) | Strict Joint ≥ 2 Rev (All / Distinct) | Reg / Mouth ≥ 2 Rev | Mean Fwd / Mouth Hops | Gated Peak Unit Amp (`g>0`, Rail Hits) | Paired vs `directed_cycle` |")
    a("|---|---:|---:|---:|---:|---|")
    t4_order = [
        ("directed_cycle", "ref"),
        ("scalar_phase_preserving_cycle", "F1_scalar_eq::T4_2rev::directed_vs_spp"),
        ("scalar_real_naive_cycle", "F1_core::T4_2rev::directed_cycle_vs_scalar_real_naive_cycle"),
        ("sym_edge", "F1_core::T4_2rev::directed_cycle_vs_sym_edge"),
        ("zero", "F1_core::T4_2rev::directed_cycle_vs_zero"),
        ("shuffled", "F1_core::T4_2rev::directed_cycle_vs_shuffled"),
    ]
    for cn, pk in t4_order:
        sa = t4["summary_all_seeds"][cn]
        sd = t4["summary_distinct_homes"][cn]
        pcol = f"ref (`{t4['n_distinct_homes']}/{n_seeds}` distinct)" if pk == "ref" else fmt_paired(pt[pk], hf[pk.split("::")[0]]["holm_wilcoxon_primary"][pk])
        a(
            f"| `{cn}` | {fmt_mean_sd_ci(sa['joint_ge_2rev_rate'])} / `{pct(sd['joint_ge_2rev_rate']['mean'])}` "
            f"| `{pct(sa['reg_ge_2rev_rate']['mean'])}` / `{pct(sa['mouth_ge_2rev_rate']['mean'])}` "
            f"| `{sa['mean_reg_fwd_hops']['mean']:.2f}` / `{sa['mean_mouth_fwd_hops']['mean']:.2f}` "
            f"| `{sa['gated_peak_unit_amp']:.3f}` (`{sa['total_rail_hits_hidden']}`) | {pcol} |"
        )
    a("")
    pk_t4_eq = "F1_scalar_eq::T4_2rev::directed_vs_spp"
    pk_t4_sn = "F1_spp_vs_naive::T4_2rev::spp_vs_naive"
    a(f"- **T4 (`complex − scalar`):** diff `{100*pt[pk_t4_eq]['mean_diff']:+.2f} pp`, 95% CI {fmt_ci_pp(pt[pk_t4_eq])}, {fmt_paired(pt[pk_t4_eq], hf['F1_scalar_eq']['holm_wilcoxon_primary'][pk_t4_eq])}.")
    a(f"- **T4 (`scalar_phase_preserving_cycle` vs `scalar_real_naive_cycle`):** diff `{100*pt[pk_t4_sn]['mean_diff']:+.2f} pp`, {fmt_paired(pt[pk_t4_sn], hf['F1_spp_vs_naive']['holm_wilcoxon_primary'][pk_t4_sn])}.")
    a("")
    a("---")
    a("")

    # Section 3: Falsifier 2
    a(f"## 3. Falsifier 2: `γ_f` Schedule-Band Sweep (`ln(1/θ_fast)/Δt`, `301–320`, `n = {n_seeds}`)")
    a("")
    a(f"The analytic walls follow directly from schedule arithmetic `ln(1/θ_fast)/Δt` with `θ_fast = {theta_fast}` (`ln = {ln_inv_theta:.3f}`): adjacent edges experience `Δt = (gap_steps + race_steps) · DT = {dt_adj_tu:.1f} tu` (`{gf_hi_calc:.3f} /tu`), and skip edges experience `Δt = {dt_adj_tu:.1f} + {dt_item_tu:.1f} = {dt_skip_tu:.1f} tu` (`{gf_lo_calc:.4f} /tu`). The **lower** wall moves with `gap_steps`, `race_steps`, `tune_steps`, `recall_steps`, and `ep_steps`; the **upper** wall moves only with `gap_steps` and `race_steps`; both move with `fast_floor`. This verifies trace decay against threshold on this training schedule rather than a substrate law; empirically, the sweep brackets the walls to `(0.11, 0.13)` and `(0.50, 0.75) /tu`, consistent with `({gf_lo_calc:.3f}, {gf_hi_calc:.3f}) /tu`.")
    a("")
    a("| `γ_f` (`/tu`) | Schedule-Band Position | Distinct Homes | `T2 fwd` Mean | `T2 skip (A→C)` All / Distinct | `T2 skip (B→D)` | `T2 rev` | `T2 Joint 7.5 tu` | `T2 Joint 12.0 tu` |")
    a("|---:|---|---:|---:|---:|---:|---:|---:|---:|")
    pos_map = {
        "0.10": f"Below lower wall (`< {gf_lo_calc:.4f}`)",
        "0.11": f"Just below lower wall (`< {gf_lo_calc:.4f}`)",
        "0.13": "Inside schedule band (d394 nominal)",
        "0.30": "Inside schedule band (mid-band)",
        "0.50": "Weight survives / fixed-drive rollout fails",
        "0.75": f"Above upper wall (`> {gf_hi_calc:.3f}`)",
    }
    for gf in f2["gamma_f_grid"]:
        gk = f"{gf:.2f}"
        gs = f2["summary"][gk]
        a(
            f"| `{gk}` | {pos_map[gk]} | `{f2_dist_counts[gk]}/{n_seeds}` | `{gs['fwd_mean']['mean']:.4f}` "
            f"| `{gs['skip_ac']['mean']:.4f}` / `{f2_dist_skips[gk]:.4f}` "
            f"| `{gs['skip_bd']['mean']:.4f}` | `{gs['rev_mean']['mean']:.4f}` "
            f"| `{pct(gs['joint_exact_7_5tu']['mean'])}` | `{pct(gs['joint_exact_12tu']['mean'])}` |"
        )
    a("")
    for pk in (
        "F2_band::skip_AC::gf0.10_vs_gf0.13",
        "F2_band::skip_AC::gf0.11_vs_gf0.13",
        "F2_band::T2_7_5tu::gf0.13_vs_gf0.75",
    ):
        a(f"- **`{pk}`:** diff `{pt[pk]['mean_diff']:+.4f}`, {fmt_paired(pt[pk], hf['F2_band']['holm_wilcoxon_primary'][pk])}.")
    a(f"- **Empirical caveats:** (1) The lower wall has **no functional T2 effect** (`J7.5 = {pct(f2['summary']['0.10']['joint_exact_7_5tu']['mean'])}` across `0.10–0.13`), and distinct-home seed `{s316_seed}` still shows `A→C = {s316_val:.4f}` at `0.13` (on colliding seed `{f2_col_seeds_by_gf['0.13']}`, `A→C` measures a 1-hop edge). (2) The preregistered upper-wall test (`0.13 vs 0.75` on `J7.5`) cannot locate `{gf_hi_calc:.3f} /tu` because fixed-drive (`seq_scale = {cfg['seq_scale']:.0f}`) rollout already drops to `{pct(f2['summary']['0.50']['joint_exact_7_5tu']['mean'])}` at `0.50`; the informative upper-wall datum is the descriptive weight decay `{f2['summary']['0.50']['fwd_mean']['mean']:.4f}` at `0.50` vs `{f2['summary']['0.75']['fwd_mean']['mean']:.4f}` at `0.75`.")
    a("")
    a("---")
    a("")

    # Section 4: Falsifier 3
    a(f"## 4. Falsifier 3: Continuous-Clock & Episode-Boundary Falsifier (`d394` §5.2 & `N4`, T2 Only, `301–320`, `n = {n_seeds}`)")
    a("")
    a(f"All `{len(f3s)}` conditions run 16-episode T2 training + 10-rollout evaluation (`roll_steps = 1600`). Teleport counts are measured on the trained organism and evaluation clone (max `{max_tele_c2_c4}` across `C2a–C4`); home probes run on separate clones that still call `set_pacemaker_phase`, and `C0`/`C1` additionally use protocol `pm_active = False` pauses during `run_iti` gaps, carving re-races, and `free_roll` gaps. **`C2b`, `C3b`, and `C4` also change `pm_gate_width` from `0.14` to `0.03`** (while keeping `pm_gate_thresh = {cfg['pm_gate_thresh']}` unscaled on the `5×` slower `200 tu` clock). Stimulus onset in `C2a–C4` remains phase-locked via `wait_for_pacemaker_window`. External `-8` clamps remain active in `run_gap` before every cue and carving re-race, and in `free_roll` (`run_gap(100)` + `wait_for_pacemaker_window(suppressed=True)`, ~`180 tu` before every `C3b` and `C4` rollout).")
    a("")
    a(f"| Condition (`301–320`, `n = {n_seeds}`) | Measured Teleports | Max Train Gate | `e2e max ΔC` vs `W=0` | Train ITI Lit Frac | Cross-Ep `D→A` Norm | Gate Open `tu` | `J7.5` / `J12` / `Jpg7.5` |")
    a("|---|---:|---:|---:|---:|---:|---:|---:|")
    for cn in (
        "C0_d394_scaffold",
        "C1_no_free_roll_clear",
        "C2a_cont_iti_suppressed_40tu",
        "C2b_cont_iti_suppressed_200tu",
        "C3a_cont_iti_unforced_40tu",
        "C3b_cont_iti_unforced_200tu",
        "C4_pm_rest_trough_200tu",
    ):
        cs = f3s[cn]
        lit_str = "n/a" if cn in ("C0_d394_scaffold", "C1_no_free_roll_clear") else f"`{pct(cs['mean_iti_lit_frac']['mean'])}`"
        a(
            f"| `{cn}` | `{cs['phase_teleports_total']}` | `{cs['max_gate_during_encode_ep_max']:.4f}` "
            f"| `{cs['e2e_C_max_diff_vs_zero']['mean']:.5f}` (max `{cs['e2e_C_max_diff_vs_zero']['max']:.5f}`) "
            f"| {lit_str} | `{cs['cross_ep_D_to_A_norm']['mean']:.4f}` "
            f"| `{cs['mean_first_gate_open_tu']['mean']:.2f}` "
            f"| `{pct(cs['joint_exact_7_5tu']['mean'])}` / `{pct(cs['joint_exact_12tu']['mean'])}` / `{pct(cs['joint_exact_post_gate_7_5tu']['mean'])}` |"
        )
    a("")
    for pk in hf["F3_clock"]["members"]:
        a(f"- **`{pk}`:** diff `{pt[pk]['mean_diff']:+.4f}`, {fmt_paired(pt[pk], hf['F3_clock']['holm_wilcoxon_primary'][pk])}.")
    c1t3 = f3["c1_t3_carryover_summary"]
    a(f"- **Degenerate/duplicate F3 tests:** Several `F3_clock` tests compare against controls that are `0` by construction (certifying nonzero values across seeds); `C2a_40tu_vs_C0` and `C2a_40tu_vs_C2b_200tu` are identical (`duplicate = {c2a_vs_c0_dup_c2b}`).")
    a(f"- **`C2b`/`C4` functional deficit (not just latency):** With `pm_gate_thresh` left at `{cfg['pm_gate_thresh']}` on a `5×` slower clock, the gate half-opens about `0.18–0.20 rad` past `π`, which is the `{f3s['C2b_cont_iti_suppressed_200tu']['mean_first_gate_open_tu']['mean']:.2f} tu` delay; a threshold scaled to the clock was not tried. Extending the scoring window by this delay still leaves a `{c2b_jpg_drop_pp:+.1f} pp` (`C2b`) / `{c4_jpg_drop_pp:+.1f} pp` (`C4`) post-gate deficit vs `C0` (`{pct(f3s['C2b_cont_iti_suppressed_200tu']['joint_exact_post_gate_7_5tu']['mean'])}` / `{pct(f3s['C4_pm_rest_trough_200tu']['joint_exact_post_gate_7_5tu']['mean'])}` vs `{pct(f3s['C0_d394_scaffold']['joint_exact_post_gate_7_5tu']['mean'])}`; `J12` `{pct(f3s['C2b_cont_iti_suppressed_200tu']['joint_exact_12tu']['mean'])}` / `{pct(f3s['C4_pm_rest_trough_200tu']['joint_exact_12tu']['mean'])}` vs `{pct(f3s['C0_d394_scaffold']['joint_exact_12tu']['mean'])}`, descriptive / untested; untested candidates include gate flickering at `pm_gate_width = 0.03` and initial-register decay during the `~6 tu` closed interval). Because `C2a`'s EP leak (`ΔC = {f3s['C2a_cont_iti_suppressed_40tu']['e2e_C_max_diff_vs_zero']['mean']:.4f}`) caused no measured T2 drop (`J7.5 = {pct(f3s['C2a_cont_iti_suppressed_40tu']['joint_exact_7_5tu']['mean'])}`, `J12 = {pct(f3s['C2a_cont_iti_suppressed_40tu']['joint_exact_12tu']['mean'])}`), this `200 tu` configuration (period `200 tu`, gate width `0.03`, threshold left at `{cfg['pm_gate_thresh']}`) is a net functional loss on T2.")
    a(f"- **`C4` honest classification:** `C4_pm_rest_trough_200tu` is a **protocol-tuned, pacemaker-phase-gated global clamp** (`-8.0` on `Φ_pm ∈ [4.20, 6.26] rad`, tuned on dev `101–105` into the unused protocol phase range), not an intrinsic rest state (`{pct(f3s['C4_pm_rest_trough_200tu']['mean_iti_lit_frac']['mean'])}` train ITI lit `≈` time spent lit before `4.20 rad`, estimated). `C4` gave `D→A` exactly `0` on `{c4_zero_da_n}/{n_seeds}` seeds vs nonzero `D→A` on `{c3b_nonzero_da_n}/{n_seeds}` seeds in `C3b` ({c4_wtl}). Purely local adaptation (`C4b_local_adapt`) failed on dev `101–105` and was excluded prior to lock.")
    a(f"- **`C1` structural insensitivity:** On T2, `ctx_gain = 0`, plasticity is off, and terminal `D` has no outgoing edge, making the {c0_c1_wtl} tie structurally guaranteed. Only the secondary T3 check is informative: `C0_clear = {pct(c1t3['C0_clear']['mean'], 2)}`, `C1_no_clear_chained = {pct(c1t3['C1_no_clear_chained']['mean'], 2)}` ({fmt_paired(pt['secondary::C1_T3_joint::C0_clear_vs_C1_chained'])}), `C1_no_clear_with_iti = {pct(c1t3['C1_no_clear_with_iti']['mean'], 2)}` ({fmt_paired(pt['secondary::C1_T3_joint::C0_clear_vs_C1_with_iti'])}).")
    a("")
    a("---")
    a("")

    # Section 5: Falsifier 4
    a(f"## 5. Falsifier 4: Mouth-in-Gap (`S2`) & Upstream Collision Fix (`S10`) (`301–320`, `n = {n_seeds}`)")
    a("")
    a("### 5.1 `S2`: `clear_mouth_in_gap` Ablation")
    a("")
    a(f"| Setting (`301–320`, `n = {n_seeds}`) | `T2 Joint 7.5 tu` | `T2 Joint 12.0 tu` | `T2 max_rev` | `T2 skip (A→C)` | `T3 Joint Both` | `T4 Joint ≥ 2 Rev` |")
    a("|---|---:|---:|---:|---:|---:|---:|")
    for ck in ("clear_mouth_false", "clear_mouth_true"):
        ms = f4["s2_mouth_in_gap_summary"][ck]
        a(
            f"| `{ck}` | `{pct(ms['t2_joint_7_5tu']['mean'])}` | `{pct(ms['t2_joint_12tu']['mean'])}` "
            f"| `{ms['t2_max_rev_norm']['mean']:.4f}` | `{ms['t2_skip_ac_norm']['mean']:.4f}` "
            f"| `{pct(ms['t3_joint_exact_both']['mean'], 2)}` | `{pct(ms['t4_joint_ge_2rev_rate']['mean'])}` |"
        )
    a("")
    for pk in s2_keys:
        a(f"- **`{pk}`:** diff `{100*pt[pk]['mean_diff']:+.2f} pp`, 95% CI {fmt_ci_pp(pt[pk], dec=2)}, {fmt_paired(pt[pk], hf['F4_s2_s10']['holm_wilcoxon_primary'][pk])}.")
    a(f"- **`S2` caveat:** Baseline `T2 max_rev` is already near zero (`{f4['s2_mouth_in_gap_summary']['clear_mouth_false']['t2_max_rev_norm']['mean']:.4f}`), creating a floor effect that cannot test the residual-reverse-edge hypothesis; furthermore, the direction of `clear_mouth_true` is consistently negative across all three tasks (T3 95% CI {fmt_ci_pp(pt['F4_s2_s10::S2_T3_joint::clear_mouth_true_vs_false'], dec=2)}).")
    a("")
    a(f"### 5.2 `S10`: `rerace_match_retry` & `accept_bar = 0.65` Across `{s10_tot}` Task Draws (`{n_seeds}` Seeds × `3` Tasks; `{s10_variant_task_draws}` Variant×Task Draws)")
    a("")
    a(f"| Variant (`301–320`, `n = {n_seeds}`) | `T2` Distinct | `T3` Distinct | `T4` Distinct | Total Distinct (`/{s10_tot}`) | Retry Triggers (`T2/T3/T4`) | `t3_carved_new` Dist. | `T3 Joint Both` |")
    a("|---|---:|---:|---:|---:|---:|---|---:|")
    for vn in ("baseline_v21", "fix_logic_only_bar50", "fix_logic_plus_bar65"):
        vs = s10s[vn]
        a(
            f"| `{vn}` | `{vs['t2_distinct_count']}/{n_seeds}` | `{vs['t3_distinct_count']}/{n_seeds}` "
            f"| `{vs['t4_distinct_count']}/{n_seeds}` | `{vs['total_distinct_of_3n']}/{s10_tot}` "
            f"| `{vs['t2_rerace_match_retry_total']}/{vs['t3_rerace_match_retry_total']}/{vs['t4_rerace_match_retry_total']}` "
            f"| `{s10_carved_dists[vn]}` | {fmt_mean_sd_ci(vs['t3_joint_exact_both'], dec=2)} |"
        )
    a("")
    pk_s10 = "F4_s2_s10::S10_T3_joint::bar65_fix_vs_baseline"
    a(f"- **`{pk_s10}`:** diff `{100*pt[pk_s10]['mean_diff']:+.2f} pp`, 95% CI {fmt_ci_pp(pt[pk_s10], dec=2)}, {fmt_paired(pt[pk_s10], hf['F4_s2_s10']['holm_wilcoxon_primary'][pk_s10])}.")
    a("- **Exact `S10` mechanism & factual accounting:**")
    a(f"  1. The `rerace_match_retry` branch fired **`{s10_total_retries}` triggers in `{s10_variant_task_draws}` variant×task draws** (and `{b0_retry_total}` triggers across `{n_seeds}` seeds in Block 0), so the retry-logic fix was **never exercised** (`fix_logic_only_bar50` is identical to `baseline_v21`, and `fix_logic_plus_bar65` is identical to `accept_bar = 0.65` alone).")
    a(f"  2. Observed baseline collisions (`T2: {s10_t2_col_seeds}`, `T3: {s10_t3_col_seeds}`, `T4: {s10_t4_col_seeds}`) were **false accepts on the first race at `accept_bar = 0.50`**: every baseline T3 collision coincided with `t3_carved_new < 5` (`{s10_t3_under_carved_seeds}`), and seed `303` in Block 0 carved `{b0_seed303_carved[0]}` registers for `4` cues with `0` retries.")
    a(f"  3. The `{pt[pk_s10]['wins']}` T3 wins under `accept_bar = 0.65` are seeds **`{s10_t3_win_seed_list}`**: only `{len(s10_t3_col_seeds)}` baseline collisions were in T3 (`{s10_t3_col_seeds}`), while seed `{s10_t3_non_col_rescued}` had distinct homes at baseline (showing the distinct-homes probe misses some baseline failures). Of the `{s10_t3_non_col_n}` non-colliding T3 seeds, `{s10_t3_non_colliding_ties}` tied identically.")
    a(f"  4. `t3_carved_new` under `accept_bar = 0.65` is `{s10_carved_dists['fix_logic_plus_bar65']}` (zero over-splitting in T3). Latent code defect disclosed: both the unused-register search and the retry fallback in `seq_organism_v2_2.py` take `argmax` after `-10` suppression without asserting the winner is actually unused.")
    a("")
    a("---")
    a("")

    # Section 6: Per-Seed Breakdown
    a(f"## 6. Per-Seed Preregistered Breakdown (`301–320`, All `{n_seeds}` Fresh Seeds)")
    a("")
    a("| Seed | T2 Dist (`dir / spp / naive` `7.5 tu`) | T3 Dist (`dir / spp / nf8`) | T4 Dist (`dir / spp / naive` `≥2r`) | `C2a` `dC` | `C2b` `dC` | `C3b` `D→A` | `C4` `D→A` |")
    a("|---|---:|---:|---:|---:|---:|---:|---:|")
    for idx in range(n_seeds):
        r2 = t2["per_seed"][idx]
        r3 = t3["per_seed"][idx]
        r4 = t4["per_seed"][idx]
        rf3 = f3["per_seed"][idx]["t2_conditions"]
        sd = r2["seed"]
        a(
            f"| `{sd}` | `{r2['distinct_homes']}` (`{pct(r2['conditions']['directed_complex']['joint_exact_7_5tu'],0)}` / `{pct(r2['conditions']['scalar_phase_preserving']['joint_exact_7_5tu'],0)}` / `{pct(r2['conditions']['scalar_real_naive']['joint_exact_7_5tu'],0)}`) "
            f"| `{r3['distinct_homes']}` (`{pct(r3['conditions']['directed_ctx']['joint_exact_both'],0)}` / `{pct(r3['conditions']['scalar_phase_preserving_ctx']['joint_exact_both'],0)}` / `{pct(r3['conditions']['directed_ctx_nofat_8']['joint_exact_both'],0)}`) "
            f"| `{r4['distinct_homes']}` (`{pct(r4['conditions']['directed_cycle']['joint_ge_2rev_rate'],0)}` / `{pct(r4['conditions']['scalar_phase_preserving_cycle']['joint_ge_2rev_rate'],0)}` / `{pct(r4['conditions']['scalar_real_naive_cycle']['joint_ge_2rev_rate'],0)}`) "
            f"| `{rf3['C2a_cont_iti_suppressed_40tu']['e2e_C_max_diff_vs_zero']:.4f}` "
            f"| `{rf3['C2b_cont_iti_suppressed_200tu']['e2e_C_max_diff_vs_zero']:.4f}` "
            f"| `{rf3['C3b_cont_iti_unforced_200tu']['cross_ep_D_to_A_norm']:.3f}` "
            f"| `{rf3['C4_pm_rest_trough_200tu']['cross_ep_D_to_A_norm']:.3f}` |"
        )
    a("")
    a("---")
    a("")

    # Section 7: Dev Verification, Determinism & Artifact Manifest
    a("## 7. Dev Verification (`101–105`), Determinism, Actual Loaded Modules (`P2`) & SHA-256 Manifest")
    a("")
    d_t2 = dv["f1_t2_chain"]["summary_all_seeds"]
    d_t3 = dv["f1_t3_context_and_s9_nofat"]["summary_all_seeds"]
    d_t4 = dv["f1_t4_cyclic"]["summary_all_seeds"]
    d_f3 = dv["f3_continuous_clock"]["summary_all_seeds"]
    a(f"- **Dev verification (`{dv['seeds'][0]}–{dv['seeds'][-1]}`, `n = {dv['n_seeds']}`, runtime `{dv['runtime_seconds']:.1f}s`):** T2 `7.5 tu` `dir/spp/naive = {pct(d_t2['directed_complex']['joint_exact_7_5tu']['mean'])} / {pct(d_t2['scalar_phase_preserving']['joint_exact_7_5tu']['mean'])} / {pct(d_t2['scalar_real_naive']['joint_exact_7_5tu']['mean'])}`; T3 `dir/spp/nf8 = {pct(d_t3['directed_ctx']['joint_exact_both']['mean'])} / {pct(d_t3['scalar_phase_preserving_ctx']['joint_exact_both']['mean'])} / {pct(d_t3['directed_ctx_nofat_8']['joint_exact_both']['mean'])}`; T4 `dir/spp/naive = {pct(d_t4['directed_cycle']['joint_ge_2rev_rate']['mean'])} / {pct(d_t4['scalar_phase_preserving_cycle']['joint_ge_2rev_rate']['mean'])} / {pct(d_t4['scalar_real_naive_cycle']['joint_ge_2rev_rate']['mean'])}`; `C2a e2e ΔC = {d_f3['C2a_cont_iti_suppressed_40tu']['e2e_C_max_diff_vs_zero']['mean']:.4f}`, `C2b e2e ΔC = {d_f3['C2b_cont_iti_suppressed_200tu']['e2e_C_max_diff_vs_zero']['max']:.6f}`, `C3b D→A = {d_f3['C3b_cont_iti_unforced_200tu']['cross_ep_D_to_A_norm']['mean']:.4f}`, `C4 D→A = {d_f3['C4_pm_rest_trough_200tu']['cross_ep_D_to_A_norm']['max']:.4f}`.")
    a(f"- **Bit-exact determinism (`determinism_check.json`):** Independent full rerun of fresh seed `{det_doc['seed_tested']}` matched `results_fresh_shard_0_of_2.json` bit-for-bit across all `{n_eval_blocks}` evaluation blocks (`bit_exact_match = {det_doc['bit_exact_match']}`). Reconstructed rerun command logged in [`AUDIT_MANIFEST.json`](file://{OUT_DIR}/AUDIT_MANIFEST.json).")
    a(f"- **Actual loaded non-stdlib/non-site modules (`P2`, runtime import trace from `OUT_DIR`, `HEAD = {p2['upstream_head_commit_at_report_time']}`, all `lm_core/organism` modules byte-identical to `foundation-organism` = `{p2['all_loaded_organism_modules_byte_identical_to_foundation_organism']}`):**")
    a("")
    a("| Loaded Module | Resolved Path | SHA-256 Digest |")
    a("|---|---|---|")
    for entry in p2["actual_loaded_non_stdlib_modules"]:
        a(f"| `{entry['module']}` | `{entry['path']}` | `{entry['sha256']}` |")
    a("")
    a("- **Workspace artifact SHA-256 manifest** (note: `seq_organism_v2_2.py`, `run_v2_2.py`, and `results_dev.json` were hashed at lock time in `PREREG_LOCK.json`; dev-script hashes `dev_explore_v2_2.py` and `dev_diag_c2_c4_s10.py` were recorded at report time):")
    a("")
    a("| Artifact File | SHA-256 Digest |")
    a("|---|---|")
    manifest_files = [
        "seq_organism_v2_2.py",
        "run_v2_2.py",
        "PREREG_LOCK.json",
        "dev_explore_v2_2.py",
        "dev_diag_c2_c4_s10.py",
        "results_dev.json",
        "results_fresh_shard_0_of_2.json",
        "results_fresh_shard_1_of_2.json",
        "results_fresh.json",
        "determinism_check.json",
        "generate_report.py",
    ]
    for fn in manifest_files:
        p = OUT_DIR / fn
        if p.exists():
            a(f"| [`{fn}`](file://{p}) | `{sha256_file(p)}` |")
    a("")

    crosscheck_extract = {
        "version": "track_e_wseq_v2_2_round2_final_crosscheck_extract",
        "locked_files_sha256_invariance": {
            fn: sha256_file(OUT_DIR / fn)
            for fn in (
                "seq_organism_v2_2.py", "run_v2_2.py", "PREREG_LOCK.json",
                "results_dev.json", "results_fresh_shard_0_of_2.json",
                "results_fresh_shard_1_of_2.json", "results_fresh.json",
                "determinism_check.json", "dev_explore_v2_2.py", "dev_diag_c2_c4_s10.py",
            )
        },
        "independent_verification_summary": {
            "imports_from_run_v2_2": False,
            "total_independent_checks_passed": ver["total_independent_checks_passed"],
            "preregistered_paired_tests_verified": ver["preregistered_paired_tests_verified"],
            "total_paired_tests_verified": ver["total_paired_tests_verified"],
            "shard_block_comparisons_passed": ver["shard_block_comparisons_passed"],
        },
        "schedule_band_derived_from_config": {
            "dt_adj_tu": dt_adj_tu,
            "dt_item_tu": dt_item_tu,
            "dt_skip_tu": dt_skip_tu,
            "fast_floor": theta_fast,
            "gamma_f_lower_wall_per_tu": round(gf_lo_calc, 6),
            "gamma_f_upper_wall_per_tu": round(gf_hi_calc, 6),
        },
        "p1_seed_freshness": p1,
        "p2_dependency_provenance": p2,
        "f1_scalar_eq_95ci_pp": {
            k: {
                "mean_diff_pp": round(100.0 * pt[k]["mean_diff"], 4),
                "ci95_low_pp": round(100.0 * pt[k]["ci95_diff_low"], 4),
                "ci95_high_pp": round(100.0 * pt[k]["ci95_diff_high"], 4),
                "raw_wilc_p": pt[k]["exact_wilcoxon_p_two_sided"],
                "holm_wilc_p": hf["F1_scalar_eq"]["holm_wilcoxon_primary"][k]["holm_adj_p"],
                "raw_sign_p": pt[k]["exact_sign_p_two_sided"],
            }
            for k in f1_eq_keys
        },
        "s10_audit_extract": {
            "total_retry_triggers_in_180_variant_task_draws": s10_total_retries,
            "variant_task_draws_denominator": s10_variant_task_draws,
            "block0_retry_triggers_across_20_seeds": b0_retry_total,
            "t3_carved_new_distributions": s10_carved_dists,
            "t3_under_carved_seeds_eq_collisions": (s10_t3_under_carved_seeds == s10_t3_col_seeds),
            "t3_differing_seeds": s10_t3_diff_seeds,
            "t3_baseline_colliding_seeds": s10_t3_col_seeds,
            "t2_baseline_colliding_seeds": s10_t2_col_seeds,
            "t4_baseline_colliding_seeds": s10_t4_col_seeds,
            "t3_non_colliding_seeds_tied": s10_t3_non_colliding_ties,
            "t3_non_colliding_seeds_total": s10_t3_non_col_n,
        },
        "f2_gamma_f_distinct_homes_and_skips": {
            gk: {"n_distinct": f2_dist_counts[gk], "n_seeds": n_seeds, "skip_ac_distinct_mean": round(f2_dist_skips[gk], 6)}
            for gk in f2_dist_counts
        },
        "independent_paired_tests_all_37": ver["independent_paired_results"],
        "independent_holm_families_all_6": ver["independent_holm_results"],
    }
    return "\n".join(lines) + "\n", crosscheck_extract


def main():
    lock = json.loads((OUT_DIR / "PREREG_LOCK.json").read_text())
    dev_doc = json.loads((OUT_DIR / "results_dev.json").read_text())
    fresh_doc = json.loads((OUT_DIR / "results_fresh.json").read_text())
    det_doc = json.loads((OUT_DIR / "determinism_check.json").read_text())

    p1 = run_p1_seed_freshness_check(fresh_doc["results"]["seeds"])
    p2 = run_p2_dependency_provenance(fresh_doc, lock)
    ver = verify_all_independent(lock, dev_doc, fresh_doc, det_doc, p1, p2)
    md, crosscheck_extract = build_report(lock, dev_doc, fresh_doc, det_doc, ver, p1, p2)

    lint_errs = lint_markdown_tables(md)
    if lint_errs:
        raise RuntimeError(f"MARKDOWN LINT FAILED ({len(lint_errs)} errors):\n" + "\n".join(lint_errs))

    report_path = OUT_DIR / "REPORT.md"
    report_path.write_text(md)
    report_sha = sha256_file(report_path)

    extract_path = OUT_DIR / "audit_crosscheck_extract.json"
    extract_path.write_text(json.dumps(crosscheck_extract, indent=2) + "\n")

    manifest_files = [
        "seq_organism_v2_2.py",
        "run_v2_2.py",
        "PREREG_LOCK.json",
        "dev_explore_v2_2.py",
        "dev_diag_c2_c4_s10.py",
        "results_dev.json",
        "results_fresh_shard_0_of_2.json",
        "results_fresh_shard_1_of_2.json",
        "results_fresh.json",
        "determinism_check.json",
        "generate_report.py",
        "audit_crosscheck_extract.json",
        "REPORT.md",
    ]
    manifest = {
        "version": "track_e_wseq_v2_2_audit_manifest_r2_final",
        "prereg_locked_at_utc": lock["locked_at_utc"],
        "prereg_lock_status": "locally_self_attested_until_git_commit",
        "dev_script_hashes_recorded_at": "report_time_not_lock_time",
        "independent_checks_passed": ver["total_independent_checks_passed"],
        "preregistered_paired_tests_independently_verified": ver["preregistered_paired_tests_verified"],
        "total_paired_tests_independently_verified": ver["total_paired_tests_verified"],
        "shard_block_comparisons_passed": ver["shard_block_comparisons_passed"],
        "markdown_table_lint_errors": len(lint_errs),
        "seed_301_bit_exact_determinism": det_doc["bit_exact_match"],
        "determinism_rerun_command_reconstructed": DETERMINISM_COMMAND_RECONSTRUCTED,
        "p1_seed_freshness": p1,
        "p2_dependency_provenance": p2,
        "sha256": {fn: sha256_file(OUT_DIR / fn) for fn in manifest_files if (OUT_DIR / fn).exists()},
    }
    manifest_path = OUT_DIR / "AUDIT_MANIFEST.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    print(
        f"INDEP_CHECKS={ver['total_independent_checks_passed']} "
        f"PAIRED_VERIFIED={ver['preregistered_paired_tests_verified']}/{ver['preregistered_paired_tests_verified']}(+{ver['total_paired_tests_verified']-ver['preregistered_paired_tests_verified']}sec) "
        f"SHARD_BLOCKS={ver['shard_block_comparisons_passed']} "
        f"P1_OK={p1['verified_no_structured_or_json_plaintext_overlap']} "
        f"P2_ALL_INT2={p2['all_loaded_lm_core_from_integrate2']} "
        f"P2_SIB_IDENT={p2['all_loaded_organism_modules_byte_identical_to_foundation_organism']} "
        f"LINT_ERRORS={len(lint_errs)} "
        f"REPORT_SHA256={report_sha} EXIT=0"
    )


if __name__ == "__main__":
    main()
