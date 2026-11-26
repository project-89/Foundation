#!/usr/bin/env python3
"""
Read-only parity, raw-data reconciliation, and SHA-256 provenance verification
for /Users/parzival/workspace/foundation-scratch/mute_home_test/ (Post-Opus-5.5 Repairs 1-6).

Runs strictly single-threaded (OMP_NUM_THREADS=1, NUMBA_NUM_THREADS=1) and
NEVER modifies any git repository or existing raw data file.
Outputs: /Users/parzival/workspace/foundation-scratch/mute_home_test/audit_checks.json
"""
from __future__ import annotations

import datetime as dt
import glob
import hashlib
import json
import os
import pickle
import subprocess
import sys
import time

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_test"
CENSUS_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_census"
REPO_INT2 = "/Users/parzival/workspace/foundation-lean-integrate2"
REPO_ORG = "/Users/parzival/workspace/foundation-organism"
RUNS_ROOT = "/Users/parzival/workspace/foundation-runs"

os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, "numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"
os.environ["HISTORY_VOCAB"] = "16"

import numpy as np  # noqa: E402

if OUT_ROOT not in sys.path:
    sys.path.insert(0, OUT_ROOT)
import run_rescue as rr  # noqa: E402
import run_partA_repairs_and_prelock as rpr  # noqa: E402
from lm_core.organism import gate  # noqa: E402


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def file_meta(path: str) -> dict:
    st = os.stat(path)
    return {
        "path": path,
        "bytes": int(st.st_size),
        "mtime_utc": dt.datetime.fromtimestamp(st.st_mtime, tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sha256": sha256_file(path),
    }


def git_info(repo: str) -> dict:
    def _run(args):
        p = subprocess.run(["git", "-C", repo] + args, capture_output=True, text=True, check=False)
        return p.stdout.strip() if p.returncode == 0 else f"ERROR({p.returncode}): {p.stderr.strip()}"
    status = _run(["status", "--short"])
    return {
        "repo": repo,
        "head": _run(["rev-parse", "HEAD"]),
        "head_short": _run(["rev-parse", "--short", "HEAD"]),
        "head_subject": _run(["log", "-1", "--format=%s"]),
        "status_short": status.splitlines() if status else [],
        "tracked_clean": all(line.startswith("?? ") for line in status.splitlines()) if status else True,
    }


def check_archived_bit_identity() -> dict:
    """Direct np.array_equal + byte-identical SHA check on archived bit_identity/*.final.pkl and *.trace.npz."""
    rp, _ = rr._import_vocab_run_probe()  # noqa: F841
    bdir = os.path.join(OUT_ROOT, "bit_identity")
    p_u = os.path.join(bdir, "smoke_unmodified.final.pkl")
    p_m = os.path.join(bdir, "smoke_monopole.final.pkl")
    t_u = os.path.join(bdir, "smoke_unmodified.trace.npz")
    t_m = os.path.join(bdir, "smoke_monopole.trace.npz")

    org_u = pickle.load(open(p_u, "rb"))
    org_m = pickle.load(open(p_m, "rb"))
    org_pc = pickle.load(open(os.path.join(bdir, "smoke_power_ceiling.final.pkl"), "rb"))
    org_u0 = pickle.load(open(os.path.join(bdir, "smoke_unit0_phasor.final.pkl"), "rb"))

    u_vs_m = rpr.compare_organisms_full(org_u, org_m)
    u_vs_pc = rpr.compare_organisms_full(org_u, org_pc)
    u_vs_u0 = rpr.compare_organisms_full(org_u, org_u0)

    tu = np.load(t_u)
    tm = np.load(t_m)
    trace_eq = {k: bool(np.array_equal(tu[k], tm[k], equal_nan=True)) for k in sorted(set(tu.files) | set(tm.files))}

    return {
        "unmodified_vs_monopole_pkl_sha_equal": sha256_file(p_u) == sha256_file(p_m),
        "unmodified_vs_monopole_trace_sha_equal": sha256_file(t_u) == sha256_file(t_m),
        "unmodified_vs_monopole_pkl": u_vs_m,
        "unmodified_vs_monopole_trace_all_equal": all(trace_eq.values()),
        "unmodified_vs_monopole_trace_fields": trace_eq,
        "power_ceiling_live_bank_diff": u_vs_pc["fields"]["substrate.bank_state"]["max_abs_diff"],
        "unit0_phasor_live_bank_diff": u_vs_u0["fields"]["substrate.bank_state"]["max_abs_diff"],
        "power_ceiling_all_equal_to_unmodified": u_vs_pc["all_equal"],
        "unit0_phasor_all_equal_to_unmodified": u_vs_u0["all_equal"],
    }


def check_live_v1_parity_fcxp0ksl(n_trials: int = 6) -> dict:
    """Fast live np.array_equal + pickle-SHA parity check against unmodified current v1 HEAD (FCXP0KSL)."""
    t0 = time.time()
    cfg = rr.load_fcxp0ksl_gate_config(one_turn=False)
    world = gate.make_bandit_world(105, width=gate.width_of(cfg))
    cues = list(world.cues("A"))

    def run_short(mode: str):
        rr.install_bell_mode(mode)
        org = gate.make_organism(cfg, world, 105, tag=0)
        rng = np.random.default_rng([105, 999])
        outcomes = []
        for idx in range(n_trials):
            c = cues[idx % len(cues)]
            noisy, mask = world.present(c, rng, 1)
            act, rew = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
            outcomes.append((int(act), int(rew)))
        return org, outcomes

    org_u, out_u = run_short("unmodified")
    org_m, out_m = run_short("monopole")
    org_u0, _ = run_short("unit0_phasor")
    org_pc, _ = run_short("power_ceiling")
    rr.install_bell_mode("unmodified")

    u_vs_m = rpr.compare_organisms_full(org_u, org_m)
    u_vs_u0 = rpr.compare_organisms_full(org_u, org_u0)
    u_vs_pc = rpr.compare_organisms_full(org_u, org_pc)
    sha_u = hashlib.sha256(pickle.dumps(org_u, protocol=pickle.HIGHEST_PROTOCOL)).hexdigest()
    sha_m = hashlib.sha256(pickle.dumps(org_m, protocol=pickle.HIGHEST_PROTOCOL)).hexdigest()
    return {
        "config_tag": "FCXP0KSL_standing_11_263",
        "seed": 105,
        "n_trials": n_trials,
        "seconds": round(time.time() - t0, 2),
        "unmodified_vs_monopole_all_equal": u_vs_m["all_equal"] and (out_u == out_m),
        "unmodified_vs_monopole_outcomes_equal": out_u == out_m,
        "unmodified_vs_monopole_pickle_sha_equal": sha_u == sha_m,
        "unmodified_vs_monopole_fields": u_vs_m["fields"],
        "unit0_phasor_live_bank_diff": u_vs_u0["fields"]["substrate.bank_state"]["max_abs_diff"],
        "power_ceiling_live_bank_diff": u_vs_pc["fields"]["substrate.bank_state"]["max_abs_diff"],
    }


def check_gate_reconciliation() -> dict:
    """Verify all 24 live Gate JSONs (monopole, power_ceiling, unit0_phasor x seeds 101-104) + exact match vs d1244/gate_l."""
    gdir = os.path.join(OUT_ROOT, "gate")
    ref_dir = os.path.join(RUNS_ROOT, "d1244", "gate_l")
    inv = {}
    for mode in ("monopole", "power_ceiling", "unit0_phasor"):
        inv[mode] = sorted(os.path.basename(p) for p in glob.glob(os.path.join(gdir, mode, "*.json")))

    ignore = {"seconds", "name", "mode", "cues", "per_cue", "eval_reps", "config"}
    d1244_match = {}
    d1244_ref_hashes = {}
    for s in (101, 102, 103, 104):
        for part in ("controls", "life"):
            ref_p = os.path.join(ref_dir, f"FCXP0KSL_R64_W64_{part}_{s}.json")
            cur_p = os.path.join(gdir, "monopole", f"{part}_{s}.json")
            d1244_ref_hashes[f"d1244/gate_l/FCXP0KSL_R64_W64_{part}_{s}.json"] = file_meta(ref_p)
            ref = json.load(open(ref_p))
            cur = json.load(open(cur_p))
            diffs = [k for k in set(ref) | set(cur) if k not in ignore and ref.get(k) != cur.get(k)]
            cfg_equal = ref.get("config") == cur.get("config")
            # Opus §1.2 Item 5: explicitly assert cues / per_cue / eval_reps match (d1244 stores them top-level; live stores defaults 0/96/24 if omitted)
            meta_match = (
                int(ref.get("cues", 0)) == int(cur.get("cues", 0))
                and int(ref.get("per_cue", 96)) == int(cur.get("per_cue", 96))
                and int(ref.get("eval_reps", 24)) == int(cur.get("eval_reps", 24))
            )
            d1244_match[f"{part}_{s}"] = {
                "exact_field_match": len(diffs) == 0,
                "config_equal": cfg_equal,
                "cues_per_cue_eval_reps_match": meta_match,
                "diffs": diffs,
            }

    ref_cfg = json.load(open(os.path.join(ref_dir, "FCXP0KSL_R64_W64_life_101.json")))["config"]
    cfg_mismatches = []
    mode_field_mismatches = []
    for mode in ("monopole", "power_ceiling", "unit0_phasor"):
        for fn in inv[mode]:
            j = json.load(open(os.path.join(gdir, mode, fn)))
            if j.get("config") != ref_cfg:
                cfg_mismatches.append(f"{mode}/{fn}")
            if j.get("mode") != mode:
                mode_field_mismatches.append(f"{mode}/{fn}")

    return {
        "inventory": inv,
        "monopole_live_seeds": [101, 102, 103, 104],
        "monopole_missing_live_seeds_using_d1244_ref": [],
        "d1244_all4_match": d1244_match,
        "all_d1244_seeds_exact_match": all(
            v["exact_field_match"] and v["config_equal"] and v["cues_per_cue_eval_reps_match"]
            for v in d1244_match.values()
        ),
        "d1244_ref_files": d1244_ref_hashes,
        "all_configs_match_fcxp0ksl_ref": len(cfg_mismatches) == 0,
        "config_mismatches": cfg_mismatches,
        "all_mode_fields_match_dir": len(mode_field_mismatches) == 0,
        "arm_identity_note": "Arm identity is recorded in top-level JSON field 'mode' and filename/directory path; 'config' holds the shared FCXP0KSL dict (no 'bank_target' key yet in Part A).",
        "pacemaker_enabled_in_gate_runs": bool(ref_cfg.get("pacemaker")),
        "write_keys_setting": ref_cfg.get("write_keys"),
    }


def check_kg16_reconciliation() -> dict:
    """Reconcile all 3 live same-harness KG16_106_t0 runs (monopole, power_ceiling, unit0_phasor) + d1233 reference."""
    rp, _ = rr._import_vocab_run_probe()  # noqa: F841
    kdir = os.path.join(OUT_ROOT, "kg16_106_t0")
    out = {}

    # Hash stored d1233 reference files
    d1233_base = os.path.join(RUNS_ROOT, "d1233", "runs", "KG16_106_t0")
    d1233_refs = {}
    for ext in (".json", ".final.pkl", ".json.trace.npz", ".json.law.json", ".log"):
        p = d1233_base + ext
        if os.path.exists(p):
            d1233_refs[f"d1233/runs/KG16_106_t0{ext}"] = file_meta(p)

    # All 3 live same-harness runs
    for mode in ("monopole", "power_ceiling", "unit0_phasor"):
        pref = os.path.join(kdir, f"KG16_106_t0_{mode}")
        jd = json.load(open(pref + ".json"))
        tz = np.load(pref + ".trace.npz")
        org = pickle.load(open(pref + ".final.pkl", "rb"))
        rows = tz["eval_rows"]
        eval_from_rows = float(np.mean(rows[:, 5]))
        cm = rr.compute_context_metrics(
            org, tz["pres"], tz["train_tgt"], tz["train_reading"].astype(float),
            tz["eval_reading"].astype(float), rows, jd["eval"], 8
        )
        by_combo_ok = all(
            abs(float(np.mean(rows[(rows[:, 0] == c) & (rows[:, 1] == t), 5])) - jd["eval"]["by_combo"][f"{c}_{t}"]) == 0.0
            for c in range(8) for t in (8, 9)
        )
        out[mode] = {
            "json_eval_target": jd["eval"]["target"],
            "trace_rows_eval_target": eval_from_rows,
            "eval_rows_match_json": abs(jd["eval"]["target"] - eval_from_rows) == 0.0,
            "by_combo_match_rows": by_combo_ok,
            "saved_metrics_match_recomputed": jd["context_metrics"] == cm,
            "write_keys": jd["extra"].get("write_keys"),
            "pacemaker": jd["extra"].get("pacemaker", None),
            "n_eval_rows": int(rows.shape[0]),
        }

    # Include A3 full monopole vs d1233 exact comparison
    a3 = json.load(open(os.path.join(kdir, "a3_monopole_vs_d1233.json")))
    return {"live_runs": out, "a3_monopole_vs_d1233": a3, "d1233_ref_files": d1233_refs}


def main():
    t0 = time.time()
    print("Running updated read-only audit_checks.py (1 CPU thread)...", flush=True)
    archived_bi = check_archived_bit_identity()
    live_std = check_live_v1_parity_fcxp0ksl(6)
    gate_rec = check_gate_reconciliation()
    kg16_rec = check_kg16_reconciliation()
    repairs = json.load(open(os.path.join(OUT_ROOT, "partA_repairs_and_prelock.json")))
    fresh_audit = json.load(open(os.path.join(OUT_ROOT, "freshness_audit_v2.json")))
    r2_clean = json.load(open(os.path.join(OUT_ROOT, "r2_cleanups.json")))
    a6_hand = json.load(open(os.path.join(OUT_ROOT, "a6_hand_audit.json")))
    s4_calc = json.load(open(os.path.join(OUT_ROOT, "s4_exposure_calc.json")))

    result = {
        "generated_utc": dt.datetime.now(tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_seconds": round(time.time() - t0, 2),
        "epistemic_inventory": {
            "part_a_dev_rescue_present": True,
            "part_a_repairs_1_to_6_complete": True,
            "part_a_round2_cleanups_1_to_8_complete": True,
            "passive_census_present": True,
            "part_b_fresh_seeds_present": False,
            "prereg_lock_json_present": False,
            "pacemaker_join_empirical_runs_present": False,
            "read_cert_dev_dryrun_present": True,
            "read_cert_confirmatory_runs_present": False,
            "converged_32back_rescue_present": False,
            "promotion_blocker": (
                "Part B fresh-seed paired runs, PREREG_LOCK.json, and empirical Pacemaker join runs "
                "DO NOT EXIST on disk. Only Part A dev archive (Repairs 1-6 + Round-2 Cleanups 1-8 + C1-C6 + pre-lock dev diagnostics) "
                "and passive post-hoc census exist."
            ),
        },
        "git_repos": {
            "foundation-lean-integrate2": git_info(REPO_INT2),
            "foundation-organism": git_info(REPO_ORG),
        },
        "archived_bit_identity_np_array_equal": archived_bi,
        "live_v1_head_parity_fcxp0ksl": live_std,
        "a2_real_pacemaker_smoke_72_trials": repairs["a2_real_pacemaker_smoke"],
        "gate_reconciliation": gate_rec,
        "kg16_reconciliation": kg16_rec,
        "r2_cleanups_summary": {
            "kg16_192B_diff_count": r2_clean["item1_kg16_192B_pickle_diff"]["n_diffs"],
            "kg16_192B_byte_delta": r2_clean["item1_kg16_192B_pickle_diff"]["byte_delta"],
            "a12_own_controls_dead_bell_r15": r2_clean["item5_a12_controls_and_r6_meta"]["own_control_scoring"]["dead_bell_g0"]["r15_pass_own_controls"],
            "a12_own_controls_scrambled_r15": r2_clean["item5_a12_controls_and_r6_meta"]["own_control_scoring"]["scrambled_phase_target"]["r15_pass_own_controls"],
            "r6_cues_per_cue_eval_reps_match": r2_clean["item5_a12_controls_and_r6_meta"]["r6_cues_per_cue_eval_reps_match"],
            "a6_hand_core_lines_checked": a6_hand["core_line_count_check"],
            "s4_d32_ctx_band_rate": s4_calc["p_ctx_band_emp"],
        },
        "freshness_audit_v2_summary": {
            "text_files_scanned": fresh_audit["text_files_scanned"],
            "json_files_with_seed_key_parsed": fresh_audit["json_files_with_seed_key_parsed"],
            "json_parse_errors": fresh_audit["json_parse_errors"],
            "nonhex_external_name_hits": len(fresh_audit["nonhex_external_name_hits"]),
            "recursive_json_seed_hits_total": fresh_audit["recursive_json_seed_hits_count"],
            "range_sweep_hits_total": fresh_audit["range_sweep_hits_count"],
            "blocks_audited": sorted(fresh_audit["blocks_searched"].keys()),
            "freshness_audit_v2_json_sha256": sha256_file(os.path.join(OUT_ROOT, "freshness_audit_v2.json")),
            "freshness_audit_v2_log_sha256": sha256_file(os.path.join(OUT_ROOT, "freshness_audit_v2.log")),
        },
    }

    assert archived_bi["unmodified_vs_monopole_pkl_sha_equal"]
    assert archived_bi["unmodified_vs_monopole_trace_sha_equal"]
    assert archived_bi["unmodified_vs_monopole_pkl"]["all_equal"]
    assert live_std["unmodified_vs_monopole_all_equal"]
    assert live_std["unmodified_vs_monopole_pickle_sha_equal"]
    assert repairs["a2_real_pacemaker_smoke"]["unmodified_vs_monopole_all_equal"]
    assert repairs["a2_real_pacemaker_smoke"]["unmodified_vs_monopole_pickle_sha_equal"]
    assert repairs["a2_real_pacemaker_smoke"]["pacemaker_telemetry"]["cycles_completed"] >= 70
    assert gate_rec["all_d1244_seeds_exact_match"]
    assert gate_rec["all_configs_match_fcxp0ksl_ref"]
    assert gate_rec["all_mode_fields_match_dir"]
    assert all(v["saved_metrics_match_recomputed"] and v["eval_rows_match_json"] and v["by_combo_match_rows"] for v in kg16_rec["live_runs"].values())
    assert kg16_rec["a3_monopole_vs_d1233"]["final_pkl_all_equal"]
    assert kg16_rec["a3_monopole_vs_d1233"]["ck48_rows_eq_eval_rows"]
    assert kg16_rec["a3_monopole_vs_d1233"]["eval_target_equal"]
    assert r2_clean["item5_a12_controls_and_r6_meta"]["r6_cues_per_cue_eval_reps_match"]
    assert a6_hand["core_line_count_check"] == 75
    assert fresh_audit["json_parse_errors"] == 0
    assert len(fresh_audit["nonhex_external_name_hits"]) == 0

    out_path = os.path.join(OUT_ROOT, "audit_checks.json")
    with open(out_path, "w") as f:
        json.dump(result, f, indent=2)
    print(f"ALL UPDATED AUDIT CHECKS PASSED in {result['total_seconds']:.2f}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
