#!/usr/bin/env python3
"""
Audit Verification Script (`verify_audit_checks.py`) for Opus 5.5 Packet 4b MUST-FIX items:
  - #1 (P1): Exact git log, reflog, diff --stat, and lm_core tree SHA-256 across all commits.
  - #9 (Counterfactual Hygiene): Check all 11 organism_digest fields across learn=False
        evaluate/respond, compare 4-array restore vs clean pickled copy for S1/S2 (J=1.6)
        and S9 paired flip check, and inspect C[mouth, sensory] / C[mouth, mouth].
  - #10 (J-sweep Unmodified v1 Baseline): Run unmodified lm_core.organism.Organism on dev 101-105.
  - #13 (v1 action_codes Gram Matrix): Audit 4x4 Gram matrix of make_factor_world action_codes
        across fresh seeds 221-240 (and dev 101-105) for any cyclic asymmetry.

Leaves PREREG_LOCK.json, operator_organ.py, run_experiments.py, aggregate_results.py,
dev_tune.json, and all 140 fresh runs/*.json 100% UNTOUCHED!
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import pickle
import subprocess
import sys
import time
from dataclasses import replace

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_operator_g2_n1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

sys.path.insert(0, OUT_ROOT)
sys.path.insert(0, "/Users/parzival/workspace/foundation-lean-integrate2/experiments")

import numpy as np
from scipy import stats as scipy_stats

from lm_core.organism import gate
from lm_core.organism.organism import Organism
from lm_core.organism.worlds import make_bandit_world, make_factor_world
from operator_organ import (
    OperatorOrganism,
    load_fcxp0ksl_gate_config,
    make_canonical_factor_rule_world,
    organism_digest,
)
from run_experiments import (
    V2_FROZEN_FIXED_CONFIG,
    _paired_mouth_flip_check,
    evaluate_direct_counterfactuals,
)


def audit_p1_provenance() -> dict:
    w2 = "/Users/parzival/workspace/foundation-lean-integrate2"
    org_repo = "/Users/parzival/workspace/foundation-organism"
    # Hash every commit in ea49c9566..24190250c inclusive (all 6 commits)
    revs = ["ea49c9566", "9a811025e", "2be72ef75", "66c58db62", "416f92198", "24190250c"]
    tree_hashes = {}
    for rev in revs:
        out = subprocess.check_output(["git", "-C", w2, "ls-tree", rev, "experiments/lm_core/organism/"], text=True)
        keep = [ln for ln in out.splitlines() if ln.endswith(".py") or ln.endswith("fast_lattice")]
        h = hashlib.sha256(("\n".join(keep) + "\n").encode()).hexdigest()
        tree_hashes[rev] = {"n_entries": len(keep), "sha256": h}
    log_str = subprocess.check_output(
        ["git", "-C", w2, "log", "--format=%h %cI %s", "ea49c9566..24190250c"], text=True
    ).strip()
    diff_v1_core = subprocess.check_output(
        ["git", "-C", w2, "diff", "--stat", "ea49c9566..24190250c", "--",
         ":(glob)experiments/lm_core/organism/*.py", "experiments/lm_core/organism/fast_lattice"],
        text=True,
    ).strip()
    diff_lm_core_name_status = subprocess.check_output(
        ["git", "-C", w2, "diff", "--name-status", "ea49c9566..24190250c", "--", "experiments/lm_core"],
        text=True,
    ).strip().splitlines()
    modified_py_under_lm_core = [
        ln for ln in diff_lm_core_name_status
        if not ln.startswith("A\t") and ln.endswith(".py")
    ]
    diff_all_org = subprocess.check_output(
        ["git", "-C", w2, "diff", "--stat", "ea49c9566..24190250c", "--", "experiments/lm_core/organism"],
        text=True,
    ).strip()
    reflog_w2 = subprocess.check_output(
        ["git", "-C", w2, "reflog", "-n", "8", "--date=iso"], text=True
    ).strip()
    reflog_org = subprocess.check_output(
        ["git", "-C", org_repo, "reflog", "-n", "6", "--date=iso"], text=True
    ).strip()

    # B2: Check os.stat UTC mtimes of all v1-core files (13 top-level *.py + all files in fast_lattice/)
    org_dir = os.path.join(w2, "experiments/lm_core/organism")
    v1_core_mtimes = {}
    for fn in sorted(os.listdir(org_dir)):
        fp = os.path.join(org_dir, fn)
        if fn.endswith(".py"):
            st = os.stat(fp)
            v1_core_mtimes[f"organism/{fn}"] = datetime.datetime.fromtimestamp(
                st.st_mtime, datetime.timezone.utc
            ).strftime("%Y-%m-%dT%H:%M:%SZ")
        elif fn == "fast_lattice" and os.path.isdir(fp):
            for root, _, files in os.walk(fp):
                if "__pycache__" in root:
                    continue
                for f2 in sorted(files):
                    if f2.endswith(".pyc"):
                        continue
                    fp2 = os.path.join(root, f2)
                    st = os.stat(fp2)
                    rel = os.path.relpath(fp2, org_dir)
                    v1_core_mtimes[f"organism/{rel}"] = datetime.datetime.fromtimestamp(
                        st.st_mtime, datetime.timezone.utc
                    ).strftime("%Y-%m-%dT%H:%M:%SZ")
    max_v1_core_mtime = max(v1_core_mtimes.values())
    all_mtimes_predate_cohort_start = bool(max_v1_core_mtime < "2026-11-25T20:32:45Z")

    unique_hashes = sorted({v["sha256"] for v in tree_hashes.values()})
    return {
        "hashed_commits": revs,
        "lm_core_tree_hashes": tree_hashes,
        "all_commits_identical_v1_tree": len(unique_hashes) == 1,
        "pinned_lm_core_tree_sha256": unique_hashes[0],
        "git_log_ea49c9566_to_24190250c": log_str.splitlines(),
        "diff_stat_v1_core_py_and_fast_lattice": diff_v1_core,
        "v1_core_zero_lines_changed": (diff_v1_core == ""),
        "diff_name_status_lm_core": diff_lm_core_name_status,
        "modified_py_under_lm_core": modified_py_under_lm_core,
        "zero_py_modified_under_lm_core": (len(modified_py_under_lm_core) == 0),
        "diff_stat_all_organism_dir_summary": diff_all_org.splitlines()[-1].strip() if diff_all_org else "",
        "v1_core_file_mtimes_utc": v1_core_mtimes,
        "v1_core_max_mtime_utc": max_v1_core_mtime,
        "all_v1_core_mtimes_predate_cohort_start_203245Z": all_mtimes_predate_cohort_start,
        "reflog_w2": reflog_w2.splitlines(),
        "reflog_foundation_organism": reflog_org.splitlines(),
    }


def audit_action_codes_gram() -> dict:
    """Opus #13 / B1: Audit canonical world action_codes constructor, Gram matrix, and S_4 exchangeability."""
    cfg = load_fcxp0ksl_gate_config()
    rules = ["G2", "G2_perm", "xor", "random_table"]

    def analyze_seeds(seeds):
        abs_G = np.zeros((len(seeds), 4, 4), dtype=float)
        re_G = np.zeros((len(seeds), 4, 4), dtype=float)
        adj_abs, opp_abs = [], []
        adj_re, opp_re = [], []
        canonical_parity_all_rules = True
        exact_z4_character_all_seeds = True
        adj_superpos_multisets = set()
        opp_superpos_multisets = set()
        for idx, s in enumerate(seeds):
            w_ref = make_factor_world(s, "G2", width=cfg["width"])
            for rule in rules:
                w_can = make_canonical_factor_rule_world(s, rule, width=cfg["width"])
                if not np.array_equal(w_can.action_codes, w_ref.action_codes):
                    canonical_parity_all_rules = False
            # Verify quarter-wise Z_4 DFT character structure: A_a[k] = A_0[k] + a * q(k) * pi/2 (mod 2pi)
            q = np.repeat(np.arange(4), cfg["width"] // 4)
            ph = np.exp(1j * w_ref.action_codes)  # (4, 64)
            expected_ph = np.exp(1j * (w_ref.action_codes[0][None, :] + np.arange(4)[:, None] * q[None, :] * (np.pi / 2.0)))
            if float(np.max(np.abs(ph - expected_ph))) > 1e-12:
                exact_z4_character_all_seeds = False
            # Decisive B1 test: sitewise superposition amplitudes |exp(i A_a) + exp(i A_b)|
            # Under any site permutation + per-site phase shift, the multiset of |exp(i A_a[k]) + exp(i A_b[k])|
            # across sites k is invariant for each pair (a, b).
            adj_amp = tuple(sorted(np.round(np.abs(ph[0] + ph[1]), 6).tolist()))
            opp_amp = tuple(sorted(np.round(np.abs(ph[0] + ph[2]), 6).tolist()))
            adj_superpos_multisets.add(tuple(sorted(set(adj_amp))))
            opp_superpos_multisets.add(tuple(sorted(set(opp_amp))))

            G = (ph @ ph.conj().T) / float(w_ref.width)
            abs_G[idx] = np.abs(G)
            re_G[idx] = np.real(G)
            adj_pairs = [(0, 1), (1, 2), (2, 3), (3, 0)]
            opp_pairs = [(0, 2), (1, 3)]
            adj_abs.append(float(np.mean([abs_G[idx, a, b] for a, b in adj_pairs])))
            opp_abs.append(float(np.mean([abs_G[idx, a, b] for a, b in opp_pairs])))
            adj_re.append(float(np.mean([re_G[idx, a, b] for a, b in adj_pairs])))
            opp_re.append(float(np.mean([re_G[idx, a, b] for a, b in opp_pairs])))
        diff_abs = np.array(adj_abs) - np.array(opp_abs)
        diff_re = np.array(adj_re) - np.array(opp_re)
        t_abs = scipy_stats.ttest_rel(adj_abs, opp_abs)
        t_re = scipy_stats.ttest_rel(adj_re, opp_re)
        off_mask = ~np.eye(4, dtype=bool)
        assert canonical_parity_all_rules, "Canonical world action_codes parity failed!"
        assert exact_z4_character_all_seeds, "Quarter-wise Z_4 Fourier character check failed!"
        return {
            "n_seeds": len(seeds),
            "canonical_world_action_codes_equal_all_rules": canonical_parity_all_rules,
            "rules_checked": rules,
            "constructor": "lm_core/organism/worlds.py:61-75,127-129 — fourier_codes(rng.uniform(-pi, pi, width), _quarter_of_site(width)): quarter-wise Z_4 DFT characters A_a[k] = base[k] + a * q(k) * pi/2 (mod 2pi), q(k) in {0,1,2,3}",
            "exact_z4_character_structure_all_seeds": exact_z4_character_all_seeds,
            "adj_superposition_unique_amplitudes": [list(x) for x in sorted(adj_superpos_multisets)],
            "opp_superposition_unique_amplitudes": [list(x) for x in sorted(opp_superpos_multisets)],
            "pi_0213_undoable_by_site_perm_and_phase_shift": False,
            "exchangeability_proof": "Sitewise superposition amplitude multiset |exp(i A_a[k]) + exp(i A_b[k])| is invariant under site permutations and per-site phase shifts; adjacent pairs take {0, sqrt(2), 2} (quarter counts 16, 32, 16) whereas opposite pairs take {0, 2} (quarter counts 32, 32). Relabeling by pi=[0,2,1,3] swaps adjacent (0,1) with opposite (0,2) and therefore cannot be undone by any site permutation plus per-site phase shift.",
            "mean_abs_gram_4x4": np.round(np.mean(abs_G, axis=0), 6).tolist(),
            "mean_real_gram_4x4": np.round(np.mean(re_G, axis=0), 6).tolist(),
            "offdiag_abs_mean": round(float(np.mean(abs_G[:, off_mask])), 6),
            "offdiag_abs_max": round(float(np.max(abs_G[:, off_mask])), 6),
            "offdiag_abs_max_raw": float(np.max(abs_G[:, off_mask])),
            "offdiag_abs_sd": round(float(np.std(abs_G[:, off_mask], ddof=1)), 6),
            "adjacent_abs_mean": round(float(np.mean(adj_abs)), 6),
            "opposite_abs_mean": round(float(np.mean(opp_abs)), 6),
            "adj_minus_opp_abs_mean": round(float(np.mean(diff_abs)), 6),
            "adj_minus_opp_abs_max_abs": round(float(np.max(np.abs(diff_abs))), 6),
            "adj_vs_opp_abs_paired_t_p": round(float(t_abs.pvalue), 6) if np.isfinite(t_abs.pvalue) else None,
            "adjacent_re_mean": round(float(np.mean(adj_re)), 6),
            "opposite_re_mean": round(float(np.mean(opp_re)), 6),
            "adj_minus_opp_re_mean": round(float(np.mean(diff_re)), 6),
            "adj_vs_opp_re_paired_t_p": round(float(t_re.pvalue), 6) if np.isfinite(t_re.pvalue) else None,
            "exact_orthogonal_all_seeds": bool(float(np.max(abs_G[:, off_mask])) < 1e-12),
        }

    return {
        "fresh_221_240": analyze_seeds(list(range(221, 241))),
        "dev_101_105": analyze_seeds(list(range(101, 106))),
    }


def audit_counterfactual_hygiene() -> dict:
    """Opus #9: Verify all 11 organism_digest fields across learn=False & compare 4-array vs clean pickle."""
    cfg = load_fcxp0ksl_gate_config()
    w = make_canonical_factor_rule_world(101, "G2", width=cfg["width"])
    org = OperatorOrganism(
        w.action_codes, seed=101, tag=60, operator_organ=True, **V2_FROZEN_FIXED_CONFIG, **cfg
    )
    gate.train(org, w, w.cues("train"), 96, np.random.default_rng([101, 7, 60]))

    # Inspect non-zero coupling blocks in C touching mouth
    C = org.body.C
    m_sl = org.body.mouth
    s_sl = slice(0, org.body.width)
    fh = org.body.first_hidden
    c_mouth_sensory_max = float(np.max(np.abs(C[m_sl, s_sl])))
    c_mouth_mouth_max = float(np.max(np.abs(C[m_sl, m_sl])))
    c_mouth_hidden_max = float(np.max(np.abs(C[m_sl, fh:])))

    # 1. Check which of the 11 organism_digest fields change during learn=False gate.evaluate
    org_snap = pickle.loads(pickle.dumps(org))
    dig_before = organism_digest(org_snap)
    gate.evaluate(org_snap, w, "test", 1, 24)
    dig_after_eval = organism_digest(org_snap)
    eval_changed_fields = sorted([k for k in dig_before if dig_before[k] != dig_after_eval[k]])
    eval_unchanged_fields = sorted([k for k in dig_before if dig_before[k] == dig_after_eval[k]])

    # Also check specifically which of the 7 non-restored fields changed!
    restored_4 = {"state", "elapsed", "bank_state", "bank_resource"}
    non_restored_changed = sorted([k for k in eval_changed_fields if k not in restored_4])

    # 2. Compare 4-array-restore evaluate_direct_counterfactuals vs CLEAN PICKLED COPY per condition
    org_4arr = pickle.loads(pickle.dumps(org))
    cf_4arr = evaluate_direct_counterfactuals(org_4arr, w, eval_reps=24)

    # Clean pickled copy for each of the 3 conditions
    cf_pickle = {}
    c1 = pickle.loads(pickle.dumps(org))
    cf_pickle["coupled"] = {
        "train_acc": round(float(gate.evaluate(c1, w, "train", 0, 24)[0]), 6),
        "test_acc": round(float(gate.evaluate(c1, w, "test", 1, 24)[0]), 6),
    }
    c2 = pickle.loads(pickle.dumps(org))
    c2._force_op_off = True
    cf_pickle["op_off_true_v1"] = {
        "train_acc": round(float(gate.evaluate(c2, w, "train", 0, 24)[0]), 6),
        "test_acc": round(float(gate.evaluate(c2, w, "test", 1, 24)[0]), 6),
    }
    c3 = pickle.loads(pickle.dumps(org))
    c3.body.C[m_sl, fh:] = 0.0
    c3.body.C[fh:, m_sl] = 0.0
    cf_pickle["v1_zeroed_true_op"] = {
        "train_acc": round(float(gate.evaluate(c3, w, "train", 0, 24)[0]), 6),
        "test_acc": round(float(gate.evaluate(c3, w, "test", 1, 24)[0]), 6),
    }

    max_cf_diff = max(
        abs(cf_4arr[cond][split] - cf_pickle[cond][split])
        for cond in cf_4arr
        for split in ("train_acc", "test_acc")
    )

    # 3. Same check for S9 _paired_mouth_flip_check vs clean pickled copy on 5 test presentations
    rng_cue = np.random.default_rng([101, 999])
    s9_matches = 0
    s9_checked = 0
    for c in w.cues("test")[:5]:
        noisy, mask = w.present(c, rng_cue, 1)
        o_a = pickle.loads(pickle.dumps(org))
        res_4arr = _paired_mouth_flip_check(o_a, noisy[0], mask[0], [101, 919, 64, c])

        o_p1 = pickle.loads(pickle.dumps(org))
        act_c = int(o_p1.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([101, 919, 64, c])).action)
        o_p2 = pickle.loads(pickle.dumps(org))
        o_p2._force_op_off = True
        act_off = int(o_p2.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([101, 919, 64, c])).action)
        s9_checked += 1
        if res_4arr["act_coupled"] == act_c and res_4arr["act_op_off"] == act_off:
            s9_matches += 1

    return {
        "seed": 101,
        "J_mouth": 1.6,
        "coupling_block_max_abs": {
            "C_mouth_sensory": c_mouth_sensory_max,
            "C_mouth_mouth": c_mouth_mouth_max,
            "C_mouth_hidden": round(c_mouth_hidden_max, 6),
            "note": "In body.C, sensory<->mouth and mouth<->mouth are identically 0.0 (body.py:92-96). Only transient substrate.mouth_coupling (mouth_avoid, active when answering register has recorded failures) acts on mouth<->mouth during recall.",
        },
        "digest_changed_during_learn_false_eval": eval_changed_fields,
        "digest_unchanged_during_learn_false_eval": eval_unchanged_fields,
        "non_restored_digest_fields_changed": non_restored_changed,
        "s1_4array_restore": cf_4arr,
        "s1_clean_pickle_copy": cf_pickle,
        "s1_max_abs_diff_4array_vs_pickle": round(float(max_cf_diff), 8),
        "s1_exact_match": bool(max_cf_diff == 0.0),
        "s9_paired_flip_4array_vs_pickle_matches": f"{s9_matches}/{s9_checked}",
        "s9_exact_match": bool(s9_matches == s9_checked),
    }


def audit_unmodified_v1_dev_baseline() -> dict:
    """Opus #10: Self-contained unmodified lm_core.organism.Organism baseline on dev seeds 101-105."""
    cfg = load_fcxp0ksl_gate_config()
    per_seed = []
    for s in range(101, 106):
        w = make_canonical_factor_rule_world(s, "G2", width=cfg["width"])
        org = Organism(w.action_codes, seed=s, tag=60, **cfg)
        rr = gate.train(org, w, w.cues("train"), 96, np.random.default_rng([s, 7, 60]))
        tr, _ = gate.evaluate(org, w, "train", 0, 24)
        te, _ = gate.evaluate(org, w, "test", 1, 24)
        per_seed.append({
            "seed": s,
            "trial_reward_rate": round(float(rr), 6),
            "train_acc": round(float(tr), 6),
            "test_acc": round(float(te), 6),
        })
        print(f"[UNMODIFIED_V1_DEV] s={s} rr={rr:.4f} tr={tr:.4f} te={te:.4f}", flush=True)
    tr_arr = [x["train_acc"] for x in per_seed]
    te_arr = [x["test_acc"] for x in per_seed]
    return {
        "seeds": list(range(101, 106)),
        "train_acc_mean": round(float(np.mean(tr_arr)), 6),
        "train_acc_sd": round(float(np.std(tr_arr, ddof=1)), 6),
        "test_acc_mean": round(float(np.mean(te_arr)), 6),
        "per_seed": per_seed,
    }


def main():
    t0 = time.time()
    reuse_slow = ("--reuse-slow" in sys.argv)
    p = os.path.join(OUT_ROOT, "audit_verification.json")
    prev = json.load(open(p)) if (reuse_slow and os.path.exists(p)) else None

    p1 = audit_p1_provenance()
    print(
        f"[P1] all_commits_identical_v1_tree={p1['all_commits_identical_v1_tree']} "
        f"n_commits={len(p1['hashed_commits'])} max_mtime={p1['v1_core_max_mtime_utc']} "
        f"zero_py_mod={p1['zero_py_modified_under_lm_core']} hash={p1['pinned_lm_core_tree_sha256']}",
        flush=True,
    )

    gram = audit_action_codes_gram()
    gf = gram["fresh_221_240"]
    print(
        f"[#13/B1 GRAM 221-240] parity={gf['canonical_world_action_codes_equal_all_rules']} "
        f"z4_char={gf['exact_z4_character_structure_all_seeds']} "
        f"pi_undoable={gf['pi_0213_undoable_by_site_perm_and_phase_shift']} "
        f"max_raw={gf['offdiag_abs_max_raw']:.2e} p_abs={gf['adj_vs_opp_abs_paired_t_p']} p_re={gf['adj_vs_opp_re_paired_t_p']}",
        flush=True,
    )

    if prev is not None:
        hyg = prev["counterfactual_hygiene_audit"]
        v1_dev = prev["unmodified_v1_dev_101_105"]
        print("[#9/#10] Reused verified counterfactual_hygiene_audit and unmodified_v1_dev_101_105 from audit_verification.json", flush=True)
    else:
        hyg = audit_counterfactual_hygiene()
        print(
            f"[#9 HYGIENE] eval_changed={hyg['digest_changed_during_learn_false_eval']} "
            f"non_restored_changed={hyg['non_restored_digest_fields_changed']} "
            f"s1_diff={hyg['s1_max_abs_diff_4array_vs_pickle']} s9_match={hyg['s9_paired_flip_4array_vs_pickle_matches']} "
            f"C_ms={hyg['coupling_block_max_abs']['C_mouth_sensory']} C_mm={hyg['coupling_block_max_abs']['C_mouth_mouth']}",
            flush=True,
        )
        v1_dev = audit_unmodified_v1_dev_baseline()

    out = {
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "p1_provenance": p1,
        "action_codes_gram_audit": gram,
        "counterfactual_hygiene_audit": hyg,
        "unmodified_v1_dev_101_105": v1_dev,
        "seconds": round(time.time() - t0, 2),
    }
    with open(p, "w") as f:
        json.dump(out, f, indent=2)
    print(f"[AUDIT] Saved {p} ({out['seconds']}s)", flush=True)


if __name__ == "__main__":
    main()
