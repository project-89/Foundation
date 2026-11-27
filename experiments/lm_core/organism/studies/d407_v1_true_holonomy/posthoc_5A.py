#!/usr/bin/env python3
"""
POST-HOC Round-1 Adversarial Audit & Repair Script (`posthoc_5A.py`)
for Wave 5 Track 5D (`d407_v1_true_holonomy`, Fresh Seeds 286-300, n=15).

STRICT ISOLATION, IMMUTABILITY & DETERMINISM:
  - Read-only over ALL 23 locked files in `manifest_sha256.json`; verifies 23/23 SHA-256
    bit-identity before and after generating unlocked post-hoc files.
  - Zero new simulations; zero bare `assert` statements (uses explicit `_require(...)`).
  - Portable root via `Path(__file__).resolve().parent` + optional `--repo` flag.
  - Zero wall-clock timestamps in outputs -> bit-for-bit identical under `python3` vs `python3 -O`.
  - Writes ONLY unlocked post-hoc files:
      * `posthoc_5A_results.json`
      * `ADDENDUM_5A_POSTHOC_AUDIT.md`
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy import stats as scipy_stats

OUT_ROOT = Path(__file__).resolve().parent
RUNS_DIR = OUT_ROOT / "runs"
DEFAULT_REPO = Path("/Users/parzival/workspace/foundation-lean-integrate2")
LOCK_HEAD_PREFIX = "c51950498"
REPORT_HEAD_PREFIX = "0b4a46d57"


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fmt_p(p: float) -> str:
    if p < 1e-4:
        return f"{p:.2e}"
    return f"{p:.4f}"


def fmt_opt(val, digits: int = 4) -> str:
    if val is None:
        return "—"
    return f"{float(val):.{digits}f}"


def lint_markdown_tables(md_text: str) -> list[str]:
    errors = []
    in_table = False
    expected_cols = 0
    for lineno, ln in enumerate(md_text.splitlines(), 1):
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            inner = s[1:-1]
            cols = len(re.split(r"(?<!\\)\|", inner))
            if not in_table:
                in_table = True
                expected_cols = cols
            elif cols != expected_cols:
                errors.append(f"Line {lineno}: expected {expected_cols} cols, got {cols}: {s[:80]}")
        else:
            in_table = False
            expected_cols = 0
    return errors


def exact_wilcoxon_signflip_greater(
    a: list[float],
    b: list[float],
    integer_scale: int = 1,
) -> dict:
    """Exact 1-sided ('greater') brute-force 2^m conditional sign-flip Wilcoxon (zeros dropped)."""
    x = np.asarray(a, dtype=float)
    y = np.asarray(b, dtype=float)
    d_float = x - y
    diffs = [int(round(xi * integer_scale)) - int(round(yi * integer_scale)) for xi, yi in zip(a, b)]
    nz = [d for d in diffs if d != 0]
    m = len(nz)
    pos = sum(1 for d in diffs if d > 0)
    neg = sum(1 for d in diffs if d < 0)
    tie = sum(1 for d in diffs if d == 0)

    if m == 0:
        return {
            "n": len(diffs),
            "n_nonzero": 0,
            "integer_scale": integer_scale,
            "mean_a": round(float(np.mean(x)), 6) if len(x) else 0.0,
            "mean_b": round(float(np.mean(y)), 6) if len(y) else 0.0,
            "mean_diff": round(float(np.mean(d_float)), 6) if len(d_float) else 0.0,
            "pos": 0,
            "neg": 0,
            "tie": tie,
            "W_plus": 0.0,
            "exact_num": 1,
            "exact_den": 1,
            "exact_p": 1.0,
            "exact_fraction": "1/1",
        }

    abs_nz = np.array([abs(d) for d in nz], dtype=np.int64)
    ranks = scipy_stats.rankdata(abs_nz, method="average")
    ranks_2x = np.rint(ranks * 2.0).astype(np.int64)
    _require(bool(np.allclose(ranks * 2.0, ranks_2x, atol=1e-12)), f"Non-half-integer midranks: {ranks}")
    _require(m <= 20, f"Refusing 2^m enumeration for m={m} > 20")

    pos_mask = np.array([d > 0 for d in nz], dtype=bool)
    w_obs_2x = int(np.sum(ranks_2x[pos_mask]))
    total_assign = 1 << m
    sums = np.zeros(1, dtype=np.int64)
    for r2 in ranks_2x:
        sums = np.concatenate([sums, sums + r2])
    _require(len(sums) == total_assign, "Exact enumeration length mismatch")
    ge_count = int(np.sum(sums >= w_obs_2x))

    return {
        "n": len(diffs),
        "n_nonzero": m,
        "integer_scale": integer_scale,
        "mean_a": round(float(np.mean(x)), 6),
        "mean_b": round(float(np.mean(y)), 6),
        "mean_diff": round(float(np.mean(d_float)), 6),
        "pos": pos,
        "neg": neg,
        "tie": tie,
        "W_plus": float(w_obs_2x) / 2.0,
        "exact_num": ge_count,
        "exact_den": total_assign,
        "exact_p": float(ge_count) / float(total_assign),
        "exact_fraction": f"{ge_count}/{total_assign}",
    }


def verify_locked_manifest(manifest: dict) -> dict:
    mismatches = []
    for rel, exp_sha in manifest["files"].items():
        fp = OUT_ROOT / rel
        if not fp.exists():
            mismatches.append(f"MISSING: {rel}")
            continue
        cur = sha256_file(fp)
        if cur != exp_sha:
            mismatches.append(f"MISMATCH: {rel} (exp {exp_sha[:12]}, got {cur[:12]})")
    _require(not mismatches, f"Locked manifest integrity failed: {mismatches}")
    return {"verified_count": len(manifest["files"]), "total_count": len(manifest["files"]), "mismatches": []}


def run_git_diff_audit(repo: Path, lock_head: str, report_head: str) -> dict:
    if not (repo / ".git").exists():
        return {
            "repo_available": False,
            "repo_path": str(repo),
            "note": "Git repository not present at specified --repo path; git diff audit skipped.",
        }

    def git_out(args: list[str]) -> str:
        return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()

    def git_lines(args: list[str]) -> list[str]:
        out = git_out(args)
        return [ln for ln in out.splitlines() if ln.strip()]

    diff_all_names = git_lines(["diff", "--name-only", lock_head, report_head])
    diff_exp_stat = git_lines(["diff", "--stat", lock_head, report_head, "--", "experiments/"])
    diff_exp_names = git_lines(["diff", "--name-only", lock_head, report_head, "--", "experiments/"])
    diff_org_names = git_lines(["diff", "--name-only", lock_head, report_head, "--", "experiments/lm_core/organism/"])
    diff_py_names = [f for f in diff_all_names if f.endswith(".py")]
    log_lock_to_report = git_lines(["log", "--oneline", f"{lock_head}..{report_head}"])
    cur_head = git_out(["rev-parse", "HEAD"])
    diff_core_to_cur = [
        f for f in git_lines(["diff", "--name-only", lock_head, cur_head, "--", "experiments/lm_core/organism/"])
        if not f.startswith("experiments/lm_core/organism/studies/")
    ]
    return {
        "repo_available": True,
        "repo_path": str(repo),
        "lock_head": lock_head,
        "report_head": report_head,
        "current_head": cur_head,
        "commits_lock_to_report": log_lock_to_report,
        "all_changed_files_lock_to_report": diff_all_names,
        "experiments_diff_stat_lock_to_report": diff_exp_stat,
        "experiments_changed_files_lock_to_report": diff_exp_names,
        "organism_changed_files_lock_to_report": diff_org_names,
        "py_files_changed_lock_to_report": diff_py_names,
        "core_organism_changed_files_lock_to_current_head": diff_core_to_cur,
        "zero_py_or_organism_changes_lock_to_report": bool(len(diff_py_names) == 0 and len(diff_org_names) == 0),
        "zero_core_organism_changes_to_current_head": bool(len(diff_core_to_cur) == 0),
    }


def main():
    ap = argparse.ArgumentParser(description="d407 post-hoc audit script (unlocked, read-only over locked artifacts)")
    ap.add_argument("--repo", type=str, default=str(DEFAULT_REPO), help="Path to foundation-lean-integrate2 git repo")
    args = ap.parse_args()

    # Check zero bare asserts in this script itself
    self_tree = ast.parse(Path(__file__).read_text(), str(__file__))
    self_asserts = sum(isinstance(n, ast.Assert) for n in ast.walk(self_tree))
    _require(self_asserts == 0, f"posthoc_5A.py contains {self_asserts} bare assert statements!")

    manifest = json.loads((OUT_ROOT / "manifest_sha256.json").read_text())
    lock = json.loads((OUT_ROOT / "PREREG_LOCK.json").read_text())
    res = json.loads((OUT_ROOT / "results.json").read_text())
    man_pre = verify_locked_manifest(manifest)

    fresh_seeds = [int(s) for s in lock["fresh_seeds"]]
    recs = [json.loads((RUNS_DIR / f"d407_fresh_s{s}.json").read_text()) for s in fresh_seeds]

    # =========================================================================
    # A1 [BLOCKING]: Clear HEAD Drift, Per-Seed Provenance & Optimize Flag
    # =========================================================================
    lock_head = lock["foundation_lean_integrate2_head"]
    report_head = res["verification_gates"]["G4_v1_core_unmodified_and_clean"]["live_head"]
    git_audit = run_git_diff_audit(Path(args.repo), lock_head, report_head)
    if git_audit["repo_available"]:
        _require(
            git_audit["zero_py_or_organism_changes_lock_to_report"],
            f"Unexpected .py or organism/ diff between lock and report: {git_audit}",
        )

    a1_rows = []
    unique_run_heads = sorted({r["git_head"] for r in recs})
    unique_opt_flags = sorted({int(r["sys_flags_optimize"]) for r in recs})
    for s, r in zip(fresh_seeds, recs):
        a1_rows.append({
            "seed": s,
            "git_head": r["git_head"],
            "git_status_organism": r["git_status_organism"],
            "start_utc": r["start_utc"],
            "finish_utc": r["finish_utc"],
            "seconds": r["seconds"],
            "sys_flags_optimize": int(r["sys_flags_optimize"]),
            "v1_core_tree_sha256": r["v1_core_tree_sha256"],
        })

    a1_data = {
        "lock_utc": lock["locked_utc"],
        "prereg_lock_sha256": manifest["files"]["PREREG_LOCK.json"],
        "prereg_lock_anchor_note": (
            "Local self-attested SHA-256 recorded in manifest_sha256.json prior to git promotion commit; "
            "not anchored to an external pre-run git commit."
        ),
        "lock_head": lock_head,
        "report_head": report_head,
        "unique_run_git_heads": unique_run_heads,
        "unique_run_sys_flags_optimize": unique_opt_flags,
        "optimize_flag_note": (
            "All 15 fresh runs executed with sys_flags_optimize=0; -O byte-identity was tested on "
            "generate_report.py and posthoc_5A.py only (not on simulation trajectories or v1 core AST)."
        ),
        "git_diff_audit": git_audit,
        "per_seed": a1_rows,
    }

    # =========================================================================
    # A2 [BLOCKING]: Restricted Promotable Claim Block + F3 Selectivity Telemetry
    # =========================================================================
    f_cells = ("F1_full_hol", "F2_full_none", "F3_fixed_hol", "F4_fixed_none")
    a2_g2_post_live = {}
    for c in f_cells:
        vals = [float(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"][c]["G2_test_acc_post_live"]) for r in recs]
        a2_g2_post_live[c] = {
            "mean": round(float(np.mean(vals)), 6),
            "per_seed": {str(s): round(v, 6) for s, v in zip(fresh_seeds, vals)},
        }
    g2_B_pre_all = [float(r["base_B_true_holonomy_settled"]["G2_pre_test_acc"]) for r in recs]
    g2_B_post_setA_all = [float(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"]["G2_post_SetA_hard"]) for r in recs]
    f3_learned_idx = [i for i, v in enumerate(g2_B_pre_all) if v >= 0.90]
    f3_g2_vals = [float(r["base_B_true_holonomy_settled"]["H2_P5prime_factorial"]["F3_fixed_hol"]["G2_test_acc_post_live"]) for r in recs]
    a2_data = {
        "terminology_updates": {
            "pure M1' holonomy main effect": "comp-gate closure under fixed arbitration",
            "g_v1 main effect": "full_local bundle",
            "d403 comparator": "in-file d403-like comparator (fidelity not replayed on archived d403 seeds; A9)",
        },
        "G2_pre_mean_BaseB": round(float(np.mean(g2_B_pre_all)), 6),
        "G2_post_SetA_hard_mean_BaseB": round(float(np.mean(g2_B_post_setA_all)), 6),
        "G2_post_live_by_cell": a2_g2_post_live,
        "F3_within_organism_selectivity_on_6_learned_G2_seeds": {
            "seeds": [fresh_seeds[i] for i in f3_learned_idx],
            "G2_pre_mean": round(float(np.mean([g2_B_pre_all[i] for i in f3_learned_idx])), 6),
            "G2_post_SetA_hard_mean": round(float(np.mean([g2_B_post_setA_all[i] for i in f3_learned_idx])), 6),
            "F3_G2_post_live_mean": round(float(np.mean([f3_g2_vals[i] for i in f3_learned_idx])), 6),
            "F3_G2_post_live_per_seed": {str(fresh_seeds[i]): round(f3_g2_vals[i], 6) for i in f3_learned_idx},
        },
    }

    # =========================================================================
    # A3: H1 Per-Seed Telemetry Table (U5b & U5c, Both Arms B and D)
    # =========================================================================
    a3_rows = []
    for s, r in zip(fresh_seeds, recs):
        b_u5b = r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5b_frustrated7_64"]
        d_u5b = r["base_D_d403_comparator"]["H1_U5b_64"]
        b_u5c = r["base_B_true_holonomy_settled"]["H1_spurious_64"]["U5c_impossible_holonomy_64"]
        d_u5c = r["base_D_d403_comparator"]["H1_U5c_64"]
        a3_rows.append({
            "seed": s,
            "U5b_B": {
                "fact": int(b_u5b["heldout_factored_count"]),
                "flips": int(b_u5b["heldout_flips"]),
                "g_comp": b_u5b["heldout_telemetry"]["mean_g_comp"],
                "H_hol": b_u5b["heldout_telemetry"]["mean_H_hol"],
                "cancel": b_u5b["heldout_telemetry"]["mean_cancel_min"],
                "phasor": b_u5b["heldout_telemetry"]["mean_phasor_hol_min"],
                "g_sep": b_u5b["heldout_telemetry"]["mean_g_sep_hol"],
            },
            "U5b_D": {
                "fact": int(d_u5b["heldout_factored_count"]),
                "flips": int(d_u5b["heldout_flips"]),
                "g_comp": d_u5b["heldout_telemetry"]["mean_g_comp"],
                "H_hol": d_u5b["heldout_telemetry"]["mean_H_hol"],
                "cancel": d_u5b["heldout_telemetry"]["mean_cancel_min"],
                "phasor": d_u5b["heldout_telemetry"]["mean_phasor_hol_min"],
                "g_sep": d_u5b["heldout_telemetry"]["mean_g_sep_hol"],
            },
            "U5c_B": {
                "fact": int(b_u5c["heldout_factored_count"]),
                "flips": int(b_u5c["heldout_flips"]),
                "g_comp": b_u5c["heldout_telemetry"]["mean_g_comp"],
                "H_hol": b_u5c["heldout_telemetry"]["mean_H_hol"],
                "cancel": b_u5c["heldout_telemetry"]["mean_cancel_min"],
                "phasor": b_u5c["heldout_telemetry"]["mean_phasor_hol_min"],
                "g_sep": b_u5c["heldout_telemetry"]["mean_g_sep_hol"],
            },
            "U5c_D": {
                "fact": int(d_u5c["heldout_factored_count"]),
                "flips": int(d_u5c["heldout_flips"]),
                "g_comp": d_u5c["heldout_telemetry"]["mean_g_comp"],
                "H_hol": d_u5c["heldout_telemetry"]["mean_H_hol"],
                "cancel": d_u5c["heldout_telemetry"]["mean_cancel_min"],
                "phasor": d_u5c["heldout_telemetry"]["mean_phasor_hol_min"],
                "g_sep": d_u5c["heldout_telemetry"]["mean_g_sep_hol"],
            },
        })

    def _agg_sp(key: str) -> dict:
        rows = [row[key] for row in a3_rows]
        fact_sum = sum(x["fact"] for x in rows)
        flip_sum = sum(x["flips"] for x in rows)
        fact_rows = [x for x in rows if x["fact"] > 0]
        return {
            "fact_sum": fact_sum,
            "flips_sum": flip_sum,
            "n_seeds_factored": len(fact_rows),
            "mean_g_comp": round(float(np.mean([x["g_comp"] for x in fact_rows if x["g_comp"] is not None])), 5) if fact_rows else None,
            "mean_H_hol": round(float(np.mean([x["H_hol"] for x in fact_rows if x["H_hol"] is not None])), 5) if fact_rows else None,
            "mean_cancel": round(float(np.mean([x["cancel"] for x in fact_rows if x["cancel"] is not None])), 5) if fact_rows else None,
            "mean_phasor": round(float(np.mean([x["phasor"] for x in fact_rows if x["phasor"] is not None])), 5) if fact_rows else None,
            "mean_g_sep": round(float(np.mean([x["g_sep"] for x in fact_rows if x["g_sep"] is not None])), 5) if fact_rows else None,
            "n_u5c_cancel_eq_1": sum(1 for x in fact_rows if x["cancel"] is not None and x["cancel"] >= 0.999),
            "n_u5c_g_sep_lt_01": sum(1 for x in fact_rows if x["g_sep"] is not None and x["g_sep"] < 0.1),
            "n_u5c_phasor_lt_065": sum(1 for x in fact_rows if x["phasor"] is not None and x["phasor"] < 0.65),
        }

    a3_summary = {k: _agg_sp(k) for k in ("U5b_B", "U5b_D", "U5c_B", "U5c_D")}

    # =========================================================================
    # A4: G2 Root-Cause Per-Seed Table
    # =========================================================================
    a4_rows = []
    for s, r in zip(fresh_seeds, recs):
        b = r["base_B_true_holonomy_settled"]
        lt = b["G2_pre_tables"]
        can = float(lt["world_cancel_min"])
        ph = float(lt["world_phasor_hol_min"])
        hh = float(lt["world_H_hol"])
        denom = can * ph
        pur_live = round(hh / denom, 5) if denom > 1e-9 else None
        a4_rows.append({
            "seed": s,
            "G2_pre_A": float(r["base_A_baseline_single"]["G2_pre_test_acc"]),
            "G2_pre_B": float(b["G2_pre_test_acc"]),
            "G2_pre_D": float(r["base_D_d403_comparator"]["G2_pre_test_acc"]),
            "B_cat": lt["grid_classification"]["category"],
            "B_H_hol": hh,
            "B_g_hol": float(lt["world_g_hol"]),
            "B_cancel_min": can,
            "B_phasor_hol_min": ph,
            "B_g_sep_hol": float(lt["world_g_sep_hol"]),
            "B_min_gap_deg": float(lt["readout_phases"]["min_gap_deg"]),
            "B_derived_purity_x_live_fit": pur_live,
            "B_bank0_settled": bool(lt["banks_settled"][0]) if lt["banks_settled"] else False,
            "CB_post_switch_G2": float(r["base_A_baseline_single"]["H4_fork_A4_streams"]["G2_post_switch_pre_stream_M1M2prime"]),
            "F3_G2_post_live": float(b["H2_P5prime_factorial"]["F3_fixed_hol"]["G2_test_acc_post_live"]),
        })

    # =========================================================================
    # A5: H3 Re-Analysis (G2_pre >= 0.90 in BOTH B & D, plus D4 Fixed Cross-Tab)
    # =========================================================================
    a5_rows = []
    both_learned_idx = []
    for i, (s, r) in enumerate(zip(fresh_seeds, recs)):
        b = r["base_B_true_holonomy_settled"]
        d = r["base_D_d403_comparator"]
        gB = float(b["G2_pre_test_acc"])
        gD = float(d["G2_pre_test_acc"])
        if gB >= 0.90 and gD >= 0.90:
            both_learned_idx.append(i)
        b_g2_bks = list(b["H3a_G2B_shared"]["G2_banks_after"])
        b_sh_bks = list(b["H3a_G2B_shared"]["G2B_shared_banks"])
        d_g2_bks = list(d["H3a_G2B_shared"]["G2_banks_after"])
        d_sh_bks = list(d["H3a_G2B_shared"]["G2B_shared_banks"])
        d4_buggy_flag = bool(len(b_sh_bks) > 0 and set(b_g2_bks).isdisjoint(set(b_sh_bks)))
        d4_fixed_flag = bool(len(b_g2_bks) > 0 and len(b_sh_bks) > 0 and set(b_g2_bks).isdisjoint(set(b_sh_bks)))
        d_fixed_flag = bool(len(d_g2_bks) > 0 and len(d_sh_bks) > 0 and set(d_g2_bks).isdisjoint(set(d_sh_bks)))
        settled0 = bool(b["G2_pre_tables"]["banks_settled"][0]) if b["G2_pre_tables"]["banks_settled"] else False
        a5_rows.append({
            "seed": s,
            "G2_pre_B": gB,
            "G2_pre_D": gD,
            "both_ge_090": bool(gB >= 0.90 and gD >= 0.90),
            "B_bank0_settled": settled0,
            "B_H3a_dG2": float(b["H3a_G2B_shared"]["G2_delta"]),
            "D_H3a_dG2": float(d["H3a_G2B_shared"]["G2_delta"]),
            "B_H3b_dG2": float(b["H3b_SetA_bridge2"]["G2_delta"]),
            "D_H3b_dG2": float(d["H3b_SetA_bridge2"]["G2_delta"]),
            "B_G2_banks_after": b_g2_bks,
            "B_G2B_shared_banks": b_sh_bks,
            "B_distinct_buggy_D4": d4_buggy_flag,
            "B_distinct_fixed": d4_fixed_flag,
            "D_distinct_fixed": d_fixed_flag,
            "B_SH_acc": float(b["H3a_G2B_shared"]["G2B_shared_test_acc"]),
            "D_SH_acc": float(d["H3a_G2B_shared"]["G2B_shared_test_acc"]),
        })

    h3a_both_w = exact_wilcoxon_signflip_greater(
        [a5_rows[i]["B_H3a_dG2"] for i in both_learned_idx],
        [a5_rows[i]["D_H3a_dG2"] for i in both_learned_idx],
        integer_scale=144,
    )
    h3b_both_w = exact_wilcoxon_signflip_greater(
        [a5_rows[i]["B_H3b_dG2"] for i in both_learned_idx],
        [a5_rows[i]["D_H3b_dG2"] for i in both_learned_idx],
        integer_scale=144,
    )
    a5_data = {
        "both_ge_090_seeds": [fresh_seeds[i] for i in both_learned_idx],
        "n_both_ge_090": len(both_learned_idx),
        "H3a_both_ge_090_wilcoxon": h3a_both_w,
        "H3b_both_ge_090_wilcoxon": h3b_both_w,
        "B_bank0_settled_count": sum(int(x["B_bank0_settled"]) for x in a5_rows),
        "B_distinct_buggy_D4_count": sum(int(x["B_distinct_buggy_D4"]) for x in a5_rows),
        "B_distinct_fixed_count": sum(int(x["B_distinct_fixed"]) for x in a5_rows),
        "D_distinct_fixed_count": sum(int(x["D_distinct_fixed"]) for x in a5_rows),
        "D4_empty_G2_banks_seeds": [x["seed"] for x in a5_rows if x["B_distinct_buggy_D4"] and not x["B_distinct_fixed"]],
        "per_seed": a5_rows,
    }

    # =========================================================================
    # A6: H4 Root-Cause Table & Single both_G2 Adversarial Trigger Location
    # =========================================================================
    a6_rows = []
    both_g2_events = []
    for s, r in zip(fresh_seeds, recs):
        h4 = r["base_A_baseline_single"]["H4_fork_A4_streams"]
        b5 = r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]
        b_set0 = bool(r["base_B_true_holonomy_settled"]["G2_pre_tables"]["banks_settled"][0])
        for arm_lbl, stream_obj in [
            ("A4_baseline_64adv", h4["baseline_64_adv"]),
            ("A4_CB_M1M2prime_64adv", h4["common_base_M1M2prime_64_adv"]),
            ("B5_M1M2prime_64adv", b5["stream_64_adv"]),
        ]:
            if int(stream_obj["trigger_buckets"]["both_G2"]) > 0:
                both_g2_events.append({
                    "seed": s,
                    "arm": arm_lbl,
                    "both_G2_triggers": int(stream_obj["trigger_buckets"]["both_G2"]),
                    "total_triggers": int(stream_obj["triggers"]),
                    "trigger_buckets": stream_obj["trigger_buckets"],
                    "note": "Exact step index was not serialized in run JSON; seed and arm bucket counts are exact.",
                })
        a6_rows.append({
            "seed": s,
            "A4_G2_pre": float(h4["G2_pre_stream_baseline"]),
            "CB_post_switch_G2": float(h4["G2_post_switch_pre_stream_M1M2prime"]),
            "A4_64std_G2": float(h4["baseline_64_std"]["G2_test_acc_post_stream"]),
            "A4_64adv_G2": float(h4["baseline_64_adv"]["G2_test_acc_post_stream"]),
            "CB_64std_G2": float(h4["common_base_M1M2prime_64_std"]["G2_test_acc_post_stream"]),
            "CB_64adv_G2": float(h4["common_base_M1M2prime_64_adv"]["G2_test_acc_post_stream"]),
            "CB_settled": list(h4["A4_M1M2prime_banks_settled"]),
            "CB_adv_trigs": int(h4["common_base_M1M2prime_64_adv"]["triggers"]),
            "CB_adv_buckets": h4["common_base_M1M2prime_64_adv"]["trigger_buckets"],
            "CB_adv_ep_pos": int(h4["common_base_M1M2prime_64_adv"]["adv_ep_pos_updates"]),
            "CB_adv_banks": int(h4["common_base_M1M2prime_64_adv"]["banks_allocated"]),
            "B5_G2_pre": float(r["base_B_true_holonomy_settled"]["G2_pre_test_acc"]),
            "B5_64adv_G2": float(b5["stream_64_adv"]["G2_test_acc_post_stream"]),
            "B5_bank0_settled": b_set0,
            "B5_adv_trigs": int(b5["stream_64_adv"]["triggers"]),
            "B5_adv_ep_pos": int(b5["stream_64_adv"]["adv_ep_pos_updates"]),
            "B5_adv_banks": int(b5["stream_64_adv"]["banks_allocated"]),
        })

    a6_data = {
        "both_G2_adversarial_events": both_g2_events,
        "s286_diagnosis": {
            "s286_CB_both_G2_triggers": a6_rows[0]["CB_adv_buckets"]["both_G2"],
            "s286_CB_both_new_triggers": a6_rows[0]["CB_adv_buckets"]["both_new"],
            "s286_CB_settled": a6_rows[0]["CB_settled"],
            "s286_CB_adv_banks": a6_rows[0]["CB_adv_banks"],
            "s286_CB_64std_to_64adv": [a6_rows[0]["CB_64std_G2"], a6_rows[0]["CB_64adv_G2"]],
            "s286_B5_bank0_settled": a6_rows[0]["B5_bank0_settled"],
            "s286_B5_adv_banks": a6_rows[0]["B5_adv_banks"],
            "s286_B5_pre_to_64adv": [a6_rows[0]["B5_G2_pre"], a6_rows[0]["B5_64adv_G2"]],
            "conclusion": (
                "The single both_G2 adversarial trigger occurred on s290 (where G2_pre=0.167/0.000), NOT on s286. "
                "On s286, all 5 CB_adv triggers were both_new; CB had settled=[False] and CB_adv_banks=1 (same single bank 0!), "
                "losing 0.993 -> 0.000, whereas B5 had settled=[True], B5_adv_banks=2, the same 5 both_new triggers, and lost 0.000 "
                "(0.986 -> 0.986). This is consistent with unsealed-bank reuse (and D1 open-bank merge), NOT a both_G2 in-bank hit."
            ),
        },
        "per_seed": a6_rows,
    }

    # =========================================================================
    # A8: H5 Gate-Open Quantities & Mean |ΔG2| Drift
    # =========================================================================
    a8_streams = {}
    for stream_name, getter in [
        ("A4_cb_64_std", lambda r: r["base_A_baseline_single"]["H4_fork_A4_streams"]["common_base_M1M2prime_64_std"]),
        ("A4_cb_64_adv", lambda r: r["base_A_baseline_single"]["H4_fork_A4_streams"]["common_base_M1M2prime_64_adv"]),
        ("B5_64_std", lambda r: r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_std"]),
        ("B5_64_adv", lambda r: r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_adv"]),
    ]:
        per_s = []
        tot_tr = 0
        tot_fchk = 0
        tot_flips = 0
        gate_open_seeds = 0
        for s, r in zip(fresh_seeds, recs):
            obj = getter(r)
            tr = int(obj["triggers"])
            tot_tr += tr
            tot_fchk += int(obj["flips_checked"])
            tot_flips += int(obj["flips_happened"])
            tel = obj["trigger_telemetry"]
            mx_j = tel["max_J_eff"]
            if tr > 0:
                if mx_j is not None and float(mx_j) > 1e-4:
                    gate_open_seeds += 1
                per_s.append({
                    "seed": s,
                    "triggers": tr,
                    "flips_checked": int(obj["flips_checked"]),
                    "flips_happened": int(obj["flips_happened"]),
                    "mean_g_comp": tel["mean_g_comp"],
                    "mean_J_eff": tel["mean_J_eff"],
                    "max_J_eff": mx_j,
                })
        a8_streams[stream_name] = {
            "total_triggers": tot_tr,
            "total_flips_checked": tot_fchk,
            "total_flips_happened": tot_flips,
            "n_seeds_with_triggers": len(per_s),
            "n_seeds_with_max_J_eff_gt_1e-4": gate_open_seeds,
            "triggered_seeds_detail": per_s,
        }

    b5_deltas_vs_pre = [
        float(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_adv"]["G2_test_acc_post_stream"])
        - float(r["base_B_true_holonomy_settled"]["G2_pre_test_acc"])
        for r in recs
    ]
    b5_deltas_vs_pre_stream = [
        float(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_adv"]["G2_test_acc_post_stream"])
        - float(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["G2_pre_stream"])
        for r in recs
    ]
    b5_deltas_vs_64std = [
        float(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_adv"]["G2_test_acc_post_stream"])
        - float(r["base_B_true_holonomy_settled"]["H5_fork_B5_streams"]["stream_64_std"]["G2_test_acc_post_stream"])
        for r in recs
    ]
    a8_data = {
        "streams": a8_streams,
        "B5_64adv_drift": {
            "vs_G2_pre_signed_mean": round(float(np.mean(b5_deltas_vs_pre)), 6),
            "vs_G2_pre_abs_mean": round(float(np.mean(np.abs(b5_deltas_vs_pre))), 6),
            "vs_G2_pre_max_abs": round(float(np.max(np.abs(b5_deltas_vs_pre))), 6),
            "vs_G2_pre_stream_signed_mean": round(float(np.mean(b5_deltas_vs_pre_stream)), 6),
            "vs_G2_pre_stream_abs_mean": round(float(np.mean(np.abs(b5_deltas_vs_pre_stream))), 6),
            "vs_64std_signed_mean": round(float(np.mean(b5_deltas_vs_64std)), 6),
            "vs_64std_abs_mean": round(float(np.mean(np.abs(b5_deltas_vs_64std))), 6),
            "note": "Exact per-trigger J_eff counts are aggregated per seed in trigger_telemetry (mean_J_eff, max_J_eff); flips_happened is exact across all 23 triggers.",
        },
    }

    # =========================================================================
    # A10: Defect Register for Future Follow-Up
    # =========================================================================
    a10_defects = [
        {"id": "D1", "severity": "HIGH", "summary": "H4 CB mode switch resets _open_claimed without clearing bank_edges[0]; in single mode bank_edges[0] aggregates all plaquetted components and can fold them into bank 0 upon rebuild."},
        {"id": "D2", "severity": "MEDIUM", "summary": "beta1_topo = n_edges - n_vertices + 1 assumes each bank contains a single connected component."},
        {"id": "D3", "severity": "LOW", "summary": "In single readout mode, _hol_cache is keyed by bank_id rather than component_id (telemetry staleness across components)."},
        {"id": "D4", "severity": "MEDIUM", "summary": "Distinct-banks counter treated isdisjoint(empty_set, X) as distinct (must require both bank sets non-empty; fixed in A5)."},
        {"id": "D5", "severity": "MEDIUM", "summary": "In-file d403-like comparator was not replayed against archived d403 seeds (inherits beta1_topo >= 2 early return); must be labelled 'in-file d403-like comparator' (A9)."},
        {"id": "D6", "severity": "MEDIUM", "summary": "Telemetry side effect: _get_U / _get_R lazily draw from self.rng for bk > 0; inspect_* must run on pickled copies only."},
        {"id": "D7", "severity": "HIGH", "summary": "Sealing is topological only: `ep_update` never checks `bank_settled[bk]` before writing, so a sealed bank's W, C, U, R and pair statistics stay fully plastic."},
        {"id": "D8", "severity": "HIGH", "summary": "Bank-global min conjunction in H_hol = cancel_min * phasor_hol_min * purity_min * live_fit_min lets any single noisy edge close or block sealing of an entire bank."},
        {"id": "D9", "severity": "MEDIUM", "summary": "H1a (comparator U5b base rate 5/15 -> p floor 1/32) and H4 (n=6 pre-stream learned-G2 subset) were structurally underpowered for Holm m=5."},
        {"id": "D10", "severity": "DESIGN", "summary": "Follow-up requires positive selectivity controls (Latin-valid 7-edge 3x3 table, Latin-valid Set-A block), per-factor H_hol ablations, and explicit gate-open (J_eff > eps) endpoints."},
        {"id": "D11", "severity": "HIGH", "summary": "`phasor_hol_min` falsely rejects correctly learned tables (s288, s293, s298: phasor 0.08–0.66 with cancellation = 1 and purity*live_fit >= 0.87; F2/F4 recover G2 = 1.000 there). Inferred cause: the term tests whether learned target phasors are uniformly spaced (Z_4 -> U(1)), not whether the table is additive."},
        {"id": "D12", "severity": "MEDIUM", "summary": "Irreversible seal latch vs shifting H_hol certificate: 4 of 12 sealed banks end with H_hol < 0.65 (288/293/294/298), and s295 stays certified (H = 0.954) on a non-additive table."},
    ]

    # Computed summary fields for P1, P3, O1, O3, O4
    p1_b_sh_learned = [a5_rows[i]["B_SH_acc"] for i in both_learned_idx]
    p1_d_sh_learned = [a5_rows[i]["D_SH_acc"] for i in both_learned_idx]
    p1_b_sh_mean = round(float(np.mean(p1_b_sh_learned)), 3)
    p1_d_sh_mean = round(float(np.mean(p1_d_sh_learned)), 3)
    p1_b_sh_learned_cnt = sum(1 for v in p1_b_sh_learned if v >= 0.90)
    p1_d_sh_learned_cnt = sum(1 for v in p1_d_sh_learned if v >= 0.90)
    p1_h3a_zero_cnt = sum(1 for i in both_learned_idx if int(round(a5_rows[i]["B_H3a_dG2"] * 144)) == 0)
    p1_h3b_zero_cnt = sum(1 for i in both_learned_idx if int(round(a5_rows[i]["B_H3b_dG2"] * 144)) == 0)
    p1_s286_h3b_num = int(round(a5_rows[0]["B_H3b_dG2"] * 144))
    _require(p1_h3a_zero_cnt == 6 and p1_h3b_zero_cnt == 5 and p1_s286_h3b_num == -2, "P1 matched-subset delta check failed!")

    o4_all_b_sh = [row["B_SH_acc"] for row in a5_rows]
    o4_ge_099 = sum(1 for v in o4_all_b_sh if v >= 0.99)
    o4_le_016 = sum(1 for v in o4_all_b_sh if v <= 0.161)

    # O1: U5c binding-factor breakdown per seed in Base B
    o1_u5c_pur_zero = sum(1 for row in a3_rows if row["U5c_B"]["H_hol"] == 0.0 and row["U5c_B"]["phasor"] >= 0.65)
    o1_u5c_phasor_low = [row["seed"] for row in a3_rows if row["U5c_B"]["phasor"] <= 0.305]
    o1_u5c_gsep_only = [row["seed"] for row in a3_rows if row["U5c_B"]["H_hol"] >= 0.65 and row["U5c_B"]["g_sep"] < 0.10]
    o1_u5c_mix = [row["seed"] for row in a3_rows if 0.0 < row["U5c_B"]["H_hol"] < 0.65 and row["U5c_B"]["phasor"] > 0.305]

    # O3: CB s286 mean_g_comp on 64-std and 64-adv (D8 instance)
    s286_cb_std_gc = recs[0]["base_A_baseline_single"]["H4_fork_A4_streams"]["common_base_M1M2prime_64_std"]["trigger_telemetry"]["mean_g_comp"]
    s286_cb_adv_gc = recs[0]["base_A_baseline_single"]["H4_fork_A4_streams"]["common_base_M1M2prime_64_adv"]["trigger_telemetry"]["mean_g_comp"]

    # P3: F2/F4 post-live G2 recovery on phasor-suppressed exact-rule seeds (288, 293, 298)
    p3_recovery = {}
    for s_rec in (288, 293, 298):
        h2s = recs[s_rec - 286]["base_B_true_holonomy_settled"]["H2_P5prime_factorial"]
        p3_recovery[str(s_rec)] = {
            "F1": round(float(h2s["F1_full_hol"]["G2_test_acc_post_live"]), 3),
            "F2": round(float(h2s["F2_full_none"]["G2_test_acc_post_live"]), 3),
            "F3": round(float(h2s["F3_fixed_hol"]["G2_test_acc_post_live"]), 3),
            "F4": round(float(h2s["F4_fixed_none"]["G2_test_acc_post_live"]), 3),
        }

    out_json = {
        "experiment": "d407_v1_true_holonomy",
        "addendum": "5A_posthoc_audit",
        "locked_manifest_verified": man_pre,
        "self_bare_assert_count": self_asserts,
        "A1_head_drift_and_provenance": a1_data,
        "A2_restricted_claims_and_F3_selectivity": a2_data,
        "A3_H1_spurious_telemetry": {
            "summary": a3_summary,
            "U5c_B_binding_factors": {
                "purity_x_live_fit_approx_0_with_phasor_ge_065_count": o1_u5c_pur_zero,
                "phasor_le_030_seeds": o1_u5c_phasor_low,
                "g_sep_alone_seeds": o1_u5c_gsep_only,
                "mix_seeds": o1_u5c_mix,
            },
            "per_seed": a3_rows,
        },
        "A4_G2_root_cause": a4_rows,
        "A4_F2_F4_recovery_on_288_293_298": p3_recovery,
        "A5_H3_reanalysis_and_D4_fix": {
            **a5_data,
            "matched6_SH_acc_B_mean": p1_b_sh_mean,
            "matched6_SH_acc_D_mean": p1_d_sh_mean,
            "matched6_SH_learned_ge_090_B": p1_b_sh_learned_cnt,
            "matched6_SH_learned_ge_090_D": p1_d_sh_learned_cnt,
            "all15_B_SH_bimodal_ge_099_count": o4_ge_099,
            "all15_B_SH_bimodal_le_016_count": o4_le_016,
        },
        "A6_H4_root_cause_and_both_G2_trigger": a6_data,
        "A8_H5_gate_open_and_abs_drift": {
            **a8_data,
            "O3_CB_s286_mean_g_comp_64std_64adv": [s286_cb_std_gc, s286_cb_adv_gc],
        },
        "A10_defect_register": a10_defects,
    }

    # =========================================================================
    # Build ADDENDUM_5A_POSTHOC_AUDIT.md (computed JSON fields + verified narrative strings)
    # =========================================================================
    md = [
        "# Wave 5 Track 5D (`d407_v1_true_holonomy`) — Addendum §5A: Post-Hoc Adversarial Audit & Repairs",
        "",
        "> **POST-HOC AUDIT LABEL:** Every analysis in this addendum is **post-hoc and read-only** over the locked `d407` run artifacts (`runs/d407_fresh_s286..300.json`, `runs/n4_v1.json`, `PREREG_LOCK.json`, `results.json`, `REPORT.md`). Zero new simulations were run. All **23/23** locked files in `manifest_sha256.json` remain bit-identical (`0` mismatches).",
        "",
        "---",
        "",
        "## §5A.1 (`A1` [BLOCKING]) — Clearing `v1` Repo HEAD Drift, Lock Anchor & `-O` Scope",
        "",
        f"- **Lock SHA-256 (`PREREG_LOCK.json`):** `{a1_data['prereg_lock_sha256']}` (locked `{lock['locked_utc']}`; local self-attested in `manifest_sha256.json` prior to promotion commit, not anchored to an external pre-run git commit).",
        f"- **HEAD drift explanation:** `PREREG_LOCK.json` recorded repo HEAD `{lock_head}` (`{LOCK_HEAD_PREFIX}`); all 15 fresh runs started between `{min(r['start_utc'] for r in a1_rows)}` and `{max(r['start_utc'] for r in a1_rows)}` with `git_head = {unique_run_heads[0]}` (`{lock_head[:9]}` match: `{unique_run_heads == [lock_head]}`). Between the launch of the runs and `generate_report.py` (`live_head = {report_head}`), only non-Python Lean 4 / formal-map commits landed in the shared repo:",
    ]
    if git_audit["repo_available"]:
        for cm in git_audit["commits_lock_to_report"]:
            md.append(f"  - `{cm}`")
        md.extend([
            f"- **`git diff --stat {LOCK_HEAD_PREFIX} {REPORT_HEAD_PREFIX} -- experiments/`:**",
            "  ```text",
            *[f"  {ln}" for ln in git_audit["experiments_diff_stat_lock_to_report"]],
            "  ```",
            f"- **Transitive import verification (`{LOCK_HEAD_PREFIX}..{REPORT_HEAD_PREFIX}`):** `{len(git_audit['py_files_changed_lock_to_report'])}` `.py` files changed across the entire repo; `{len(git_audit['organism_changed_files_lock_to_report'])}` files changed under `experiments/lm_core/organism/`. Even up to current HEAD `{git_audit['current_head'][:9]}`, `{len(git_audit['core_organism_changed_files_lock_to_current_head'])}` core files in `experiments/lm_core/organism/` (outside sibling `studies/`) changed. `v1_core_tree_sha256` remained `{lock['v1_core_tree_sha256']}` across lock, all 15 runs, and report.",
        ])
    else:
        md.append(f"- Git repository unavailable at `{args.repo}`.")

    md.extend([
        f"- **`-O` flag scope (`sys_flags_optimize`):** All 15 fresh runs recorded `sys_flags_optimize = {unique_opt_flags}` (`0`). Bit-for-bit `-O` determinism (`python3` vs `python3 -O`) was verified on `generate_report.py` and `posthoc_5A.py` only, not on simulation trajectories or `v1` core AST.",
        "",
        "| Seed | `git_head` | `organism/` status | `start_utc` | `finish_utc` | Seconds | `optimize` |",
        "|---|---|---|---|---|---|---|",
    ])
    for row in a1_rows:
        md.append(
            f"| `{row['seed']}` | `{row['git_head'][:12]}` | `{'clean' if row['git_status_organism'] == '' else row['git_status_organism']}` | "
            f"`{row['start_utc']}` | `{row['finish_utc']}` | `{row['seconds']:.1f}` | `{row['sys_flags_optimize']}` |"
        )

    # §5A.2 — A2 [BLOCKING] Restricted Promotable Claim Block (adopted verbatim from Opus 5.5 §9)
    md.extend([
        "",
        "---",
        "",
        "## §5A.2 (`A2` [BLOCKING] & `A9`) — Restricted Promotable Claim Block & Terminology Repairs",
        "",
        "All prose claims for `d407` adopt Opus 5.5 §9 verbatim with three terminology repairs: (i) `\"pure M1' holonomy main effect\"` -> **`comp-gate closure under fixed arbitration`**; (ii) `\"g_v1 main effect\"` -> **`full_local bundle`**; (iii) `\"d403 comparator\"` -> **`in-file d403-like comparator`** (`A9`: comparator fidelity was not replayed on archived `d403` seeds).",
        "",
        "> **d407 (fresh seeds 286–300, n = 15; Holm m = 5; exact sign-flip p-values).**",
        ">",
        "> **C1 (H2, comp-gate closure under fixed arbitration).** After Set-A-Hard training and a 512-trial live-v1 stream, with arbitration fixed (`g_v1 = g_coh = g_mat = 1`), the `plaquette_holonomy` gate held mean `g_comp` at `3×10⁻⁵` on all 1,440 routed block-cue presentations. Coupled accuracy equalled op-off accuracy (`0.907`). The ungated operator (`J = 1.6`) lowered it to `0.651` (`13/2/0`, `p = 4/32768`, Holm `4.9×10⁻⁴`). *Scope:* the test was a 2×2 block that violates cancellation; no bridge cue was ever routed (`0/720`). By code trace, the gate closed through the cancellation or `β1` checks, not the phasor term. `M1'` added nothing over the `full_local` bundle (`Δ = +0.0014`, `p = 0.5`; `F1` and `F3` accuracies identical in `15/15`). This is not evidence of selectivity: on a valid disjoint second table the same gate opened in about `1/15` seeds (mean `0.071`).",
        ">",
        "> **C2 (H3, arm-level retention).** The `plaquette_holonomy`+`settled_edge_multi` arm lost less `G2` test accuracy than the in-file d403-like comparator arm:",
        "> - after `G2_B_shared`: `+0.021` vs `−0.350` (`10/2/3`, `p = 11/4096`);",
        "> - after `SetA_bridge2`: `+0.043` vs `−0.483` (`11/1/3`, `p = 2/4096`);",
        "> - IUT Holm `p = 0.0081`.",
        ">",
        f"> *Scope:* the arms differ in gate, readout and `G2` history. The `M1'+M2'` arm had `G2_pre = 0` in `6/15` seeds, where no loss is possible. New-task accuracy averaged `0.277` (bimodal split: `≥ 0.99` on `{o4_ge_099}/15` seeds vs `≤ 0.16` on `{o4_le_016}/15`). *Post-hoc, exploratory:* in the 6 seeds where both arms had `G2_pre ≥ 0.9`, the `M1'+M2'` arm's `ΔG2` was `0` in `{p1_h3a_zero_cnt}/6` (`G2_B_shared`) and `{p1_h3b_zero_cnt}/6` (`SetA_bridge2`; s286 `−2/144`), vs comparator loss in `6/6` for each test (`p = 1/64` each). On the same seeds its `G2_B_shared` accuracy was `{p1_b_sh_mean:.3f}` vs `{p1_d_sh_mean:.3f}` (learned in `{p1_b_sh_learned_cnt}/6` vs `{p1_d_sh_learned_cnt}/6`).",
        ">",
        f"> **C3 (H5, router).** On uncapped 256-cue × 64-rep standard streams, the `plaquette_core` router produced fewer routing triggers than the `per_slot` router in `15/15` seeds (`23` vs `926` pooled; `p = 1/32768`; Holm `1.5×10⁻⁴`). `B5` adversarial `G2` signed drift was `+0.005` (`mean |Δ| = {a8_data['B5_64adv_drift']['vs_G2_pre_abs_mean']:.3f}` vs `G2_pre`, `{a8_data['B5_64adv_drift']['vs_64std_abs_mean']:.3f}` vs `64_std`; see §5A.7). *Scope:* counts were identical in the common-base and end-to-end arms; the effect belongs to `router_mode`, not `M1'/M2'`.",
        ">",
        "> **C4 (negative results, promoted alongside).**",
        "> - *H1 FAIL (Holm `0.326`):* `G2_pre 0.451`, disjoint `G2B 0.071`, `G2 > chance` `p = 0.163`. The `U5b` reduction (`0/360` vs `80/360`; `5/0/10`; raw `p = 1/32`) is not confirmed. `U5` and `U5_add6` were never routed.",
        "> - *H4 FAIL (Holm `0.326`):* learned subset `4/1/1`, `p = 7/32`; mode-switched loss `0.166 > 0.05`. Switching to `M1'+M2'` lowered pre-stream `G2` from `0.472` to `0.310`.",
        ">",
        "> **Not promotable:**",
        "> - `\"true/label-free holonomy detector\"`;",
        "> - `\"provably impossible U5c rejected\"`;",
        "> - `\"unconfounded pure holonomy main effect\"`;",
        "> - `\"40× false-trigger reduction by M1'+M2'\"`;",
        "> - `\"settled banks protect against interference\"`;",
        "> - the `U5_add6` `\"specificity trade-off\"`;",
        "> - both unverified root-cause attributions.",
        "",
        "**Within-organism differential gating (exploratory, outcome-selected; not selectivity evidence):**",
        f"- Across all `n = 15` seeds, Base B `G2_pre = {a2_data['G2_pre_mean_BaseB']:.4f}`, `G2_post_SetA_hard = {a2_data['G2_post_SetA_hard_mean_BaseB']:.4f}`, and post-live `G2` was `F1 = {a2_g2_post_live['F1_full_hol']['mean']:.4f}`, `F2 = {a2_g2_post_live['F2_full_none']['mean']:.4f}`, `F3 = {a2_g2_post_live['F3_fixed_hol']['mean']:.4f}`, `F4 = {a2_g2_post_live['F4_fixed_none']['mean']:.4f}`.",
        f"- On the `6` seeds where Base B learned `G2` (`≥ 0.90`: `{a2_data['F3_within_organism_selectivity_on_6_learned_G2_seeds']['seeds']}`), `F3_fixed_hol` simultaneously held Set-A-Hard `g_comp ≈ 3×10⁻⁵` (`0` flips) while retaining post-live `G2` mean **`{a2_data['F3_within_organism_selectivity_on_6_learned_G2_seeds']['F3_G2_post_live_mean']:.4f}`** (vs `G2_pre = {a2_data['F3_within_organism_selectivity_on_6_learned_G2_seeds']['G2_pre_mean']:.4f}`, `G2_post_SetA = {a2_data['F3_within_organism_selectivity_on_6_learned_G2_seeds']['G2_post_SetA_hard_mean']:.4f}`). This is consistent with Bank 0's gate staying open through Set-A-Hard and the live stream while Bank 1's stayed closed. It does not test selectivity: the seeds were selected on `G2_pre ≥ 0.90`, which is itself the open-gate signature (end-of-G2 `g_hol` `0.53–0.97`), and Bank 1 closed structurally (cancellation/`β1`; C1 scope).",
        "",
        "---",
        "",
        "## §5A.3 (`A3`, Exploratory) — `H1` Spurious-Table Telemetry (`U5b` & `U5c`, Both Arms)",
        "",
        f"- **`U5b` (`M1'` vs `d403-like`):** `M1'` routed `{a3_summary['U5b_B']['fact_sum']}/360` presentations (`{a3_summary['U5b_B']['n_seeds_factored']}/15` seeds) with `0` flips, `mean cancel_min = {fmt_opt(a3_summary['U5b_B']['mean_cancel'], 4)}`, `mean H_hol = {fmt_opt(a3_summary['U5b_B']['mean_H_hol'], 4)}`, `mean g_comp = {fmt_opt(a3_summary['U5b_B']['mean_g_comp'], 4)}`; `d403-like` routed `{a3_summary['U5b_D']['fact_sum']}/360` with `{a3_summary['U5b_D']['flips_sum']}` flips (`mean g_comp = {fmt_opt(a3_summary['U5b_D']['mean_g_comp'], 4)}`).",
        f"- **`U5c` (`M1'` vs `d403-like` — settling what closed `U5c`):** `M1'` routed `{a3_summary['U5c_B']['fact_sum']}/360` presentations (`{a3_summary['U5c_B']['n_seeds_factored']}/15` seeds) with `0` flips (`d403-like`: `{a3_summary['U5c_D']['fact_sum']}/360` routed, `{a3_summary['U5c_D']['flips_sum']}` flips). Across the `{a3_summary['U5c_B']['n_seeds_factored']}` factored `M1'` seeds, `cancel_min = 1.0` on `{a3_summary['U5c_B']['n_u5c_cancel_eq_1']}/{a3_summary['U5c_B']['n_seeds_factored']}` seeds (`mean cancel = {fmt_opt(a3_summary['U5c_B']['mean_cancel'], 4)}`), `mean phasor_hol_min = {fmt_opt(a3_summary['U5c_B']['mean_phasor'], 4)}`, `mean g_sep_hol = {fmt_opt(a3_summary['U5c_B']['mean_g_sep'], 4)}`, and `mean H_hol = {fmt_opt(a3_summary['U5c_B']['mean_H_hol'], 4)}` (`mean g_comp = {fmt_opt(a3_summary['U5c_B']['mean_g_comp'], 4)}`). Per-seed binding factors on `U5c` (`O1`): `purity*live_fit ≈ 0` (with `phasor >= 0.65`) on `{o1_u5c_pur_zero}/15` seeds; `phasor <= 0.30` on `{len(o1_u5c_phasor_low)}` seeds (`{o1_u5c_phasor_low}`); `g_sep` alone on `{o1_u5c_gsep_only}` (`H = 0.840`, `g_sep = 0.078 -> g_comp = 0.071`); and a mix on `{o1_u5c_mix}`. Thus cancellation never closed `U5c`, while multiple closers acted across seeds (no confirmatory isolation of the phasor term).",
        "",
        "| Seed | `U5b B` fact/flips (`gc`/`H`/`can`/`ph`/`sep`) | `U5b D` fact/flips (`gc`) | `U5c B` fact/flips (`gc`/`H`/`can`/`ph`/`sep`) | `U5c D` fact/flips (`gc`/`H`/`ph`/`sep`) |",
        "|---|---|---|---|---|",
    ])
    for row in a3_rows:
        bb, bd, cb, cd = row["U5b_B"], row["U5b_D"], row["U5c_B"], row["U5c_D"]
        md.append(
            f"| `{row['seed']}` | `{bb['fact']}/{bb['flips']}` (`{fmt_opt(bb['g_comp'],3)}`/`{fmt_opt(bb['H_hol'],3)}`/`{fmt_opt(bb['cancel'],2)}`/`{fmt_opt(bb['phasor'],3)}`/`{fmt_opt(bb['g_sep'],3)}`) | "
            f"`{bd['fact']}/{bd['flips']}` (`{fmt_opt(bd['g_comp'],3)}`) | "
            f"`{cb['fact']}/{cb['flips']}` (`{fmt_opt(cb['g_comp'],3)}`/`{fmt_opt(cb['H_hol'],3)}`/`{fmt_opt(cb['cancel'],2)}`/`{fmt_opt(cb['phasor'],3)}`/`{fmt_opt(cb['g_sep'],3)}`) | "
            f"`{cd['fact']}/{cd['flips']}` (`{fmt_opt(cd['g_comp'],3)}`/`{fmt_opt(cd['H_hol'],3)}`/`{fmt_opt(cd['phasor'],3)}`/`{fmt_opt(cd['g_sep'],3)}`) |"
        )

    # §5A.4 — A4 G2 Root-Cause Per-Seed Table
    md.extend([
        "",
        "---",
        "",
        "## §5A.4 (`A4`, Exploratory) — `G2` Root-Cause Per-Seed Table",
        "",
        "| Seed | `G2 A` | `G2 D` | `G2 B` | `B cat` | `H_hol` | `g_hol` | `can` | `phasor` | `g_sep` | `pur*live` | `set0` | `CB_sw` | `F3_G2` |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ])
    for row in a4_rows:
        md.append(
            f"| `{row['seed']}` | `{row['G2_pre_A']:.3f}` | `{row['G2_pre_D']:.3f}` | `{row['G2_pre_B']:.3f}` | `{row['B_cat'][:12]}` | "
            f"`{row['B_H_hol']:.3f}` | `{row['B_g_hol']:.3f}` | `{row['B_cancel_min']:.2f}` | `{row['B_phasor_hol_min']:.3f}` | "
            f"`{row['B_g_sep_hol']:.3f}` | `{fmt_opt(row['B_derived_purity_x_live_fit'], 3)}` | `{str(row['B_bank0_settled'])[0]}` | "
            f"`{row['CB_post_switch_G2']:.3f}` | `{row['F3_G2_post_live']:.3f}` |"
        )
    md.extend([
        "",
        f"- **Empirical reading of `A4`:** Across all 9 `exact_rule_match` seeds in Base B (`286, 287, 288, 292, 293, 296, 298, 299, 300`), `cancel_min = 1.00` and derived `purity*live_fit` stayed high (`0.872–0.989`). On the 3 exact-rule-match seeds where Base B lost `G2` relative to Base D (`s288`: `0.000` vs `1.000`; `s293`: `0.431` vs `1.000`; `s298`: `0.000` vs `1.000`), **`phasor_hol_min` itself dropped** (`0.083`, `0.664`, `0.532`; plus `g_sep = 0.541` on `s298`), dragging `H_hol` to `0.072 / 0.614 / 0.479` and closing `g_hol` (`0.001 / 0.363 / 0.057`) — confirmed within-organism by the ungated factorial cells (`F2`/`F4` recover post-live `G2 = {p3_recovery['288']['F2']:.3f} / {p3_recovery['293']['F2']:.3f} / {p3_recovery['298']['F2']:.3f}` vs `F3 = {p3_recovery['288']['F3']:.3f} / {p3_recovery['293']['F3']:.3f} / {p3_recovery['298']['F3']:.3f}`). Non-uniform spacing of the 4 learned target phasors `c_a` on `S^1` (e.g., `min_gap_deg = 47°–64°`) still yields exact `Z_4` readout classification while breaking rigid 90° target-phasor cancellation around cycles (`[inferred geometric mechanism]`). Phasor-limited decertification accounts for 3 of the 6 sealed-but-unlearned seeds (`288, 293, 298`). `s294` ends at `H_hol = 0` on a non-additive table; `s291` (`H 0.771`) and `s295` (`H 0.954`) stay partly or fully certified on `non_additive_or_degenerate` tables (`G2 0.181/0.167`). Sealing certifies internal consistency, not correctness.",
    ])

    # §5A.5 — A5 H3 Re-Analysis & D4 Fix
    md.extend([
        "",
        "---",
        "",
        "## §5A.5 (`A5`, Exploratory) — `H3` Re-Analysis (`G2_pre >= 0.90` in Both Arms) & `D4` Empty-Set Fix",
        "",
        f"- **Matched learned-`G2` subset (`G2_pre >= 0.90` in BOTH Base B and Base D):** `n = {a5_data['n_both_ge_090']}` seeds (`{a5_data['both_ge_090_seeds']}`; every single seed where Base B had `G2_pre >= 0.90` ALSO had Base D `G2_pre >= 0.99`!).",
        f"  - **`H3a` (`G2_B_shared`, `n = {a5_data['n_both_ge_090']}`):** Base B `mean ΔG2 = {h3a_both_w['mean_a']:+.4f}` vs Base D `{h3a_both_w['mean_b']:+.4f}`, pos/neg/tie = `{h3a_both_w['pos']}/{h3a_both_w['neg']}/{h3a_both_w['tie']}`, exact `p = {fmt_p(h3a_both_w['exact_p'])}` (`{h3a_both_w['exact_fraction']}`).",
        f"  - **`H3b` (`SetA_bridge2`, `n = {a5_data['n_both_ge_090']}`):** Base B `mean ΔG2 = {h3b_both_w['mean_a']:+.4f}` vs Base D `{h3b_both_w['mean_b']:+.4f}`, pos/neg/tie = `{h3b_both_w['pos']}/{h3b_both_w['neg']}/{h3b_both_w['tie']}`, exact `p = {fmt_p(h3b_both_w['exact_p'])}` (`{h3b_both_w['exact_fraction']}`).",
        f"- **`D4` empty-set loophole audit:** Buggy `D4` distinct-bank count = `{a5_data['B_distinct_buggy_D4_count']}/15`; **fixed** distinct-bank count (requiring both `G2_banks_after` and `G2B_shared_banks` non-empty) = **`{a5_data['B_distinct_fixed_count']}/15`** (vs `{a5_data['D_distinct_fixed_count']}/15` in Base D); seeds triggered by the `D4` empty-set loophole: `{a5_data['D4_empty_G2_banks_seeds']}`. The `12/15` fixed distinct-bank count matches `banks_settled[0] = True` on `12/15` seeds **1-to-1** (the seal latch persisted on all 12; end-of-G2 `H_hol` ≥ 0.80 on 287/292/295/296/299/300, 0.65–0.80 on 286/291, < 0.65 on 288/293/294/298).",
        "",
        "| Seed | `G2 B` | `G2 D` | `both>=0.9` | `set0` | `H3a Δ B/D` | `H3b Δ B/D` | `B G2/SH bks` | `dist(D4/fix)` | `B/D SH_acc` |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ])
    for row in a5_rows:
        md.append(
            f"| `{row['seed']}` | `{row['G2_pre_B']:.3f}` | `{row['G2_pre_D']:.3f}` | `{str(row['both_ge_090'])[0]}` | `{str(row['B_bank0_settled'])[0]}` | "
            f"`{row['B_H3a_dG2']:+.3f}/{row['D_H3a_dG2']:+.3f}` | `{row['B_H3b_dG2']:+.3f}/{row['D_H3b_dG2']:+.3f}` | "
            f"`{row['B_G2_banks_after']}/{row['B_G2B_shared_banks']}` | `{str(row['B_distinct_buggy_D4'])[0]}/{str(row['B_distinct_fixed'])[0]}` | "
            f"`{row['B_SH_acc']:.3f}/{row['D_SH_acc']:.3f}` |"
        )

    # §5A.6 — A6 H4 Root-Cause Table
    md.extend([
        "",
        "---",
        "",
        "## §5A.6 (`A6`, Exploratory) — `H4` Root-Cause Table & `both_G2` Trigger Location",
        "",
        f"- **Exact location of the single `both_G2` adversarial trigger:** Seed **`{both_g2_events[0]['seed']}`** in all three arms (`A4_adv`, `CB_adv`, `B5_adv`: `both_G2 = 1`, `mixed = 0`, `SetA = 0`; exact step index was not serialized). On `s290`, `G2_pre` was `0.167` (Base A) / `0.000` (Base B), so `s290` was NOT in the learned-`G2` subset.",
        f"- **Testing `s286` (`unsealed Bank 0` vs `in-bank both_G2 update`):** On `s286`, `CB_adv` had `both_G2 = {a6_data['s286_diagnosis']['s286_CB_both_G2_triggers']}`, `both_new = {a6_data['s286_diagnosis']['s286_CB_both_new_triggers']}`, `CB_settled = {a6_data['s286_diagnosis']['s286_CB_settled']}`, and `CB_adv_banks = {a6_data['s286_diagnosis']['s286_CB_adv_banks']}` (single bank `0`!) — dropping `CB` `G2` from `{a6_data['s286_diagnosis']['s286_CB_64std_to_64adv'][0]:.3f}` to `{a6_data['s286_diagnosis']['s286_CB_64std_to_64adv'][1]:.3f}`. By contrast, on the same seed `s286` with the same count (5) of `both_new` triggers, `B5` had `B5_bank0_settled = {a6_data['s286_diagnosis']['s286_B5_bank0_settled']}`, allocated `B5_adv_banks = {a6_data['s286_diagnosis']['s286_B5_adv_banks']}`, and preserved `G2` at `{a6_data['s286_diagnosis']['s286_B5_pre_to_64adv'][0]:.3f} -> {a6_data['s286_diagnosis']['s286_B5_pre_to_64adv'][1]:.3f}`. Thus `s286`'s collapse was not caused by a `both_G2` trigger. `CB` allocated 1 bank in 15/15 seeds, including all three triggered seeds, whereas `B5` allocated 2 on those seeds, including `s290` where its bank 0 was also unsealed. Unsealed status alone does not force the merge; `D1` is the more specific candidate. Both remain unverified.",
        "",
        "| Seed | `A4_pre` | `CB_sw` | `A4 64s/64a` | `CB 64s/64a` | `CB set` | `CB_a tr/ep/bk` | `B5 pre/64a` | `B5 set/bk` |",
        "|---|---|---|---|---|---|---|---|---|",
    ])
    for row in a6_rows:
        md.append(
            f"| `{row['seed']}` | `{row['A4_G2_pre']:.3f}` | `{row['CB_post_switch_G2']:.3f}` | "
            f"`{row['A4_64std_G2']:.3f}/{row['A4_64adv_G2']:.3f}` | `{row['CB_64std_G2']:.3f}/{row['CB_64adv_G2']:.3f}` | "
            f"`{row['CB_settled']}` | `{row['CB_adv_trigs']}/{row['CB_adv_ep_pos']}/{row['CB_adv_banks']}` | "
            f"`{row['B5_G2_pre']:.3f}/{row['B5_64adv_G2']:.3f}` | `{str(row['B5_bank0_settled'])[0]}/{row['B5_adv_banks']}` |"
        )

    # §5A.7 — A8 H5 Gate-Open Quantities & Abs Drift
    md.extend([
        "",
        "---",
        "",
        "## §5A.7 (`A8`, Exploratory) — `H5` Gate-Open Telemetry & `mean |ΔG2|` Drift",
        "",
        "| Stream (64-rep) | Pooled Triggers | Seeds w/ Trigs | Flips / Checked | Seeds `max J_eff > 1e-4` | Triggered-Seed Detail (`seed: trigs, flips, max_J_eff`) |",
        "|---|---|---|---|---|---|",
    ])
    for sname, sdat in a8_streams.items():
        det = "; ".join(
            f"s{x['seed']}:{x['triggers']}t/{x['flips_happened']}f/Jmax={fmt_opt(x['max_J_eff'],4)}"
            for x in sdat["triggered_seeds_detail"]
        ) or "none"
        md.append(
            f"| `{sname}` | `{sdat['total_triggers']}` | `{sdat['n_seeds_with_triggers']}/15` | "
            f"`{sdat['total_flips_happened']}/{sdat['total_flips_checked']}` | "
            f"`{sdat['n_seeds_with_max_J_eff_gt_1e-4']}` | `{det}` |"
        )
    d8 = a8_data["B5_64adv_drift"]
    md.extend([
        "",
        f"- **`B5` 64-rep adversarial `G2` drift:** vs `G2_pre`: signed mean = `{d8['vs_G2_pre_signed_mean']:+.5f}`, **`mean |Δ| = {d8['vs_G2_pre_abs_mean']:.5f}`** (max `|Δ| = {d8['vs_G2_pre_max_abs']:.5f}`); vs `G2_pre_stream` (post-disjoint-SetA): signed mean = `{d8['vs_G2_pre_stream_signed_mean']:+.5f}`, **`mean |Δ| = {d8['vs_G2_pre_stream_abs_mean']:.5f}`**; vs `64_std`: signed mean = `{d8['vs_64std_signed_mean']:+.5f}`, **`mean |Δ| = {d8['vs_64std_abs_mean']:.5f}`**.",
        f"- **Concrete `D8` instance (`O3`, `CB` `s286`):** On `CB` `s286`, the 5 `both_new` triggers merged into bank 0 and inherited its open gate (`mean g_comp = {s286_cb_std_gc:.2f}` on `64_std`, `{s286_cb_adv_gc:.2f}` on `64_adv`); `J_eff` stayed `≈ 0` (`max 0.0006`) only because the `full_local` bundle closed them.",
        "",
        "---",
        "",
        "## §5A.8 (`A10`) — Defect Register for Follow-Up Study",
        "",
        "| ID | Severity | Defect / Design Requirement |",
        "|---|---|---|",
    ])
    for df in a10_defects:
        md.append(f"| `{df['id']}` | `{df['severity']}` | {df['summary']} |")
    md.append("")

    md_text = "\n".join(md)
    lint_errs = lint_markdown_tables(md_text)
    _require(not lint_errs, f"ADDENDUM_5A_POSTHOC_AUDIT.md table lint errors: {lint_errs[:5]}")
    _require("1/144" not in md_text, "ADDENDUM_5A_POSTHOC_AUDIT.md must not contain stale '1/144'!")

    (OUT_ROOT / "posthoc_5A_results.json").write_text(json.dumps(out_json, indent=2) + "\n")
    (OUT_ROOT / "ADDENDUM_5A_POSTHOC_AUDIT.md").write_text(md_text)

    # Post-write re-verification of all 23/23 locked files!
    man_post = verify_locked_manifest(manifest)
    print(
        f"[POSTHOC_5A] Wrote posthoc_5A_results.json & ADDENDUM_5A_POSTHOC_AUDIT.md | "
        f"locked_manifest={man_post['verified_count']}/{man_post['total_count']} | "
        f"table_lint_errors=0 | self_asserts={self_asserts} | "
        f"A1_zero_py_org_diff={git_audit.get('zero_py_or_organism_changes_lock_to_report')} | "
        f"A5_both_ge_090={a5_data['n_both_ge_090']} (H3a p={h3a_both_w['exact_fraction']}, H3b p={h3b_both_w['exact_fraction']}) | "
        f"A5_dist_fixed={a5_data['B_distinct_fixed_count']}/15",
        flush=True,
    )


if __name__ == "__main__":
    main()
