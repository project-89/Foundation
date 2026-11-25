"""
Track 1 (v2.1) Frozen Preregistered Evaluation Runner
=====================================================

Executes ALL 4 falsification tests, ablations, leaky-gate sweeps, per-edge symmetric controls,
operating-band comparisons, and seed-level statistical tests (ddof=1 SD, 95% t-CI, exact sign &
Wilcoxon p-values) with:
  - bell_hold = False EVERYWHERE (unfrozen physical-time traces)
  - M2 gate fallback bug fixed (pm_active=False => g_roll = 0.0 ALWAYS)
  - Matched body RNG (`rng`) AND Pacemaker RNG (`pm_rng`) across every arm
  - True post-release peak amplitudes & rail-hit counts separated from cue-clamped release
  - Strict joint register+mouth exact metrics
  - Per-hop integrated W_seq push logging

Strictly separates:
  1. Dev verification (`--suite dev`, seeds 101-105, n=5)
  2. Preregistered frozen fresh-seed test (`--suite fresh`, unused seeds 201-210, n=10)
  3. Or both (`--suite both`, storing dev, fresh, and Step A verification together in results.json)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/directed_seq_v2_1/.numba_cache"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

import numpy as np

from seq_organism_v2_1 import (
    AMP_MAX,
    SeqConfigV21,
    SeqOrganismV21,
    complex_asymmetry_index,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    hermitian_symmetrize_blocks,
    make_cues_and_actions,
    symmetrize_ctx,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
FRESH_SEEDS = [201, 202, 203, 204, 205, 206, 207, 208, 209, 210]
OUT_DIR = Path("/Users/parzival/workspace/foundation-scratch/directed_seq_v2_1")
MOUTH_COH_THRESH = 0.68

# Exact Student-t 97.5% quantiles for two-sided 95% CI (df = n - 1)
_T_CRIT_95 = {
    1: 12.706205,
    2: 4.302653,
    3: 3.182446,
    4: 2.776445,
    5: 2.570582,
    6: 2.446912,
    7: 2.364624,
    8: 2.306004,
    9: 2.262157,
    14: 2.144787,
    19: 2.093024,
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def seed_stats(vals: list[float]) -> dict:
    """Seed-level descriptive statistics using sample SD (ddof=1) and exact Student-t 95% CI."""
    arr = np.asarray(vals, dtype=np.float64)
    n = int(len(arr))
    mean = float(np.mean(arr)) if n > 0 else 0.0
    sd = float(np.std(arr, ddof=1)) if n > 1 else 0.0
    t_crit = _T_CRIT_95.get(n - 1, 1.96)
    ci_half = float(t_crit * sd / math.sqrt(n)) if n > 1 else 0.0
    return {
        "n_seeds": n,
        "mean": round(mean, 6),
        "sd_ddof1": round(sd, 6),
        "ci95_half": round(ci_half, 6),
        "ci95_low": round(mean - ci_half, 6),
        "ci95_high": round(mean + ci_half, 6),
        "median": round(float(np.median(arr)), 6) if n > 0 else 0.0,
        "min": round(float(np.min(arr)), 6) if n > 0 else 0.0,
        "max": round(float(np.max(arr)), 6) if n > 0 else 0.0,
    }


def paired_seed_test(treat: list[float], ctrl: list[float]) -> dict:
    """Exact paired seed-level comparison: win/tie/loss counts, exact binomial sign p, exact Wilcoxon signed-rank p."""
    t_arr = np.asarray(treat, dtype=np.float64)
    c_arr = np.asarray(ctrl, dtype=np.float64)
    diffs = t_arr - c_arr
    wins = int(np.sum(diffs > 1e-12))
    losses = int(np.sum(diffs < -1e-12))
    ties = int(len(diffs) - wins - losses)
    n_eff = wins + losses

    # Exact two-sided binomial sign-test p-value
    if n_eff == 0:
        sign_p = 1.0
    else:
        k_hi = max(wins, losses)
        tail = sum(math.comb(n_eff, k) for k in range(k_hi, n_eff + 1)) / (2.0 ** n_eff)
        sign_p = min(1.0, 2.0 * tail)

    # Exact two-sided Wilcoxon signed-rank p-value via exact enumeration (exact for n_eff <= 16)
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        wilcoxon_p = 1.0
    else:
        abs_nz = np.abs(nz)
        # Average ranks for ties
        order = np.argsort(abs_nz)
        ranks = np.empty(m, dtype=np.float64)
        i = 0
        while i < m:
            j = i
            while j + 1 < m and abs(abs_nz[order[j + 1]] - abs_nz[order[i]]) <= 1e-12:
                j += 1
            avg_rank = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                ranks[order[k]] = avg_rank
            i = j + 1
        w_obs = float(np.sum(ranks[nz > 0]))
        w_tot = float(np.sum(ranks))
        dist_obs = abs(w_obs - 0.5 * w_tot)
        # Enumerate all 2^m sign assignments
        extreme = 0
        total_assign = 1 << m
        for mask in range(total_assign):
            w_cur = 0.0
            for bit in range(m):
                if (mask >> bit) & 1:
                    w_cur += ranks[bit]
            if abs(w_cur - 0.5 * w_tot) >= dist_obs - 1e-12:
                extreme += 1
        wilcoxon_p = extreme / float(total_assign)

    st = seed_stats(diffs.tolist())
    return {
        "mean_diff": st["mean"],
        "sd_diff_ddof1": st["sd_ddof1"],
        "ci95_diff_half": st["ci95_half"],
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "exact_sign_p_two_sided": round(float(sign_p), 6),
        "exact_wilcoxon_p_two_sided": round(float(wilcoxon_p), 6),
    }


def count_cyclic_prefix_hops(seq: list[int], cycle: list[int]) -> int:
    n = 0
    L = len(cycle)
    for k, val in enumerate(seq):
        if val == cycle[k % L]:
            n += 1
        else:
            break
    return max(0, n - 1)


def score_chain_rollout(
    reg_seq: list[int],
    target_homes: list[int],
    mouth_seq: list[int],
    dwell_mouth: list[int],
    target_actions: list[int],
) -> dict:
    prefix = 0
    for a, b in zip(reg_seq, target_homes):
        if a == b:
            prefix += 1
        else:
            break
    mprefix = 0
    for a, b in zip(mouth_seq, target_actions):
        if a == b:
            mprefix += 1
        else:
            break
    reg_exact = (reg_seq == target_homes)
    mouth_exact = (mouth_seq == target_actions)
    dmouth_exact = (dwell_mouth == target_actions)
    return {
        "reg_exact": reg_exact,
        "reg_prefix4": (len(reg_seq) >= 4 and reg_seq[:4] == target_homes),
        "reached_d": (target_homes[-1] in reg_seq),
        "steps_advanced": max(prefix - 1, 0),
        "stalled_a": (reg_seq == [target_homes[0]]),
        "bounced_ab": (
            len(reg_seq) >= 3
            and reg_seq[0] == target_homes[0]
            and reg_seq[1] == target_homes[1]
            and reg_seq[2] == target_homes[0]
        ),
        "mouth_exact": mouth_exact,
        "mouth_prefix4": (len(mouth_seq) >= 4 and mouth_seq[:4] == target_actions),
        "mouth_steps_advanced": max(mprefix - 1, 0),
        "dwell_mouth_exact": dmouth_exact,
        "dwell_mouth_prefix4": (len(dwell_mouth) >= 4 and dwell_mouth[:4] == target_actions),
        "joint_exact": (reg_exact and mouth_exact and dmouth_exact),
    }


def score_horizon_slice(
    out: dict,
    target_homes: list[int],
    target_actions: list[int],
    max_samples: int,
    coh_thresh: float = MOUTH_COH_THRESH,
) -> dict:
    p = out["power_traj"][:max_samples]
    ma = out["mouth_actions"][:max_samples]
    ms = out["mouth_scores"][:max_samples]
    rseq, rdwells, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(ma, ms, coherence_thresh=coh_thresh, min_dwell_samples=4, dt_per_sample=0.02)
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    sc = score_chain_rollout(rseq, target_homes, mseq, dm, target_actions)
    sc["dwells_tu"] = rdwells
    return sc


# -------------------------------------------------------------------------------------------------
# TEST 1: PACEMAKER-GATED EP NON-INTERFERENCE, LEAKY-GATE SWEEP & TRAIN-VS-EVAL SEPARATION
# -------------------------------------------------------------------------------------------------
def run_test1(seeds: list[int], cfg: SeqConfigV21) -> dict:
    leaky_floors = [0.0, 0.01, 0.05]
    per_seed = []

    for seed in seeds:
        cues, actions = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
        targets = [0, 1, 2, 3]
        n_episodes = 18

        org_pm = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        org_zero = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        org_broken = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        org_leaky_01 = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        org_leaky_05 = SeqOrganismV21(actions, seed=seed, cfg=cfg)

        max_pm_gate_train = 0.0
        max_pm_end_phase = 0.0
        for _ in range(n_episodes):
            for o in (org_pm, org_zero, org_broken, org_leaky_01, org_leaky_05):
                o.run_iti()
            for idx in range(4):
                r_pm = org_pm.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                    target_action=targets[idx], run_ep=True,
                    seq_scale_broadcast=cfg.seq_scale, pm_gate_mode=1, pm_gate_floor=0.0,
                )
                max_pm_gate_train = max(max_pm_gate_train, r_pm["max_gate_during_encode_ep"])
                max_pm_end_phase = max(max_pm_end_phase, r_pm["pm_end_phase"])

                org_zero.present_cue(
                    cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                    target_action=targets[idx], run_ep=True,
                    seq_scale_broadcast=cfg.seq_scale, pm_gate_mode=1, pm_gate_floor=0.0,
                )
                org_broken.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                    target_action=targets[idx], run_ep=True,
                    seq_scale_broadcast=cfg.seq_scale, pm_gate_mode=0, pm_gate_floor=0.0,
                )
                org_leaky_01.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                    target_action=targets[idx], run_ep=True,
                    seq_scale_broadcast=cfg.seq_scale, pm_gate_mode=1, pm_gate_floor=0.01,
                )
                org_leaky_05.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                    target_action=targets[idx], run_ep=True,
                    seq_scale_broadcast=cfg.seq_scale, pm_gate_mode=1, pm_gate_floor=0.05,
                )

        # Cloned EP comparison on identical pre-EP state/RNG/PM-RNG
        mask = np.ones(cfg.width, dtype=bool)
        clone_no = org_pm.clone()
        clone_no.W_seq_c[:] = 0j
        clone_no.W_seq_r[:] = 0.0
        clone_no.W_ctx[:] = 0.0
        clone_no.present_cue(
            cues[0], mask, learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
            pm_gate_mode=1, pm_gate_floor=0.0,
            rng=np.random.default_rng(seed + 71000), pm_rng=np.random.default_rng(seed + 171000),
        )
        reg0 = int(np.argmax(clone_no.register_powers()))
        grad_zero, _ = clone_no.ep_measure_and_write(
            cues[0], mask, actions[targets[0]], reg0, seq_scale_broadcast=0.0, pm_gate_mode=1, pm_gate_floor=0.0,
            rng=np.random.default_rng(seed + 71500), pm_rng=np.random.default_rng(seed + 171500),
        )

        def complex_cos(a, b):
            num = np.real(np.vdot(a, b))
            den = np.linalg.norm(a) * np.linalg.norm(b) + 1e-12
            return float(num / den)

        leaky_ep_metrics = {}
        clone_with_eps0 = None
        g_ep_with = 0.0
        for eps in leaky_floors:
            cl = org_pm.clone()
            cl.present_cue(
                cues[0], mask, learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
                pm_gate_mode=1, pm_gate_floor=eps,
                rng=np.random.default_rng(seed + 71000), pm_rng=np.random.default_rng(seed + 171000),
            )
            g_cl, mg_cl = cl.ep_measure_and_write(
                cues[0], mask, actions[targets[0]], reg0, seq_scale_broadcast=cfg.seq_scale,
                pm_gate_mode=1, pm_gate_floor=eps,
                rng=np.random.default_rng(seed + 71500), pm_rng=np.random.default_rng(seed + 171500),
            )
            if eps == 0.0:
                clone_with_eps0 = cl
                g_ep_with = mg_cl
            leaky_ep_metrics[str(eps)] = {
                "grad_max_abs_diff": float(np.max(np.abs(g_cl - grad_zero))),
                "grad_rel_frob_err": float(np.linalg.norm(g_cl - grad_zero) / (np.linalg.norm(grad_zero) + 1e-12)),
                "grad_cos": complex_cos(g_cl, grad_zero),
                "max_gate_in_ep": float(mg_cl),
            }

        cl_brk = org_pm.clone()
        cl_brk.present_cue(
            cues[0], mask, learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
            pm_gate_mode=1, pm_gate_floor=0.0,
            rng=np.random.default_rng(seed + 71000), pm_rng=np.random.default_rng(seed + 171000),
        )
        grad_broken, _ = cl_brk.ep_measure(
            cues[0], mask, actions[targets[0]], reg0, seq_scale_broadcast=cfg.seq_scale,
            pm_gate_mode=0, pm_gate_floor=0.0,
            rng=np.random.default_rng(seed + 71500), pm_rng=np.random.default_rng(seed + 171500),
        )
        rel_err_broken = float(np.linalg.norm(grad_broken - grad_zero) / (np.linalg.norm(grad_zero) + 1e-12))

        # Noisy recall accuracy with MATCHED erng AND pm_rng at sigma=0.25 and sigma=0.55
        def eval_acc(org, eval_seed, gate_mode, gate_floor, sigma):
            erng = np.random.default_rng(eval_seed)
            pm_r = np.random.default_rng(eval_seed + 100000)
            correct = 0
            total = 0
            for idx in range(4):
                for _ in range(8):
                    noisy_cue = cues[idx] + erng.normal(0.0, sigma, size=cfg.width)
                    res = org.present_cue(
                        noisy_cue, learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
                        seq_scale_broadcast=cfg.seq_scale, pm_gate_mode=gate_mode, pm_gate_floor=gate_floor,
                        rng=erng, pm_rng=pm_r,
                    )
                    if res["action"] == targets[idx]:
                        correct += 1
                    total += 1
            return correct / total

        acc_25 = {
            "pm_gated": eval_acc(org_pm, seed + 70000, 1, 0.0, 0.25),
            "zero_seq": eval_acc(org_zero, seed + 70000, 1, 0.0, 0.25),
            "leaky_0.01": eval_acc(org_leaky_01, seed + 70000, 1, 0.01, 0.25),
            "leaky_0.05": eval_acc(org_leaky_05, seed + 70000, 1, 0.05, 0.25),
            "broken_train_gated_eval": eval_acc(org_broken, seed + 70000, 1, 0.0, 0.25),
            "broken_train_broken_eval": eval_acc(org_broken, seed + 70000, 0, 0.0, 0.25),
        }
        acc_55 = {
            "pm_gated": eval_acc(org_pm, seed + 75000, 1, 0.0, 0.55),
            "zero_seq": eval_acc(org_zero, seed + 75000, 1, 0.0, 0.55),
            "leaky_0.01": eval_acc(org_leaky_01, seed + 75000, 1, 0.01, 0.55),
            "leaky_0.05": eval_acc(org_leaky_05, seed + 75000, 1, 0.05, 0.55),
            "broken_train_gated_eval": eval_acc(org_broken, seed + 75000, 1, 0.0, 0.55),
            "broken_train_broken_eval": eval_acc(org_broken, seed + 75000, 0, 0.0, 0.55),
        }

        per_seed.append({
            "seed": seed,
            "w_seq_c_frobenius": float(np.linalg.norm(org_pm.W_seq_c)),
            "w_ctx_frobenius": float(np.linalg.norm(org_pm.W_ctx)),
            "max_pm_gate_during_encode_ep": max(max_pm_gate_train, g_ep_with),
            "max_pm_end_phase_rad": max_pm_end_phase,
            "carving_stats_pm": dict(org_pm.carving_stats),
            "bit_exact_grad_max_diff": leaky_ep_metrics["0.0"]["grad_max_abs_diff"],
            "bit_exact_C_max_diff": float(np.max(np.abs(clone_with_eps0.body.C - clone_no.body.C))),
            "bit_exact_state_max_diff": float(np.max(np.abs(clone_with_eps0.state - clone_no.state))),
            "end_to_end_C_max_diff_vs_zero": {
                "pm_gated_eps0": float(np.max(np.abs(org_pm.body.C - org_zero.body.C))),
                "leaky_0.01": float(np.max(np.abs(org_leaky_01.body.C - org_zero.body.C))),
                "leaky_0.05": float(np.max(np.abs(org_leaky_05.body.C - org_zero.body.C))),
                "broken_gate": float(np.max(np.abs(org_broken.body.C - org_zero.body.C))),
            },
            "hermiticity_error": float(np.max(np.abs(org_pm.body.C - np.conj(org_pm.body.C.T)))),
            "leaky_ep_metrics": leaky_ep_metrics,
            "ep_grad_cos_broken_vs_zero": complex_cos(grad_broken, grad_zero),
            "ep_grad_rel_err_broken": rel_err_broken,
            "acc_sigma_0.25": acc_25,
            "acc_sigma_0.55": acc_55,
        })

    # Aggregate
    acc_keys = list(per_seed[0]["acc_sigma_0.25"].keys())
    summary = {
        "max_pm_gate_during_encode_ep": max(r["max_pm_gate_during_encode_ep"] for r in per_seed),
        "max_gate_during_carving_rerace": max(r["carving_stats_pm"]["max_gate_during_carving_rerace"] for r in per_seed),
        "total_carving_rerace_triggers": sum(
            r["carving_stats_pm"]["rerace_match_retry_count"] + r["carving_stats_pm"]["rerace_unused_search_count"]
            for r in per_seed
        ),
        "max_pm_end_phase_rad": max(r["max_pm_end_phase_rad"] for r in per_seed),
        "max_bit_exact_grad_diff": max(r["bit_exact_grad_max_diff"] for r in per_seed),
        "max_bit_exact_C_diff": max(r["bit_exact_C_max_diff"] for r in per_seed),
        "max_bit_exact_state_diff": max(r["bit_exact_state_max_diff"] for r in per_seed),
        "max_hermiticity_error": max(r["hermiticity_error"] for r in per_seed),
        "mean_w_seq_c_frobenius": float(np.mean([r["w_seq_c_frobenius"] for r in per_seed])),
        "end_to_end_C_max_diff_vs_zero": {
            k: seed_stats([r["end_to_end_C_max_diff_vs_zero"][k] for r in per_seed])
            for k in ("pm_gated_eps0", "leaky_0.01", "leaky_0.05", "broken_gate")
        },
        "leaky_ep_rel_err": {
            str(eps): seed_stats([r["leaky_ep_metrics"][str(eps)]["grad_rel_frob_err"] for r in per_seed])
            for eps in leaky_floors
        },
        "leaky_ep_cos": {
            str(eps): seed_stats([r["leaky_ep_metrics"][str(eps)]["grad_cos"] for r in per_seed])
            for eps in leaky_floors
        },
        "broken_ep_rel_err": seed_stats([r["ep_grad_rel_err_broken"] for r in per_seed]),
        "broken_ep_cos": seed_stats([r["ep_grad_cos_broken_vs_zero"] for r in per_seed]),
        "acc_sigma_0.25": {k: seed_stats([r["acc_sigma_0.25"][k] for r in per_seed]) for k in acc_keys},
        "acc_sigma_0.55": {k: seed_stats([r["acc_sigma_0.55"][k] for r in per_seed]) for k in acc_keys},
    }
    return {"per_seed": per_seed, "summary": summary}


# -------------------------------------------------------------------------------------------------
# TEST 2: 4-STEP CHAIN A->B->C->D (1200-STEP HORIZON, PER-EDGE SYM, ABLATIONS, FAIR BAND SWEEP)
# -------------------------------------------------------------------------------------------------
def run_test2(seeds: list[int], cfg: SeqConfigV21, n_rollouts: int = 10) -> dict:
    conditions = [
        "directed_complex",
        "directed_complex_gain1",
        "directed_complex_bidir",
        "scalar_real",
        "zero",
        "sym_norm",
        "sym_edge",
        "shuffled",
    ]
    sweep_scales_fat = [10.0, 14.0, 18.0, 22.0, 26.0, 30.0, 36.0, 44.0, 54.0]
    sweep_scales_nofat = [5.0, 7.0, 8.5, 10.0, 12.0, 15.0, 18.0, 22.0, 28.0]
    gain_sweep_vals = [1.0, 1.6, 2.4, 3.2]
    bidir_sweep_vals = [0.0, 0.1, 0.25, 0.5, 1.0]
    coh_thresh_vals = [0.55, 0.68, 0.78]

    per_seed = []

    def _empty_sweep_bucket():
        return {
            "reg_exact_12tu": [], "reg_p4_12tu": [], "mouth_exact_12tu": [],
            "dwell_mouth_exact_12tu": [], "dwell_mouth_p4_12tu": [], "joint_exact_12tu": [],
            "reg_exact_7_5tu": [], "reg_p4_7_5tu": [], "mouth_exact_7_5tu": [],
            "dwell_mouth_exact_7_5tu": [], "joint_exact_7_5tu": [],
            "mean_rel_at_hop": [],
        }

    sweep_fat_per_seed = {ss: [] for ss in sweep_scales_fat}
    sweep_nofat_per_seed = {ss: [] for ss in sweep_scales_nofat}
    gain_complex_per_seed = {g: [] for g in gain_sweep_vals}
    gain_scalar_per_seed = {g: [] for g in gain_sweep_vals}
    bidir_per_seed = {b: [] for b in bidir_sweep_vals}

    for seed in seeds:
        cues, actions = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
        targets = [0, 1, 2, 3]
        n_episodes = 16

        org = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        for _ in range(n_episodes):
            org.run_iti()
            for idx in range(4):
                org.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=targets[idx], run_ep=True,
                )

        probe_rng = np.random.default_rng(seed + 80000)
        probe_pm = np.random.default_rng(seed + 180000)
        homes, recall_acts = [], []
        for idx in range(4):
            r = org.present_cue(
                cues[idx], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
                rng=probe_rng, pm_rng=probe_pm,
            )
            homes.append(r["winner"])
            recall_acts.append(r["action"])
        distinct_homes = (len(set(homes)) == 4)

        org_shuf = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        shuf_rng = np.random.default_rng(seed + 90000)
        for _ in range(n_episodes):
            org_shuf.run_iti()
            for idx in shuf_rng.permutation(4):
                org_shuf.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=targets[idx], run_ep=True,
                )
        homes_shuf = [
            org_shuf.present_cue(
                cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
                rng=probe_rng, pm_rng=probe_pm,
            )["winner"]
            for i in range(4)
        ]

        W_dir = org.W_seq_c.copy()
        W_zero = np.zeros_like(W_dir)
        W_sym_norm = hermitian_symmetrize_blocks(W_dir, mode="norm")
        W_sym_edge = hermitian_symmetrize_blocks(W_dir, mode="edge")
        W_shuf = org_shuf.W_seq_c.copy()

        rA, rB, rC, rD = homes
        fwd_norms = [float(np.linalg.norm(W_dir[b, :, a, :])) for a, b in zip(homes[:-1], homes[1:])]
        rev_norms = [float(np.linalg.norm(W_dir[a, :, b, :])) for a, b in zip(homes[:-1], homes[1:])]
        skip_norms = [
            float(np.linalg.norm(W_dir[rC, :, rA, :])),
            float(np.linalg.norm(W_dir[rD, :, rB, :])),
            float(np.linalg.norm(W_dir[rD, :, rA, :])),
        ]

        cond_specs = {
            "directed_complex": (org, homes, W_dir, True, cfg.seq_scale, cfg.mouth_free_gain, 0.0),
            "directed_complex_gain1": (org, homes, W_dir, True, cfg.seq_scale, 1.0, 0.0),
            "directed_complex_bidir": (org, homes, W_dir, True, cfg.seq_scale, 1.0, 1.0),
            "scalar_real": (org, homes, W_dir, False, cfg.seq_scale, cfg.mouth_free_gain, 0.0),
            "zero": (org, homes, W_zero, True, 0.0, cfg.mouth_free_gain, 0.0),
            "sym_norm": (org, homes, W_sym_norm, True, cfg.seq_scale, cfg.mouth_free_gain, 0.0),
            "sym_edge": (org, homes, W_sym_edge, True, cfg.seq_scale, cfg.mouth_free_gain, 0.0),
            "shuffled": (org_shuf, homes_shuf, W_shuf, True, cfg.seq_scale, cfg.mouth_free_gain, 0.0),
        }

        seed_cond = {}
        for cname, (model, thomes, Wmat, use_c, s_scale, m_gain, h_from_m) in cond_specs.items():
            # SF4: MATCHED body RNG AND Pacemaker RNG across every condition!
            erng = np.random.default_rng(seed + 85000)
            pm_r = np.random.default_rng(seed + 185000)

            sc12_list, sc75_list = [], []
            coh_thresh_joint_75 = {str(th): [] for th in coh_thresh_vals}
            coh_thresh_joint_12 = {str(th): [] for th in coh_thresh_vals}
            dwells_exact_12 = []
            d_hold_dwells_after_p4 = []
            d_held_to_end_given_p4 = []
            cohs_all = []
            hop_pushes_to, hop_pushes_other, hop_rels = [], [], []
            init_unit_peaks, post_unit_peaks, post_reg_l2_peaks = [], [], []
            rail_hits_h, rail_hits_a = 0, 0
            cue_gates, roll_pm_Rs = [], []
            sample_rows = []

            for r in range(n_rollouts):
                out = model.free_roll(
                    cues[0],
                    cue_steps=180,
                    roll_steps=1200,  # SF6: long fixed horizon (12.0 tu)!
                    seq_scale=s_scale,
                    ctx_gain=0.0,
                    use_complex_seq=use_c,
                    mouth_from_hidden_scale=m_gain,
                    hidden_from_mouth_scale=h_from_m,
                    W_seq_c_override=Wmat if use_c else None,
                    mouth_coherence_thresh=MOUTH_COH_THRESH,
                    rng=erng,
                    pm_rng=pm_r,
                )
                sc12 = score_chain_rollout(
                    out["sequence"], thomes, out["mouth_sequence"], out["dwell_spoken_actions"], targets
                )
                sc75 = score_horizon_slice(out, thomes, targets, max_samples=376, coh_thresh=MOUTH_COH_THRESH)
                sc12_list.append(sc12)
                sc75_list.append(sc75)

                if cname in ("directed_complex", "scalar_real"):
                    for th in coh_thresh_vals:
                        s_th12 = score_horizon_slice(out, thomes, targets, max_samples=len(out["power_traj"]), coh_thresh=th)
                        s_th75 = score_horizon_slice(out, thomes, targets, max_samples=376, coh_thresh=th)
                        coh_thresh_joint_12[str(th)].append(s_th12["joint_exact"])
                        coh_thresh_joint_75[str(th)].append(s_th75["joint_exact"])

                if sc12["reg_exact"]:
                    dwells_exact_12.append(out["dwells_tu"])
                if sc12["reg_prefix4"]:
                    d_hold_dwells_after_p4.append(out["dwells_tu"][3])
                    d_held_to_end_given_p4.append(len(out["sequence"]) == 4)

                if out["dwell_spoken_coherences"]:
                    cohs_all.append(float(np.mean(out["dwell_spoken_coherences"])))
                for hl in out["hop_logs"]:
                    hop_pushes_to.append(hl["int_seq_push_to"])
                    hop_pushes_other.append(hl["int_seq_push_other_max"])
                    hop_rels.append(hl["prev_rel_gate_at_hop"])

                init_unit_peaks.append(out["init_clamped_peak_unit_amp"])
                post_unit_peaks.append(out["post_release_peak_unit_amp"])
                post_reg_l2_peaks.append(out["post_release_peak_reg_l2_norm"])
                rail_hits_h += out["post_release_rail_hits_hidden"]
                rail_hits_a += out["post_release_rail_hits_all"]
                cue_gates.append(out["cue_max_gate"])
                roll_pm_Rs.append(out["roll_mean_pm_R"])

                if r < 2:
                    lmap = {h: lbl for h, lbl in zip(thomes, ["A", "B", "C", "D"])}
                    sample_rows.append({
                        "reg": [lmap.get(x, f"r{x}") for x in out["sequence"]],
                        "dwells": [round(d, 2) for d in out["dwells_tu"]],
                        "mouth": out["mouth_sequence"],
                        "dwell_mouth": out["dwell_spoken_actions"],
                        "hop_pushes_to": [hl["int_seq_push_to"] for hl in out["hop_logs"][:4]],
                    })

            asym = complex_asymmetry_index(Wmat) if use_c else float(
                np.linalg.norm(model.W_seq_r - model.W_seq_r.T) / (np.linalg.norm(model.W_seq_r + model.W_seq_r.T) + 1e-12)
            )
            seed_cond[cname] = {
                "joint_exact_12tu": float(np.mean([s["joint_exact"] for s in sc12_list])),
                "reg_exact_12tu": float(np.mean([s["reg_exact"] for s in sc12_list])),
                "reg_prefix4_12tu": float(np.mean([s["reg_prefix4"] for s in sc12_list])),
                "mouth_exact_12tu": float(np.mean([s["mouth_exact"] for s in sc12_list])),
                "dwell_mouth_exact_12tu": float(np.mean([s["dwell_mouth_exact"] for s in sc12_list])),
                "stalled_a_12tu": float(np.mean([s["stalled_a"] for s in sc12_list])),
                "bounced_ab_12tu": float(np.mean([s["bounced_ab"] for s in sc12_list])),
                "joint_exact_7_5tu": float(np.mean([s["joint_exact"] for s in sc75_list])),
                "reg_exact_7_5tu": float(np.mean([s["reg_exact"] for s in sc75_list])),
                "reg_prefix4_7_5tu": float(np.mean([s["reg_prefix4"] for s in sc75_list])),
                "mouth_exact_7_5tu": float(np.mean([s["mouth_exact"] for s in sc75_list])),
                "dwell_mouth_exact_7_5tu": float(np.mean([s["dwell_mouth_exact"] for s in sc75_list])),
                "stalled_a_7_5tu": float(np.mean([s["stalled_a"] for s in sc75_list])),
                "mean_D_hold_tu_given_p4": float(np.mean(d_hold_dwells_after_p4)) if d_hold_dwells_after_p4 else 0.0,
                "D_held_to_12tu_given_p4": float(np.mean(d_held_to_end_given_p4)) if d_held_to_end_given_p4 else 0.0,
                "mean_spoken_coherence": float(np.mean(cohs_all)) if cohs_all else 0.0,
                "mean_hop_push_to": float(np.mean(hop_pushes_to)) if hop_pushes_to else 0.0,
                "mean_hop_push_other_max": float(np.mean(hop_pushes_other)) if hop_pushes_other else 0.0,
                "mean_rel_gate_at_hop": float(np.mean(hop_rels)) if hop_rels else 0.0,
                "init_clamped_peak_unit_amp": float(max(init_unit_peaks)),
                "post_release_peak_unit_amp": float(max(post_unit_peaks)),
                "post_release_peak_reg_l2_norm": float(max(post_reg_l2_peaks)),
                "post_release_rail_hits_hidden": int(rail_hits_h),
                "post_release_rail_hits_all": int(rail_hits_a),
                "max_cue_gate": float(max(cue_gates)),
                "mean_pm_R": float(np.mean(roll_pm_Rs)),
                "asymmetry": asym,
                "mean_exact_dwells_12tu": [float(x) for x in np.mean(dwells_exact_12, axis=0)] if dwells_exact_12 else None,
                "coh_thresh_sweep_12tu": {k: float(np.mean(v)) for k, v in coh_thresh_joint_12.items()} if cname in ("directed_complex", "scalar_real") else None,
                "coh_thresh_sweep_7_5tu": {k: float(np.mean(v)) for k, v in coh_thresh_joint_75.items()} if cname in ("directed_complex", "scalar_real") else None,
                "samples": sample_rows,
            }

        # SF5: Mouth-gain ablation across BOTH complex and scalar (5 rollouts/seed, matched rng+pm_rng)
        for gval in gain_sweep_vals:
            for use_c, bucket in [(True, gain_complex_per_seed[gval]), (False, gain_scalar_per_seed[gval])]:
                erng = np.random.default_rng(seed + 88000)
                pm_r = np.random.default_rng(seed + 188000)
                j75, j12, m12 = [], [], []
                for _ in range(5):
                    out = org.free_roll(
                        cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                        use_complex_seq=use_c, mouth_from_hidden_scale=gval, hidden_from_mouth_scale=0.0,
                        mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pm_r,
                    )
                    s12 = score_chain_rollout(out["sequence"], homes, out["mouth_sequence"], out["dwell_spoken_actions"], targets)
                    s75 = score_horizon_slice(out, homes, targets, 376, MOUTH_COH_THRESH)
                    j75.append(s75["joint_exact"])
                    j12.append(s12["joint_exact"])
                    m12.append(s12["mouth_exact"])
                bucket.append({"joint_7_5tu": float(np.mean(j75)), "joint_12tu": float(np.mean(j12)), "mouth_12tu": float(np.mean(m12))})

        # SF5: Bidirectional mouth feedback sweep hidden_from_mouth_scale in {0.0, 0.1, 0.25, 0.5, 1.0}
        for bval in bidir_sweep_vals:
            erng = np.random.default_rng(seed + 88500)
            pm_r = np.random.default_rng(seed + 188500)
            j75, j12, stall = [], [], []
            for _ in range(5):
                out = org.free_roll(
                    cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                    use_complex_seq=True, mouth_from_hidden_scale=cfg.mouth_free_gain, hidden_from_mouth_scale=bval,
                    mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pm_r,
                )
                s12 = score_chain_rollout(out["sequence"], homes, out["mouth_sequence"], out["dwell_spoken_actions"], targets)
                s75 = score_horizon_slice(out, homes, targets, 376, MOUTH_COH_THRESH)
                j75.append(s75["joint_exact"])
                j12.append(s12["joint_exact"])
                stall.append(s12["stalled_a"])
            bidir_per_seed[bval].append({"joint_7_5tu": float(np.mean(j75)), "joint_12tu": float(np.mean(j12)), "stalled_a_12tu": float(np.mean(stall))})

        # M5: Fair seq_scale operating-band sweep WITH vs WITHOUT fatigue-gated release (5 rollouts/seed)
        for ss in sweep_scales_fat:
            erng = np.random.default_rng(seed + 86000)
            pm_r = np.random.default_rng(seed + 186000)
            b = _empty_sweep_bucket()
            for _ in range(5):
                out = org.free_roll(
                    cues[0], cue_steps=180, roll_steps=1200, seq_scale=ss, ctx_gain=0.0,
                    mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                    rng=erng, pm_rng=pm_r,
                )
                s12 = score_chain_rollout(out["sequence"], homes, out["mouth_sequence"], out["dwell_spoken_actions"], targets)
                s75 = score_horizon_slice(out, homes, targets, 376, MOUTH_COH_THRESH)
                b["reg_exact_12tu"].append(s12["reg_exact"])
                b["reg_p4_12tu"].append(s12["reg_prefix4"])
                b["mouth_exact_12tu"].append(s12["mouth_exact"])
                b["dwell_mouth_exact_12tu"].append(s12["dwell_mouth_exact"])
                b["dwell_mouth_p4_12tu"].append(s12["dwell_mouth_prefix4"])
                b["joint_exact_12tu"].append(s12["joint_exact"])
                b["reg_exact_7_5tu"].append(s75["reg_exact"])
                b["reg_p4_7_5tu"].append(s75["reg_prefix4"])
                b["mouth_exact_7_5tu"].append(s75["mouth_exact"])
                b["dwell_mouth_exact_7_5tu"].append(s75["dwell_mouth_exact"])
                b["joint_exact_7_5tu"].append(s75["joint_exact"])
                for hl in out["hop_logs"][:3]:
                    b["mean_rel_at_hop"].append(hl["prev_rel_gate_at_hop"])
            sweep_fat_per_seed[ss].append({k: float(np.mean(v)) if v else 0.0 for k, v in b.items()})

        for ss in sweep_scales_nofat:
            erng = np.random.default_rng(seed + 86000)  # EXACT SAME noise draws as with-fatigue!
            pm_r = np.random.default_rng(seed + 186000)
            b = _empty_sweep_bucket()
            for _ in range(5):
                out = org.free_roll(
                    cues[0], cue_steps=180, roll_steps=1200, seq_scale=ss, ctx_gain=0.0,
                    fat_charge=0.0, fat_inh=0.0, fat_rel_thresh=0.0,
                    mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                    rng=erng, pm_rng=pm_r,
                )
                s12 = score_chain_rollout(out["sequence"], homes, out["mouth_sequence"], out["dwell_spoken_actions"], targets)
                s75 = score_horizon_slice(out, homes, targets, 376, MOUTH_COH_THRESH)
                b["reg_exact_12tu"].append(s12["reg_exact"])
                b["reg_p4_12tu"].append(s12["reg_prefix4"])
                b["mouth_exact_12tu"].append(s12["mouth_exact"])
                b["dwell_mouth_exact_12tu"].append(s12["dwell_mouth_exact"])
                b["dwell_mouth_p4_12tu"].append(s12["dwell_mouth_prefix4"])
                b["joint_exact_12tu"].append(s12["joint_exact"])
                b["reg_exact_7_5tu"].append(s75["reg_exact"])
                b["reg_p4_7_5tu"].append(s75["reg_prefix4"])
                b["mouth_exact_7_5tu"].append(s75["mouth_exact"])
                b["dwell_mouth_exact_7_5tu"].append(s75["dwell_mouth_exact"])
                b["joint_exact_7_5tu"].append(s75["joint_exact"])
                b["mean_rel_at_hop"].append(1.0)
            sweep_nofat_per_seed[ss].append({k: float(np.mean(v)) if v else 0.0 for k, v in b.items()})

        per_seed.append({
            "seed": seed,
            "homes": homes,
            "recall_acts": recall_acts,
            "distinct_homes": distinct_homes,
            "fwd_block_norms": fwd_norms,
            "rev_block_norms": rev_norms,
            "skip_block_norms": skip_norms,
            "carving_stats": dict(org.carving_stats),
            "conditions": seed_cond,
        })

    # Summaries with ddof=1 SD and 95% CIs
    summary = {}
    for cname in conditions:
        summary[cname] = {
            "joint_exact_12tu": seed_stats([r["conditions"][cname]["joint_exact_12tu"] for r in per_seed]),
            "reg_exact_12tu": seed_stats([r["conditions"][cname]["reg_exact_12tu"] for r in per_seed]),
            "reg_prefix4_12tu": seed_stats([r["conditions"][cname]["reg_prefix4_12tu"] for r in per_seed]),
            "mouth_exact_12tu": seed_stats([r["conditions"][cname]["mouth_exact_12tu"] for r in per_seed]),
            "dwell_mouth_exact_12tu": seed_stats([r["conditions"][cname]["dwell_mouth_exact_12tu"] for r in per_seed]),
            "joint_exact_7_5tu": seed_stats([r["conditions"][cname]["joint_exact_7_5tu"] for r in per_seed]),
            "reg_exact_7_5tu": seed_stats([r["conditions"][cname]["reg_exact_7_5tu"] for r in per_seed]),
            "mouth_exact_7_5tu": seed_stats([r["conditions"][cname]["mouth_exact_7_5tu"] for r in per_seed]),
            "stalled_a_7_5tu": float(np.mean([r["conditions"][cname]["stalled_a_7_5tu"] for r in per_seed])),
            "stalled_a_12tu": float(np.mean([r["conditions"][cname]["stalled_a_12tu"] for r in per_seed])),
            "bounced_ab_12tu": float(np.mean([r["conditions"][cname]["bounced_ab_12tu"] for r in per_seed])),
            "mean_D_hold_tu_given_p4": float(np.mean([r["conditions"][cname]["mean_D_hold_tu_given_p4"] for r in per_seed])),
            "D_held_to_12tu_given_p4": float(np.mean([r["conditions"][cname]["D_held_to_12tu_given_p4"] for r in per_seed])),
            "mean_spoken_coherence": float(np.mean([r["conditions"][cname]["mean_spoken_coherence"] for r in per_seed])),
            "mean_hop_push_to": float(np.mean([r["conditions"][cname]["mean_hop_push_to"] for r in per_seed])),
            "mean_hop_push_other_max": float(np.mean([r["conditions"][cname]["mean_hop_push_other_max"] for r in per_seed])),
            "mean_rel_gate_at_hop": float(np.mean([r["conditions"][cname]["mean_rel_gate_at_hop"] for r in per_seed])),
            "init_clamped_peak_unit_amp": max(r["conditions"][cname]["init_clamped_peak_unit_amp"] for r in per_seed),
            "post_release_peak_unit_amp": max(r["conditions"][cname]["post_release_peak_unit_amp"] for r in per_seed),
            "post_release_peak_reg_l2_norm": max(r["conditions"][cname]["post_release_peak_reg_l2_norm"] for r in per_seed),
            "total_rail_hits_hidden": sum(r["conditions"][cname]["post_release_rail_hits_hidden"] for r in per_seed),
            "total_rail_hits_all": sum(r["conditions"][cname]["post_release_rail_hits_all"] for r in per_seed),
            "mean_asymmetry": float(np.mean([r["conditions"][cname]["asymmetry"] for r in per_seed])),
        }

    # Paired seed-level tests vs every control (on BOTH 12tu and 7.5tu strict joint exact!)
    paired = {}
    for ctrl in ("scalar_real", "zero", "sym_norm", "sym_edge", "shuffled", "directed_complex_gain1", "directed_complex_bidir"):
        paired[f"directed_complex_vs_{ctrl}_joint_12tu"] = paired_seed_test(
            [r["conditions"]["directed_complex"]["joint_exact_12tu"] for r in per_seed],
            [r["conditions"][ctrl]["joint_exact_12tu"] for r in per_seed],
        )
        paired[f"directed_complex_vs_{ctrl}_joint_7_5tu"] = paired_seed_test(
            [r["conditions"]["directed_complex"]["joint_exact_7_5tu"] for r in per_seed],
            [r["conditions"][ctrl]["joint_exact_7_5tu"] for r in per_seed],
        )

    def summarize_sweep(per_seed_map):
        out_s = {}
        for ss, rows in per_seed_map.items():
            mean_rel = float(np.mean([x["mean_rel_at_hop"] for x in rows]))
            out_s[str(ss)] = {
                "effective_seq_scale": round(ss * mean_rel, 3),
                "mean_rel_at_hop": round(mean_rel, 4),
                **{k: round(float(np.mean([x[k] for x in rows])), 4) for k in rows[0].keys() if k != "mean_rel_at_hop"},
            }
        return out_s

    sweep_fat_sum = summarize_sweep(sweep_fat_per_seed)
    sweep_nofat_sum = summarize_sweep(sweep_nofat_per_seed)

    # M5: Compute exact operating-band ranges on identical criteria
    def band_range(sw, metric, thresh):
        passing_raw = [float(k) for k, v in sw.items() if v[metric] >= thresh]
        passing_eff = [v["effective_seq_scale"] for k, v in sw.items() if v[metric] >= thresh]
        if not passing_raw:
            return {"raw_scales": [], "raw_ratio": 0.0, "eff_scales": [], "eff_ratio": 0.0}
        return {
            "raw_scales": [min(passing_raw), max(passing_raw)],
            "raw_ratio": round(max(passing_raw) / min(passing_raw), 3) if min(passing_raw) > 0 else 0.0,
            "eff_scales": [round(min(passing_eff), 2), round(max(passing_eff), 2)],
            "eff_ratio": round(max(passing_eff) / min(passing_eff), 3) if min(passing_eff) > 0 else 0.0,
        }

    band_comparison = {
        "joint_exact_7_5tu_ge_0.80": {
            "with_fatigue": band_range(sweep_fat_sum, "joint_exact_7_5tu", 0.80),
            "without_fatigue": band_range(sweep_nofat_sum, "joint_exact_7_5tu", 0.80),
        },
        "reg_p4_7_5tu_ge_0.96": {
            "with_fatigue": band_range(sweep_fat_sum, "reg_p4_7_5tu", 0.96),
            "without_fatigue": band_range(sweep_nofat_sum, "reg_p4_7_5tu", 0.96),
        },
        "reg_p4_12tu_ge_0.90": {
            "with_fatigue": band_range(sweep_fat_sum, "reg_p4_12tu", 0.90),
            "without_fatigue": band_range(sweep_nofat_sum, "reg_p4_12tu", 0.90),
        },
    }

    ablations = {
        "mouth_gain_sweep_complex": {
            str(g): {k: round(float(np.mean([x[k] for x in rows])), 4) for k in rows[0]}
            for g, rows in gain_complex_per_seed.items()
        },
        "mouth_gain_sweep_scalar": {
            str(g): {k: round(float(np.mean([x[k] for x in rows])), 4) for k in rows[0]}
            for g, rows in gain_scalar_per_seed.items()
        },
        "hidden_from_mouth_sweep_complex": {
            str(b): {k: round(float(np.mean([x[k] for x in rows])), 4) for k in rows[0]}
            for b, rows in bidir_per_seed.items()
        },
        "mouth_coh_thresh_sweep": {
            cname: {
                "12tu": {str(th): round(float(np.mean([r["conditions"][cname]["coh_thresh_sweep_12tu"][str(th)] for r in per_seed])), 4) for th in coh_thresh_vals},
                "7_5tu": {str(th): round(float(np.mean([r["conditions"][cname]["coh_thresh_sweep_7_5tu"][str(th)] for r in per_seed])), 4) for th in coh_thresh_vals},
            }
            for cname in ("directed_complex", "scalar_real")
        },
    }

    return {
        "n_rollouts_per_seed": n_rollouts,
        "roll_steps": 1200,
        "distinct_homes_all_seeds": all(r["distinct_homes"] for r in per_seed),
        "max_gate_during_carving_rerace": max(r["carving_stats"]["max_gate_during_carving_rerace"] for r in per_seed),
        "max_gate_across_all_present_cue_windows": max(r["carving_stats"]["max_gate_across_all_present_cue_windows"] for r in per_seed),
        "per_seed": per_seed,
        "summary": summary,
        "paired_tests": paired,
        "seq_scale_sweep_with_fatigue": sweep_fat_sum,
        "seq_scale_sweep_without_fatigue": sweep_nofat_sum,
        "operating_band_comparison": band_comparison,
        "ablations": ablations,
    }


# -------------------------------------------------------------------------------------------------
# TEST 3: SLOW-BELL CONTEXT-BRANCHED P->A->B vs Q->A->C (SYM_BOTH, FATIGUE ABLATION, HOP PUSH LOGS)
# -------------------------------------------------------------------------------------------------
def run_test3(seeds: list[int], cfg: SeqConfigV21, n_rollouts_per_branch: int = 10) -> dict:
    conditions = [
        "directed_ctx",
        "directed_ctx_nofat",
        "ctx_off",
        "sym_seq_only_norm",
        "sym_seq_only_edge",
        "sym_both_norm",
        "sym_both_edge",
        "zero",
        "shuffled",
    ]
    per_seed = []

    for seed in seeds:
        cues, actions = make_cues_and_actions(seed + 500, n_cues=5, n_actions=5, width=cfg.width)
        targets = [0, 1, 2, 3, 4]

        org = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        ord_rng = np.random.default_rng(seed + 90500)
        n_pairs = 16
        for _ in range(n_pairs):
            branches = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                branches = branches[::-1]
            for br in branches:
                org.run_iti()
                for idx in br:
                    org.present_cue(
                        cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                        target_action=targets[idx], run_ep=True,
                    )

        probe_rng = np.random.default_rng(seed + 91000)
        probe_pm = np.random.default_rng(seed + 191000)
        homes = [
            org.present_cue(
                cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
                rng=probe_rng, pm_rng=probe_pm,
            )["winner"]
            for i in range(5)
        ]
        distinct_homes = (len(set(homes)) == 5)
        rP, rQ, rA, rB, rC = homes

        org_shuf = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        shuf_rng = np.random.default_rng(seed + 92000)
        for _ in range(2 * n_pairs):
            org_shuf.run_iti()
            for idx in shuf_rng.choice(5, size=3, replace=False):
                org_shuf.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                    target_action=targets[idx], run_ep=True,
                )
        homes_shuf = [
            org_shuf.present_cue(
                cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
                rng=probe_rng, pm_rng=probe_pm,
            )["winner"]
            for i in range(5)
        ]

        W_dir = org.W_seq_c.copy()
        W_ctx = org.W_ctx.copy()
        W_zero = np.zeros_like(W_dir)
        W_sym_norm = hermitian_symmetrize_blocks(W_dir, mode="norm")
        W_sym_edge = hermitian_symmetrize_blocks(W_dir, mode="edge")
        W_ctx_sym_norm = symmetrize_ctx(W_ctx, mode="norm")
        W_ctx_sym_edge = symmetrize_ctx(W_ctx, mode="edge")

        # (model, homes, Ws, Wc, seq_scale, ctx_gain, use_fatigue)
        cond_specs = {
            "directed_ctx": (org, homes, W_dir, W_ctx, cfg.seq_scale, cfg.ctx_gain, True),
            "directed_ctx_nofat": (org, homes, W_dir, W_ctx, cfg.seq_scale, cfg.ctx_gain, False),
            "ctx_off": (org, homes, W_dir, W_ctx, cfg.seq_scale, 0.0, True),
            "sym_seq_only_norm": (org, homes, W_sym_norm, W_ctx, cfg.seq_scale, cfg.ctx_gain, True),
            "sym_seq_only_edge": (org, homes, W_sym_edge, W_ctx, cfg.seq_scale, cfg.ctx_gain, True),
            "sym_both_norm": (org, homes, W_sym_norm, W_ctx_sym_norm, cfg.seq_scale, cfg.ctx_gain, True),
            "sym_both_edge": (org, homes, W_sym_edge, W_ctx_sym_edge, cfg.seq_scale, cfg.ctx_gain, True),
            "zero": (org, homes, W_zero, W_ctx, 0.0, cfg.ctx_gain, True),
            "shuffled": (org_shuf, homes_shuf, org_shuf.W_seq_c.copy(), org_shuf.W_ctx.copy(), cfg.seq_scale, cfg.ctx_gain, True),
        }

        seed_cond = {}
        for cname, (model, h_list, Ws, Wc, s_scale, c_gain, use_fat) in cond_specs.items():
            erng = np.random.default_rng(seed + 95000)
            pm_r = np.random.default_rng(seed + 195000)
            mP, mQ, mA, mB, mC = h_list
            lmap = {mP: "P", mQ: "Q", mA: "A", mB: "B", mC: "C"}

            fat_kw = {} if use_fat else {"fat_charge": 0.0, "fat_inh": 0.0, "fat_rel_thresh": 0.0}

            joint_p, joint_q = [], []
            reg_exact_p, reg_exact_q = [], []
            reg_p3_p, reg_p3_q = [], []
            mouth_exact_p, mouth_exact_q = [], []
            dmouth_exact_p, dmouth_exact_q = [], []
            hub_reached, hub_exit_correct, hub_dwells = [], [], []
            hop_pushes_to, zero_push_hops, total_hops = [], 0, 0
            post_unit_peaks, rail_hits_h = [], 0
            samples_p, samples_q = [], []

            for r in range(n_rollouts_per_branch):
                for br_idx, (cue_i, th, ta, samp_list) in enumerate([
                    (0, [mP, mA, mB], [0, 2, 3], samples_p),
                    (1, [mQ, mA, mC], [1, 2, 4], samples_q),
                ]):
                    o = model.free_roll(
                        cues[cue_i], cue_steps=180, roll_steps=650, seq_scale=s_scale, ctx_gain=c_gain,
                        mouth_from_hidden_scale=cfg.mouth_free_gain, W_seq_c_override=Ws, W_ctx_override=Wc,
                        mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pm_r, **fat_kw,
                    )
                    sp = o["sequence"]
                    re = (sp == th)
                    rp3 = (len(sp) >= 3 and sp[:3] == th)
                    me = (o["mouth_sequence"] == ta)
                    dme = (o["dwell_spoken_actions"] == ta)
                    je = re and me and dme

                    if br_idx == 0:
                        reg_exact_p.append(re)
                        reg_p3_p.append(rp3)
                        mouth_exact_p.append(me)
                        dmouth_exact_p.append(dme)
                        joint_p.append(je)
                    else:
                        reg_exact_q.append(re)
                        reg_p3_q.append(rp3)
                        mouth_exact_q.append(me)
                        dmouth_exact_q.append(dme)
                        joint_q.append(je)

                    if mA in sp:
                        hub_reached.append(True)
                        ai = sp.index(mA)
                        hub_dwells.append(o["dwells_tu"][ai])
                        if ai + 1 < len(sp):
                            hub_exit_correct.append(sp[ai + 1] == th[2])
                    else:
                        hub_reached.append(False)

                    for hl in o["hop_logs"]:
                        total_hops += 1
                        hop_pushes_to.append(hl["int_seq_push_to"])
                        if hl["int_seq_push_to"] < 0.05:
                            zero_push_hops += 1

                    post_unit_peaks.append(o["post_release_peak_unit_amp"])
                    rail_hits_h += o["post_release_rail_hits_hidden"]

                    if r < 2:
                        samp_list.append({
                            "reg": [lmap.get(x, f"r{x}") for x in sp],
                            "dwells": [round(d, 2) for d in o["dwells_tu"]],
                            "mouth": o["mouth_sequence"],
                            "hop_pushes_to": [hl["int_seq_push_to"] for hl in o["hop_logs"]],
                        })

            seed_cond[cname] = {
                "joint_exact_p": float(np.mean(joint_p)),
                "joint_exact_q": float(np.mean(joint_q)),
                "joint_exact_both": float(0.5 * (np.mean(joint_p) + np.mean(joint_q))),
                "reg_exact_p": float(np.mean(reg_exact_p)),
                "reg_exact_q": float(np.mean(reg_exact_q)),
                "reg_exact_both": float(0.5 * (np.mean(reg_exact_p) + np.mean(reg_exact_q))),
                "reg_prefix3_both": float(0.5 * (np.mean(reg_p3_p) + np.mean(reg_p3_q))),
                "mouth_exact_both": float(0.5 * (np.mean(mouth_exact_p) + np.mean(mouth_exact_q))),
                "dwell_mouth_exact_both": float(0.5 * (np.mean(dmouth_exact_p) + np.mean(dmouth_exact_q))),
                "hub_reached_rate": float(np.mean(hub_reached)),
                "hub_exit_correct_rate": float(np.mean(hub_exit_correct)) if hub_exit_correct else 0.0,
                "n_hub_exits": len(hub_exit_correct),
                "mean_hub_dwell_tu": float(np.mean(hub_dwells)) if hub_dwells else 0.0,
                "mean_hop_push_to": float(np.mean(hop_pushes_to)) if hop_pushes_to else 0.0,
                "spontaneous_low_push_hop_frac": (zero_push_hops / total_hops) if total_hops > 0 else 0.0,
                "post_release_peak_unit_amp": float(max(post_unit_peaks)),
                "post_release_rail_hits_hidden": int(rail_hits_h),
                "samples_p": samples_p,
                "samples_q": samples_q,
            }

        per_seed.append({
            "seed": seed,
            "homes": homes,
            "distinct_homes": distinct_homes,
            "carving_stats": dict(org.carving_stats),
            "seq_block_norms": {
                "P->A": float(np.linalg.norm(W_dir[rA, :, rP, :])),
                "Q->A": float(np.linalg.norm(W_dir[rA, :, rQ, :])),
                "A->B": float(np.linalg.norm(W_dir[rB, :, rA, :])),
                "A->C": float(np.linalg.norm(W_dir[rC, :, rA, :])),
                "P->B_skip": float(np.linalg.norm(W_dir[rB, :, rP, :])),
                "Q->C_skip": float(np.linalg.norm(W_dir[rC, :, rQ, :])),
            },
            "ctx_weights": {
                "P->B": float(W_ctx[rB, rP]),
                "Q->B": float(W_ctx[rB, rQ]),
                "Q->C": float(W_ctx[rC, rQ]),
                "P->C": float(W_ctx[rC, rP]),
                "A->B": float(W_ctx[rB, rA]),
                "A->C": float(W_ctx[rC, rA]),
            },
            "conditions": seed_cond,
        })

    summary = {}
    for cname in conditions:
        total_exits = sum(r["conditions"][cname]["n_hub_exits"] for r in per_seed)
        weighted_exit = (
            sum(r["conditions"][cname]["hub_exit_correct_rate"] * r["conditions"][cname]["n_hub_exits"] for r in per_seed)
            / total_exits
            if total_exits > 0 else 0.0
        )
        summary[cname] = {
            "joint_exact_both": seed_stats([r["conditions"][cname]["joint_exact_both"] for r in per_seed]),
            "reg_exact_both": seed_stats([r["conditions"][cname]["reg_exact_both"] for r in per_seed]),
            "reg_exact_p": float(np.mean([r["conditions"][cname]["reg_exact_p"] for r in per_seed])),
            "reg_exact_q": float(np.mean([r["conditions"][cname]["reg_exact_q"] for r in per_seed])),
            "reg_prefix3_both": seed_stats([r["conditions"][cname]["reg_prefix3_both"] for r in per_seed]),
            "mouth_exact_both": seed_stats([r["conditions"][cname]["mouth_exact_both"] for r in per_seed]),
            "dwell_mouth_exact_both": seed_stats([r["conditions"][cname]["dwell_mouth_exact_both"] for r in per_seed]),
            "hub_reached_rate": seed_stats([r["conditions"][cname]["hub_reached_rate"] for r in per_seed]),
            "hub_exit_correct_rate_weighted": float(weighted_exit),
            "hub_exit_correct_seed_stats": seed_stats([r["conditions"][cname]["hub_exit_correct_rate"] for r in per_seed]),
            "total_hub_exits": int(total_exits),
            "mean_hub_dwell_tu": float(np.mean([r["conditions"][cname]["mean_hub_dwell_tu"] for r in per_seed])),
            "mean_hop_push_to": float(np.mean([r["conditions"][cname]["mean_hop_push_to"] for r in per_seed])),
            "spontaneous_low_push_hop_frac": float(np.mean([r["conditions"][cname]["spontaneous_low_push_hop_frac"] for r in per_seed])),
            "post_release_peak_unit_amp": max(r["conditions"][cname]["post_release_peak_unit_amp"] for r in per_seed),
            "total_rail_hits_hidden": sum(r["conditions"][cname]["post_release_rail_hits_hidden"] for r in per_seed),
        }

    paired = {}
    for ctrl in ("directed_ctx_nofat", "ctx_off", "sym_seq_only_norm", "sym_seq_only_edge", "sym_both_norm", "sym_both_edge", "zero", "shuffled"):
        paired[f"directed_ctx_vs_{ctrl}_joint"] = paired_seed_test(
            [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in per_seed],
            [r["conditions"][ctrl]["joint_exact_both"] for r in per_seed],
        )

    return {
        "n_rollouts_per_branch_per_seed": n_rollouts_per_branch,
        "distinct_homes_all_seeds": all(r["distinct_homes"] for r in per_seed),
        "max_gate_during_carving_rerace": max(r["carving_stats"]["max_gate_during_carving_rerace"] for r in per_seed),
        "max_gate_across_all_present_cue_windows": max(r["carving_stats"]["max_gate_across_all_present_cue_windows"] for r in per_seed),
        "per_seed": per_seed,
        "summary": summary,
        "paired_tests": paired,
    }


# -------------------------------------------------------------------------------------------------
# TEST 4: SELF-SUSTAINED BOUNDED CYCLIC LIMIT CYCLE A->B->C->A... WITH TRUE POST-RELEASE PEAKS
# -------------------------------------------------------------------------------------------------
def run_test4(seeds: list[int], cfg: SeqConfigV21, n_rollouts: int = 10) -> dict:
    conditions = ["directed_cycle", "scalar_real_cycle", "zero", "sym_norm", "sym_edge", "shuffled"]
    per_seed = []

    for seed in seeds:
        cues, actions = make_cues_and_actions(seed + 700, n_cues=3, n_actions=3, width=cfg.width)
        targets = [0, 1, 2]
        n_episodes = 18

        org = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        for ep in range(n_episodes):
            org.run_iti()
            start = ep % 3
            for idx in [(start + k) % 3 for k in range(4)]:
                org.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=targets[idx], run_ep=True,
                )

        probe_rng = np.random.default_rng(seed + 98000)
        probe_pm = np.random.default_rng(seed + 198000)
        homes = [
            org.present_cue(
                cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
                rng=probe_rng, pm_rng=probe_pm,
            )["winner"]
            for i in range(3)
        ]
        distinct_homes = (len(set(homes)) == 3)
        rA, rB, rC = homes

        org_shuf = SeqOrganismV21(actions, seed=seed, cfg=cfg)
        shuf_rng = np.random.default_rng(seed + 98500)
        for _ in range(n_episodes):
            org_shuf.run_iti()
            order = list(shuf_rng.permutation(3)) + [int(shuf_rng.integers(0, 3))]
            for idx in order:
                org_shuf.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=targets[idx], run_ep=True,
                )
        homes_shuf = [
            org_shuf.present_cue(
                cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
                rng=probe_rng, pm_rng=probe_pm,
            )["winner"]
            for i in range(3)
        ]

        W_dir = org.W_seq_c.copy()
        W_zero = np.zeros_like(W_dir)
        W_sym_norm = hermitian_symmetrize_blocks(W_dir, mode="norm")
        W_sym_edge = hermitian_symmetrize_blocks(W_dir, mode="edge")
        W_shuf = org_shuf.W_seq_c.copy()

        cond_specs = {
            "directed_cycle": (org, homes, W_dir, True, cfg.seq_scale),
            "scalar_real_cycle": (org, homes, W_dir, False, cfg.seq_scale),
            "zero": (org, homes, W_zero, True, 0.0),
            "sym_norm": (org, homes, W_sym_norm, True, cfg.seq_scale),
            "sym_edge": (org, homes, W_sym_edge, True, cfg.seq_scale),
            "shuffled": (org_shuf, homes_shuf, W_shuf, True, cfg.seq_scale),
        }

        seed_cond = {}
        for cname, (model, h_list, Wmat, use_c, s_scale) in cond_specs.items():
            erng = np.random.default_rng(seed + 99000)
            pm_r = np.random.default_rng(seed + 199000)
            lmap = {h: lbl for h, lbl in zip(h_list, ["A", "B", "C"])}
            rev_cycle = [h_list[0], h_list[2], h_list[1]]

            reg_fwd_hops, reg_rev_hops = [], []
            mouth_fwd_hops, dmouth_fwd_hops, joint_2rev = [], [], []
            init_unit_peaks, init_l2_peaks = [], []
            post_unit_peaks, post_all_unit_peaks, post_l2_peaks = [], [], []
            rail_hits_h, rail_hits_a = 0, 0
            pm_Rs, end_phases, hop_pushes = [], [], []
            samples = []

            for r in range(n_rollouts):
                out = model.free_roll(
                    cues[0], cue_steps=180, roll_steps=1650, seq_scale=s_scale, ctx_gain=0.0,
                    use_complex_seq=use_c, mouth_from_hidden_scale=cfg.mouth_free_gain,
                    W_seq_c_override=Wmat if use_c else None,
                    mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pm_r,
                )
                rh = count_cyclic_prefix_hops(out["sequence"], h_list)
                rh_rev = count_cyclic_prefix_hops(out["sequence"], rev_cycle)
                mh = count_cyclic_prefix_hops(out["mouth_sequence"], targets)
                dmh = count_cyclic_prefix_hops(out["dwell_spoken_actions"], targets)
                reg_fwd_hops.append(rh)
                reg_rev_hops.append(rh_rev)
                mouth_fwd_hops.append(mh)
                dmouth_fwd_hops.append(dmh)
                joint_2rev.append((rh >= 6) and (mh >= 6) and (dmh >= 6))

                init_unit_peaks.append(out["init_clamped_peak_unit_amp"])
                init_l2_peaks.append(out["init_clamped_reg_l2_norm"])
                post_unit_peaks.append(out["post_release_peak_unit_amp"])
                post_all_unit_peaks.append(out["post_release_peak_all_unit_amp"])
                post_l2_peaks.append(out["post_release_peak_reg_l2_norm"])
                rail_hits_h += out["post_release_rail_hits_hidden"]
                rail_hits_a += out["post_release_rail_hits_all"]
                pm_Rs.append(out["roll_mean_pm_R"])
                end_phases.append(out["roll_end_phase_rad"])
                for hl in out["hop_logs"]:
                    hop_pushes.append(hl["int_seq_push_to"])

                if r < 2:
                    samples.append({
                        "reg": [lmap.get(x, f"r{x}") for x in out["sequence"]],
                        "dwells": [round(d, 2) for d in out["dwells_tu"]],
                        "mouth": out["mouth_sequence"],
                        "reg_fwd_hops": rh,
                        "reg_rev_hops": rh_rev,
                        "mouth_fwd_hops": mh,
                        "init_unit_amp": round(out["init_clamped_peak_unit_amp"], 3),
                        "post_unit_amp": round(out["post_release_peak_unit_amp"], 3),
                        "post_reg_l2": round(out["post_release_peak_reg_l2_norm"], 3),
                        "rail_hits_hidden": out["post_release_rail_hits_hidden"],
                    })

            seed_cond[cname] = {
                "mean_reg_fwd_hops": float(np.mean(reg_fwd_hops)),
                "mean_reg_rev_hops": float(np.mean(reg_rev_hops)),
                "reg_ge_2rev_rate": float(np.mean([h >= 6 for h in reg_fwd_hops])),
                "reg_ge_3rev_rate": float(np.mean([h >= 9 for h in reg_fwd_hops])),
                "reg_rev_ge_2rev_rate": float(np.mean([h >= 6 for h in reg_rev_hops])),
                "mean_mouth_fwd_hops": float(np.mean(mouth_fwd_hops)),
                "mouth_ge_2rev_rate": float(np.mean([h >= 6 for h in mouth_fwd_hops])),
                "mean_dmouth_fwd_hops": float(np.mean(dmouth_fwd_hops)),
                "dmouth_ge_2rev_rate": float(np.mean([h >= 6 for h in dmouth_fwd_hops])),
                "joint_ge_2rev_rate": float(np.mean(joint_2rev)),
                "init_clamped_peak_unit_amp": float(max(init_unit_peaks)),
                "init_clamped_reg_l2_norm": float(max(init_l2_peaks)),
                "post_release_peak_unit_amp": float(max(post_unit_peaks)),
                "post_release_peak_all_unit_amp": float(max(post_all_unit_peaks)),
                "post_release_peak_reg_l2_norm": float(max(post_l2_peaks)),
                "post_release_rail_hits_hidden": int(rail_hits_h),
                "post_release_rail_hits_all": int(rail_hits_a),
                "mean_hop_push_to": float(np.mean(hop_pushes)) if hop_pushes else 0.0,
                "mean_pm_R": float(np.mean(pm_Rs)),
                "max_roll_end_phase_rad": float(max(end_phases)),
                "asymmetry": complex_asymmetry_index(Wmat) if use_c else float(
                    np.linalg.norm(model.W_seq_r - model.W_seq_r.T) / (np.linalg.norm(model.W_seq_r + model.W_seq_r.T) + 1e-12)
                ),
                "samples": samples,
            }

        per_seed.append({
            "seed": seed,
            "homes": homes,
            "distinct_homes": distinct_homes,
            "carving_stats": dict(org.carving_stats),
            "cycle_fwd_norms": [
                float(np.linalg.norm(W_dir[rB, :, rA, :])),
                float(np.linalg.norm(W_dir[rC, :, rB, :])),
                float(np.linalg.norm(W_dir[rA, :, rC, :])),
            ],
            "cycle_rev_norms": [
                float(np.linalg.norm(W_dir[rA, :, rB, :])),
                float(np.linalg.norm(W_dir[rB, :, rC, :])),
                float(np.linalg.norm(W_dir[rC, :, rA, :])),
            ],
            "conditions": seed_cond,
        })

    summary = {}
    for cname in conditions:
        summary[cname] = {
            "joint_ge_2rev_rate": seed_stats([r["conditions"][cname]["joint_ge_2rev_rate"] for r in per_seed]),
            "reg_ge_2rev_rate": seed_stats([r["conditions"][cname]["reg_ge_2rev_rate"] for r in per_seed]),
            "reg_ge_3rev_rate": seed_stats([r["conditions"][cname]["reg_ge_3rev_rate"] for r in per_seed]),
            "reg_rev_ge_2rev_rate": seed_stats([r["conditions"][cname]["reg_rev_ge_2rev_rate"] for r in per_seed]),
            "mouth_ge_2rev_rate": seed_stats([r["conditions"][cname]["mouth_ge_2rev_rate"] for r in per_seed]),
            "dmouth_ge_2rev_rate": seed_stats([r["conditions"][cname]["dmouth_ge_2rev_rate"] for r in per_seed]),
            "mean_reg_fwd_hops": seed_stats([r["conditions"][cname]["mean_reg_fwd_hops"] for r in per_seed]),
            "mean_reg_rev_hops": seed_stats([r["conditions"][cname]["mean_reg_rev_hops"] for r in per_seed]),
            "mean_mouth_fwd_hops": seed_stats([r["conditions"][cname]["mean_mouth_fwd_hops"] for r in per_seed]),
            "init_clamped_peak_unit_amp": max(r["conditions"][cname]["init_clamped_peak_unit_amp"] for r in per_seed),
            "post_release_peak_unit_amp": max(r["conditions"][cname]["post_release_peak_unit_amp"] for r in per_seed),
            "post_release_peak_all_unit_amp": max(r["conditions"][cname]["post_release_peak_all_unit_amp"] for r in per_seed),
            "post_release_peak_reg_l2_norm": max(r["conditions"][cname]["post_release_peak_reg_l2_norm"] for r in per_seed),
            "total_rail_hits_hidden": sum(r["conditions"][cname]["post_release_rail_hits_hidden"] for r in per_seed),
            "total_rail_hits_all": sum(r["conditions"][cname]["post_release_rail_hits_all"] for r in per_seed),
            "mean_hop_push_to": float(np.mean([r["conditions"][cname]["mean_hop_push_to"] for r in per_seed])),
            "mean_pm_R": float(np.mean([r["conditions"][cname]["mean_pm_R"] for r in per_seed])),
            "max_roll_end_phase_rad": max(r["conditions"][cname]["max_roll_end_phase_rad"] for r in per_seed),
            "mean_asymmetry": float(np.mean([r["conditions"][cname]["asymmetry"] for r in per_seed])),
        }

    paired = {}
    for ctrl in ("scalar_real_cycle", "zero", "sym_norm", "sym_edge", "shuffled"):
        paired[f"directed_cycle_vs_{ctrl}_joint_2rev"] = paired_seed_test(
            [r["conditions"]["directed_cycle"]["joint_ge_2rev_rate"] for r in per_seed],
            [r["conditions"][ctrl]["joint_ge_2rev_rate"] for r in per_seed],
        )

    return {
        "n_rollouts_per_seed": n_rollouts,
        "distinct_homes_all_seeds": all(r["distinct_homes"] for r in per_seed),
        "max_gate_during_carving_rerace": max(r["carving_stats"]["max_gate_during_carving_rerace"] for r in per_seed),
        "max_gate_across_all_present_cue_windows": max(r["carving_stats"]["max_gate_across_all_present_cue_windows"] for r in per_seed),
        "per_seed": per_seed,
        "summary": summary,
        "paired_tests": paired,
    }


def run_suite(name: str, seeds: list[int], cfg: SeqConfigV21) -> dict:
    t0 = time.time()
    print(f"\n================ SUITE: {name} (n={len(seeds)}, seeds={seeds}) ================")
    t1 = run_test1(seeds, cfg)
    print(f"[{name}] Test 1 done ({time.time() - t0:.1f}s) | max_gate={t1['summary']['max_pm_gate_during_encode_ep']} | broken_rel_err={t1['summary']['broken_ep_rel_err']['mean']:.4f} | acc55 pm/brk_g/brk_b={t1['summary']['acc_sigma_0.55']['pm_gated']['mean']:.3f}/{t1['summary']['acc_sigma_0.55']['broken_train_gated_eval']['mean']:.3f}/{t1['summary']['acc_sigma_0.55']['broken_train_broken_eval']['mean']:.3f}")

    ts = time.time()
    t2 = run_test2(seeds, cfg, n_rollouts=10)
    print(f"[{name}] Test 2 done ({time.time() - ts:.1f}s) | J(7.5/12tu) dir={t2['summary']['directed_complex']['joint_exact_7_5tu']['mean']:.3f}/{t2['summary']['directed_complex']['joint_exact_12tu']['mean']:.3f} | scalar={t2['summary']['scalar_real']['joint_exact_7_5tu']['mean']:.3f}/{t2['summary']['scalar_real']['joint_exact_12tu']['mean']:.3f} | sym_e={t2['summary']['sym_edge']['joint_exact_7_5tu']['mean']:.3f}/{t2['summary']['sym_edge']['joint_exact_12tu']['mean']:.3f} | zero={t2['summary']['zero']['joint_exact_12tu']['mean']:.3f} | shuf={t2['summary']['shuffled']['joint_exact_12tu']['mean']:.3f}")

    ts = time.time()
    t3 = run_test3(seeds, cfg, n_rollouts_per_branch=10)
    print(f"[{name}] Test 3 done ({time.time() - ts:.1f}s) | J dir={t3['summary']['directed_ctx']['joint_exact_both']['mean']:.3f} nofat={t3['summary']['directed_ctx_nofat']['joint_exact_both']['mean']:.3f} ctx_off={t3['summary']['ctx_off']['joint_exact_both']['mean']:.3f} sym_both_n={t3['summary']['sym_both_norm']['joint_exact_both']['mean']:.3f} sym_both_e={t3['summary']['sym_both_edge']['joint_exact_both']['mean']:.3f} zero={t3['summary']['zero']['joint_exact_both']['mean']:.3f} shuf={t3['summary']['shuffled']['joint_exact_both']['mean']:.3f}")

    ts = time.time()
    t4 = run_test4(seeds, cfg, n_rollouts=10)
    print(f"[{name}] Test 4 done ({time.time() - ts:.1f}s) | J>=2rev dir={t4['summary']['directed_cycle']['joint_ge_2rev_rate']['mean']:.3f} scalar={t4['summary']['scalar_real_cycle']['joint_ge_2rev_rate']['mean']:.3f} sym_n={t4['summary']['sym_norm']['joint_ge_2rev_rate']['mean']:.3f} sym_e={t4['summary']['sym_edge']['joint_ge_2rev_rate']['mean']:.3f} zero={t4['summary']['zero']['joint_ge_2rev_rate']['mean']:.3f} shuf={t4['summary']['shuffled']['joint_ge_2rev_rate']['mean']:.3f} | post_peak_u={t4['summary']['directed_cycle']['post_release_peak_unit_amp']:.3f} rail_hits={t4['summary']['directed_cycle']['total_rail_hits_hidden']}")

    return {
        "suite_name": name,
        "seeds": seeds,
        "n_seeds": len(seeds),
        "runtime_seconds": round(time.time() - t0, 3),
        "test1_pacemaker_ep_non_interference": t1,
        "test2_chain_live_mouth_and_sweep": t2,
        "test3_context_branch_live_mouth": t3,
        "test4_cyclic_limit_cycle_live_mouth": t4,
    }


def check_repo_git_status() -> dict:
    repos = {
        "foundation_lean_integrate2": "/Users/parzival/workspace/foundation-lean-integrate2",
        "foundation_organism": "/Users/parzival/workspace/foundation-organism",
    }
    res = {}
    for k, p in repos.items():
        proc = subprocess.run(["git", "-C", p, "status", "--short"], capture_output=True, text=True)
        res[k] = {"path": p, "returncode": proc.returncode, "git_status_short": proc.stdout.strip()}
    return res


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", choices=["dev", "fresh", "both"], default="both")
    args = parser.parse_args()

    cfg = SeqConfigV21()
    assert cfg.bell_hold is False, "bell_hold MUST be False everywhere in v2.1!"

    org_path = OUT_DIR / "seq_organism_v2_1.py"
    run_path = OUT_DIR / "run_v2_1.py"
    code_hashes = {
        "seq_organism_v2_1.py": sha256_file(org_path),
        "run_v2_1.py": sha256_file(run_path),
    }
    print("FROZEN CODE SHA-256:")
    print(json.dumps(code_hashes, indent=2))
    print("FROZEN CONFIG:")
    print(json.dumps(cfg.__dict__, indent=2))

    t0 = time.time()
    step_a_path = OUT_DIR / "step_a_verify_opus.json"
    step_a_data = json.loads(step_a_path.read_text()) if step_a_path.exists() else None

    out = {
        "version": "track1_wseq_v2_1",
        "status": "FROZEN_PREREGISTERED_FRESH_SEED_EVALUATION" if args.suite in ("fresh", "both") else "DEV_VERIFICATION_ONLY",
        "code_sha256": code_hashes,
        "mouth_coherence_thresh": MOUTH_COH_THRESH,
        "amp_max_rail": AMP_MAX,
        "config": cfg.__dict__,
        "step_a_opus_negative_prediction_dev_101_105": step_a_data,
    }

    if args.suite in ("dev", "both"):
        out["dev_101_105"] = run_suite("dev_101_105", DEV_SEEDS, cfg)
    if args.suite in ("fresh", "both"):
        out["fresh_201_210"] = run_suite("fresh_201_210", FRESH_SEEDS, cfg)

    out["total_runtime_seconds"] = round(time.time() - t0, 3)
    out["readonly_repo_git_status"] = check_repo_git_status()

    out_path = OUT_DIR / "results.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"\nALL DONE in {out['total_runtime_seconds']:.2f}s. Written to {out_path}")


if __name__ == "__main__":
    main()
