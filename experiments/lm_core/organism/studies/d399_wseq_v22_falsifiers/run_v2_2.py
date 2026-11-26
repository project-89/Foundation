"""
Track E (v2.2) Frozen Preregistered Evaluation Runner
=====================================================

Executes all 4 pre-declared physics falsifiers from d394 §5:
  - Block 0: Bit-exact epsilon=0 EP non-interference invariance & broken-gate reference
  - Falsifier 1: Phase-preserving scalar (`scalar_phase_preserving`) vs full 2x2 complex
    (`directed_complex`) vs naive scalar (`scalar_real_naive`) on T2 (7.5/12 tu + mouth-gain
    sweep), T3 (context branch), and T4 (cyclic hopping), plus replication controls
    (`sym_edge`, `zero`, `shuffled`, `ctx_off`, `sym_both_edge`).
  - Falsifier 2: gamma_f band-cliff sweep {0.10, 0.11, 0.13, 0.30, 0.50, 0.75} /tu across
    both walls of (0.116, 0.68) /tu, plus T3 `directed_ctx_nofat` at matched effective drive
    (seq_scale=8.0) vs treatment drive (seq_scale=26.0) (closing d394 S9).
  - Falsifier 3: Continuous-clock & episode-boundary falsifier (C0 scaffold, C1 no free-roll
    clear on T2 & T3, C2a continuous 40-tu suppressed ITI, C2b continuous 200-tu episode-scale
    suppressed ITI, C3a/C3b continuous unforced ITI measuring cross-episode D->A, and C4
    intrinsic pacemaker rest-trough reset with zero external -8 ITI clamping).
  - Falsifier 4: S2 mouth-in-gap clearing (T2/T3/T4) & S10 upstream `rerace_match_retry` fix
    and accept_bar=0.65 collision analysis across all 3 tasks.

Strict Preregistration Guard:
  When `--suite fresh` is invoked, this script REFUSES to run unless `PREREG_LOCK.json` already
  exists in OUT_DIR and its recorded SHA-256 digests match the current `seq_organism_v2_2.py`
  and `run_v2_2.py` byte-for-byte.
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
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/wseq_continuous_clock/.numba_cache"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

import numpy as np
from scipy.stats import t as student_t

from seq_organism_v2_2 import (
    AMP_MAX,
    LIT_THRESHOLD,
    SeqConfigV22,
    SeqOrganismV22,
    complex_asymmetry_index,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    hermitian_symmetrize_blocks,
    make_cues_and_actions,
    symmetrize_ctx,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
FRESH_SEEDS = list(range(301, 321))  # n = 20 fresh seeds
OUT_DIR = Path("/Users/parzival/workspace/foundation-scratch/wseq_continuous_clock")
MOUTH_COH_THRESH = 0.68


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def seed_stats(vals: list[float]) -> dict:
    arr = np.asarray(vals, dtype=np.float64)
    n = int(len(arr))
    if n == 0:
        return {
            "n_seeds": 0, "mean": 0.0, "sd_ddof1": 0.0, "ci95_half": 0.0,
            "ci95_low": 0.0, "ci95_high": 0.0, "median": 0.0, "min": 0.0, "max": 0.0,
        }
    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1)) if n > 1 else 0.0
    t_crit = float(student_t.ppf(0.975, df=n - 1)) if n > 1 else 0.0
    ci_half = float(t_crit * sd / math.sqrt(n)) if n > 1 else 0.0
    return {
        "n_seeds": n,
        "mean": round(mean, 6),
        "sd_ddof1": round(sd, 6),
        "ci95_half": round(ci_half, 6),
        "ci95_low": round(mean - ci_half, 6),
        "ci95_high": round(mean + ci_half, 6),
        "median": round(float(np.median(arr)), 6),
        "min": round(float(np.min(arr)), 6),
        "max": round(float(np.max(arr)), 6),
    }


def exact_wilcoxon_signed_rank_p(diffs: np.ndarray) -> float:
    """Exact two-sided Wilcoxon signed-rank p-value via exact DP over doubled average ranks.
    Zero differences are dropped (Pratt=False, exact match to d394 enumeration).
    Handles ties in |diffs| exactly for any m <= 50 in < 0.2 ms.
    """
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    abs_nz = np.abs(nz)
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

    # Doubled ranks are exact positive integers (since average rank is integer or half-integer)
    r2 = [int(round(2.0 * float(r))) for r in ranks]
    s_tot = sum(r2)
    w_obs2 = sum(r2[idx] for idx in range(m) if nz[idx] > 0)
    dist_obs2 = abs(2 * w_obs2 - s_tot)

    dp = [0] * (s_tot + 1)
    dp[0] = 1
    cur_max = 0
    for w in r2:
        cur_max += w
        for s in range(cur_max, w - 1, -1):
            dp[s] += dp[s - w]

    extreme = 0
    for s, cnt in enumerate(dp):
        if cnt and abs(2 * s - s_tot) >= dist_obs2:
            extreme += cnt
    return float(extreme) / float(1 << m)


def paired_seed_test(treat: list[float], ctrl: list[float]) -> dict:
    t_arr = np.asarray(treat, dtype=np.float64)
    c_arr = np.asarray(ctrl, dtype=np.float64)
    diffs = t_arr - c_arr
    wins = int(np.sum(diffs > 1e-12))
    losses = int(np.sum(diffs < -1e-12))
    ties = int(len(diffs) - wins - losses)
    n_eff = wins + losses

    if n_eff == 0:
        sign_p = 1.0
    else:
        k_hi = max(wins, losses)
        tail = sum(math.comb(n_eff, k) for k in range(k_hi, n_eff + 1)) / float(1 << n_eff)
        sign_p = min(1.0, 2.0 * tail)

    wilc_p = exact_wilcoxon_signed_rank_p(diffs)
    st = seed_stats(diffs.tolist())
    return {
        "n_seeds": len(diffs),
        "mean_diff": st["mean"],
        "sd_diff_ddof1": st["sd_ddof1"],
        "ci95_diff_half": st["ci95_half"],
        "ci95_diff_low": st["ci95_low"],
        "ci95_diff_high": st["ci95_high"],
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "exact_wilcoxon_p_two_sided": round(float(wilc_p), 8),
        "exact_sign_p_two_sided": round(float(sign_p), 8),
    }


def holm_bonferroni(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict]:
    """Step-down Holm-Bonferroni adjustment for a pre-declared family of tests."""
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
            "raw_p": round(float(raw_p), 8),
            "holm_adj_p": round(float(adj), 8),
            "step_rank": rank + 1,
            "step_alpha_thresh": round(float(thresh), 8),
            "significant_at_0_05": bool(sig),
        }
    return out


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
    reg_exact = (reg_seq == target_homes)
    mouth_exact = (mouth_seq == target_actions)
    dmouth_exact = (dwell_mouth == target_actions)
    return {
        "reg_exact": reg_exact,
        "reg_prefix4": (len(reg_seq) >= 4 and reg_seq[:4] == target_homes),
        "mouth_exact": mouth_exact,
        "dwell_mouth_exact": dmouth_exact,
        "joint_exact": (reg_exact and mouth_exact and dmouth_exact),
        "stalled_a": (reg_seq == [target_homes[0]]),
    }


def score_horizon_slice(
    out: dict,
    target_homes: list[int],
    target_actions: list[int],
    max_samples: int,
    coh_thresh: float = MOUTH_COH_THRESH,
) -> dict:
    ms_clamped = min(max_samples, len(out["power_traj"]))
    p = out["power_traj"][:ms_clamped]
    ma = out["mouth_actions"][:ms_clamped]
    ms = out["mouth_scores"][:ms_clamped]
    rseq, rdwells, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(ma, ms, coherence_thresh=coh_thresh, min_dwell_samples=4, dt_per_sample=0.02)
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    sc = score_chain_rollout(rseq, target_homes, mseq, dm, target_actions)
    sc["dwells_tu"] = rdwells
    return sc


# =================================================================================================
# BLOCK 0: BIT-EXACT EPSILON=0 EP NON-INTERFERENCE INVARIANCE CHECK
# =================================================================================================
def run_block0_seed(seed: int, cfg: SeqConfigV22) -> dict:
    cues, actions = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
    targets = [0, 1, 2, 3]
    n_episodes = 18

    org_pm = SeqOrganismV22(actions, seed=seed, cfg=cfg)
    org_zero = SeqOrganismV22(actions, seed=seed, cfg=cfg)
    org_broken = SeqOrganismV22(actions, seed=seed, cfg=cfg)

    max_pm_gate_train = 0.0
    max_pm_end_phase = 0.0
    for _ in range(n_episodes):
        for o in (org_pm, org_zero, org_broken):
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

    cl_pm = org_pm.clone()
    cl_pm.present_cue(
        cues[0], mask, learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
        pm_gate_mode=1, pm_gate_floor=0.0,
        rng=np.random.default_rng(seed + 71000), pm_rng=np.random.default_rng(seed + 171000),
    )
    grad_pm, g_ep_pm = cl_pm.ep_measure_and_write(
        cues[0], mask, actions[targets[0]], reg0, seq_scale_broadcast=cfg.seq_scale, pm_gate_mode=1, pm_gate_floor=0.0,
        rng=np.random.default_rng(seed + 71500), pm_rng=np.random.default_rng(seed + 171500),
    )

    cl_brk = org_pm.clone()
    cl_brk.present_cue(
        cues[0], mask, learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False,
        pm_gate_mode=1, pm_gate_floor=0.0,
        rng=np.random.default_rng(seed + 71000), pm_rng=np.random.default_rng(seed + 171000),
    )
    grad_brk, _ = cl_brk.ep_measure(
        cues[0], mask, actions[targets[0]], reg0, seq_scale_broadcast=cfg.seq_scale, pm_gate_mode=0, pm_gate_floor=0.0,
        rng=np.random.default_rng(seed + 71500), pm_rng=np.random.default_rng(seed + 171500),
    )

    return {
        "seed": seed,
        "w_seq_c_frobenius": float(np.linalg.norm(org_pm.W_seq_c)),
        "max_pm_gate_during_encode_ep": float(max(max_pm_gate_train, g_ep_pm)),
        "max_pm_end_phase_rad": float(max_pm_end_phase),
        "bit_exact_grad_max_diff": float(np.max(np.abs(grad_pm - grad_zero))),
        "bit_exact_C_max_diff": float(np.max(np.abs(cl_pm.body.C - clone_no.body.C))),
        "bit_exact_state_max_diff": float(np.max(np.abs(cl_pm.state - clone_no.state))),
        "e2e_C_max_diff_pm_vs_zero": float(np.max(np.abs(org_pm.body.C - org_zero.body.C))),
        "e2e_C_max_diff_broken_vs_zero": float(np.max(np.abs(org_broken.body.C - org_zero.body.C))),
        "broken_ep_rel_frob_err": float(np.linalg.norm(grad_brk - grad_zero) / (np.linalg.norm(grad_zero) + 1e-12)),
        "hermiticity_error": float(np.max(np.abs(org_pm.body.C - np.conj(org_pm.body.C.T)))),
        "carving_stats_pm": dict(org_pm.carving_stats),
    }


# =================================================================================================
# FALSIFIER 1 + T3-NOFAT (S9): T2, T3, T4 WITH PHASE-PRESERVING SCALAR & MOUTH-GAIN CHECK
# =================================================================================================
def run_f1_t2_seed(seed: int, cfg: SeqConfigV22, n_rollouts: int = 10) -> dict:
    cues, actions = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
    targets = [0, 1, 2, 3]
    org = SeqOrganismV22(actions, seed=seed, cfg=cfg)
    for _ in range(16):
        org.run_iti()
        for idx in range(4):
            org.present_cue(
                cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                target_action=targets[idx], run_ep=True,
            )

    cl_probe = org.clone()
    prng = np.random.default_rng(seed + 80000)
    ppm = np.random.default_rng(seed + 180000)
    homes = [
        cl_probe.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
        for i in range(4)
    ]
    distinct_homes = (len(set(homes)) == 4)

    # Alignment between local post_vec[j] and W_seq_c left singular vector
    pv_cos = []
    for a_h, b_h in zip(homes[:-1], homes[1:]):
        blk = org.W_seq_c[b_h, :, a_h, :]
        if np.linalg.norm(blk) > 1e-12 and np.linalg.norm(org.post_vec[b_h]) > 1e-12:
            U, _, _ = np.linalg.svd(blk)
            pv_cos.append(float(abs(np.vdot(U[:, 0], org.post_vec[b_h])) / np.linalg.norm(org.post_vec[b_h])))

    org_shuf = SeqOrganismV22(actions, seed=seed, cfg=cfg)
    shuf_rng = np.random.default_rng(seed + 90000)
    for _ in range(16):
        org_shuf.run_iti()
        for idx in shuf_rng.permutation(4):
            org_shuf.present_cue(
                cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                target_action=targets[idx], run_ep=True,
            )
    cl_ps = org_shuf.clone()
    homes_shuf = [
        cl_ps.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
        for i in range(4)
    ]

    W_dir = org.W_seq_c.copy()
    W_zero = np.zeros_like(W_dir)
    W_sym_edge = hermitian_symmetrize_blocks(W_dir, mode="edge")
    W_shuf = org_shuf.W_seq_c.copy()

    # (model, homes, W_c, seq_mode, seq_scale)
    cond_specs = {
        "directed_complex": (org, homes, W_dir, 0, cfg.seq_scale),
        "scalar_phase_preserving": (org, homes, None, 2, cfg.seq_scale),
        "scalar_real_naive": (org, homes, None, 1, cfg.seq_scale),
        "sym_edge": (org, homes, W_sym_edge, 0, cfg.seq_scale),
        "zero": (org, homes, W_zero, 0, 0.0),
        "shuffled": (org_shuf, homes_shuf, W_shuf, 0, cfg.seq_scale),
    }

    cond_out = {}
    for cname, (model, thomes, Wmat, smode, s_scale) in cond_specs.items():
        # S13 fix: exact clone() per condition for zero carryover!
        cl = model.clone()
        erng = np.random.default_rng(seed + 85000)
        pmr = np.random.default_rng(seed + 185000)
        sc12_l, sc75_l = [], []
        post_pks, gated_pks, rail_h = [], [], 0
        for _ in range(n_rollouts):
            out = cl.free_roll(
                cues[0], cue_steps=180, roll_steps=1200, seq_scale=s_scale, ctx_gain=0.0,
                seq_mode=smode, mouth_from_hidden_scale=cfg.mouth_free_gain,
                W_seq_c_override=Wmat if smode == 0 else None,
                mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pmr,
            )
            sc12_l.append(score_chain_rollout(out["sequence"], thomes, out["mouth_sequence"], out["dwell_spoken_actions"], targets))
            sc75_l.append(score_horizon_slice(out, thomes, targets, max_samples=376))
            post_pks.append(out["post_release_peak_unit_amp"])
            gated_pks.append(out["gated_peak_unit_amp"])
            rail_h += out["post_release_rail_hits_hidden"]

        cond_out[cname] = {
            "joint_exact_7_5tu": float(np.mean([s["joint_exact"] for s in sc75_l])),
            "reg_exact_7_5tu": float(np.mean([s["reg_exact"] for s in sc75_l])),
            "mouth_exact_7_5tu": float(np.mean([s["mouth_exact"] for s in sc75_l])),
            "joint_exact_12tu": float(np.mean([s["joint_exact"] for s in sc12_l])),
            "reg_exact_12tu": float(np.mean([s["reg_exact"] for s in sc12_l])),
            "reg_prefix4_12tu": float(np.mean([s["reg_prefix4"] for s in sc12_l])),
            "mouth_exact_12tu": float(np.mean([s["mouth_exact"] for s in sc12_l])),
            "dwell_mouth_exact_12tu": float(np.mean([s["dwell_mouth_exact"] for s in sc12_l])),
            "post_release_peak_unit_amp": float(max(post_pks)),
            "gated_peak_unit_amp": float(max(gated_pks)),
            "rail_hits_hidden": int(rail_h),
        }

    # Mouth-gain sweep across all 3 scalar/complex arms (gains 1.0, 1.6, 2.4, 3.2, 4.0; 5 rollouts/seed)
    gain_vals = [1.0, 1.6, 2.4, 3.2, 4.0]
    mouth_gain_sweep = {}
    for aname, smode in [("directed_complex", 0), ("scalar_phase_preserving", 2), ("scalar_real_naive", 1)]:
        mouth_gain_sweep[aname] = {}
        for gval in gain_vals:
            cl = org.clone()
            erng = np.random.default_rng(seed + 88000)
            pmr = np.random.default_rng(seed + 188000)
            j75, j12, m12 = [], [], []
            for _ in range(5):
                out = cl.free_roll(
                    cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                    seq_mode=smode, mouth_from_hidden_scale=gval,
                    mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pmr,
                )
                s12 = score_chain_rollout(out["sequence"], homes, out["mouth_sequence"], out["dwell_spoken_actions"], targets)
                s75 = score_horizon_slice(out, homes, targets, max_samples=376)
                j75.append(s75["joint_exact"])
                j12.append(s12["joint_exact"])
                m12.append(s12["mouth_exact"])
            mouth_gain_sweep[aname][str(gval)] = {
                "joint_7_5tu": float(np.mean(j75)),
                "joint_12tu": float(np.mean(j12)),
                "mouth_12tu": float(np.mean(m12)),
            }

    return {
        "seed": seed,
        "homes": homes,
        "distinct_homes": distinct_homes,
        "post_vec_svd_cos_mean": float(np.mean(pv_cos)) if pv_cos else 0.0,
        "post_vec_svd_cos_min": float(np.min(pv_cos)) if pv_cos else 0.0,
        "fwd_norms": [float(np.linalg.norm(W_dir[b, :, a, :])) for a, b in zip(homes[:-1], homes[1:])],
        "rev_norms": [float(np.linalg.norm(W_dir[a, :, b, :])) for a, b in zip(homes[:-1], homes[1:])],
        "skip_ac_norm": float(np.linalg.norm(W_dir[homes[2], :, homes[0], :])),
        "carving_stats": dict(org.carving_stats),
        "conditions": cond_out,
        "mouth_gain_sweep": mouth_gain_sweep,
    }


def run_f1_t3_seed(seed: int, cfg: SeqConfigV22, n_rollouts_per_branch: int = 10) -> dict:
    cues, actions = make_cues_and_actions(seed + 500, n_cues=5, n_actions=5, width=cfg.width)
    targets = [0, 1, 2, 3, 4]
    org = SeqOrganismV22(actions, seed=seed, cfg=cfg)
    ord_rng = np.random.default_rng(seed + 90500)
    for _ in range(16):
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

    cl_p = org.clone()
    prng = np.random.default_rng(seed + 91000)
    ppm = np.random.default_rng(seed + 191000)
    homes = [
        cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
        for i in range(5)
    ]
    distinct_homes = (len(set(homes)) == 5)

    org_shuf = SeqOrganismV22(actions, seed=seed, cfg=cfg)
    shuf_rng = np.random.default_rng(seed + 92000)
    for _ in range(32):
        org_shuf.run_iti()
        for idx in shuf_rng.choice(5, size=3, replace=False):
            org_shuf.present_cue(
                cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                target_action=targets[idx], run_ep=True,
            )
    cl_ps = org_shuf.clone()
    homes_shuf = [
        cl_ps.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
        for i in range(5)
    ]

    W_dir = org.W_seq_c.copy()
    W_ctx = org.W_ctx.copy()
    W_zero = np.zeros_like(W_dir)
    W_sym_edge = hermitian_symmetrize_blocks(W_dir, mode="edge")
    W_ctx_sym_edge = symmetrize_ctx(W_ctx, mode="edge")

    # (model, homes, W_c, W_ctx, seq_mode, seq_scale, ctx_gain, use_fat)
    cond_specs = {
        "directed_ctx": (org, homes, W_dir, W_ctx, 0, cfg.seq_scale, cfg.ctx_gain, True),
        "scalar_phase_preserving_ctx": (org, homes, None, W_ctx, 2, cfg.seq_scale, cfg.ctx_gain, True),
        "scalar_real_naive_ctx": (org, homes, None, W_ctx, 1, cfg.seq_scale, cfg.ctx_gain, True),
        "directed_ctx_nofat_8": (org, homes, W_dir, W_ctx, 0, 8.0, cfg.ctx_gain, False),
        "directed_ctx_nofat_26": (org, homes, W_dir, W_ctx, 0, 26.0, cfg.ctx_gain, False),
        "ctx_off": (org, homes, W_dir, W_ctx, 0, cfg.seq_scale, 0.0, True),
        "sym_both_edge": (org, homes, W_sym_edge, W_ctx_sym_edge, 0, cfg.seq_scale, cfg.ctx_gain, True),
        "zero": (org, homes, W_zero, W_ctx, 0, 0.0, cfg.ctx_gain, True),
        "shuffled": (org_shuf, homes_shuf, org_shuf.W_seq_c.copy(), org_shuf.W_ctx.copy(), 0, cfg.seq_scale, cfg.ctx_gain, True),
    }

    cond_out = {}
    for cname, (model, h_list, Ws, Wc, smode, s_scale, c_gain, use_fat) in cond_specs.items():
        cl = model.clone()
        erng = np.random.default_rng(seed + 95000)
        pmr = np.random.default_rng(seed + 195000)
        mP, mQ, mA, mB, mC = h_list
        fat_kw = {} if use_fat else {"fat_charge": 0.0, "fat_inh": 0.0, "fat_rel_thresh": 0.0}

        jp, jq, rp, rq, mp, mq, hub_ex, hub_dw, rels = [], [], [], [], [], [], [], [], []
        for _ in range(n_rollouts_per_branch):
            for br_i, (ci, th, ta) in enumerate([(0, [mP, mA, mB], [0, 2, 3]), (1, [mQ, mA, mC], [1, 2, 4])]):
                o = cl.free_roll(
                    cues[ci], cue_steps=180, roll_steps=650, seq_scale=s_scale, ctx_gain=c_gain,
                    seq_mode=smode, mouth_from_hidden_scale=cfg.mouth_free_gain,
                    W_seq_c_override=Ws if smode == 0 else None,
                    W_ctx_override=Wc, mouth_coherence_thresh=MOUTH_COH_THRESH,
                    rng=erng, pm_rng=pmr, **fat_kw,
                )
                sp = o["sequence"]
                re = (sp == th)
                me = (o["mouth_sequence"] == ta)
                dme = (o["dwell_spoken_actions"] == ta)
                je = re and me and dme
                if br_i == 0:
                    jp.append(je); rp.append(re); mp.append(me)
                else:
                    jq.append(je); rq.append(re); mq.append(me)
                if mA in sp:
                    ai = sp.index(mA)
                    hub_dw.append(o["dwells_tu"][ai])
                    if ai + 1 < len(sp):
                        hub_ex.append(sp[ai + 1] == th[2])
                for hl in o["hop_logs"][:2]:
                    rels.append(hl["prev_rel_gate_at_hop"])

        mean_rel = float(np.mean(rels)) if rels else 0.0
        cond_out[cname] = {
            "joint_exact_both": float(0.5 * (np.mean(jp) + np.mean(jq))),
            "reg_exact_both": float(0.5 * (np.mean(rp) + np.mean(rq))),
            "mouth_exact_both": float(0.5 * (np.mean(mp) + np.mean(mq))),
            "hub_exit_correct_rate": float(np.mean(hub_ex)) if hub_ex else 0.0,
            "n_hub_exits": int(len(hub_ex)),
            "mean_hub_dwell_tu": float(np.mean(hub_dw)) if hub_dw else 0.0,
            "mean_rel_at_hop": mean_rel,
            "effective_drive": float(s_scale * mean_rel) if use_fat else float(s_scale),
        }

    return {
        "seed": seed,
        "homes": homes,
        "distinct_homes": distinct_homes,
        "carving_stats": dict(org.carving_stats),
        "conditions": cond_out,
    }


def run_f1_t4_seed(seed: int, cfg: SeqConfigV22, n_rollouts: int = 10) -> dict:
    cues, actions = make_cues_and_actions(seed + 700, n_cues=3, n_actions=3, width=cfg.width)
    targets = [0, 1, 2]
    org = SeqOrganismV22(actions, seed=seed, cfg=cfg)
    for ep in range(18):
        org.run_iti()
        st = ep % 3
        for idx in [(st + k) % 3 for k in range(4)]:
            org.present_cue(
                cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                target_action=targets[idx], run_ep=True,
            )

    cl_p = org.clone()
    prng = np.random.default_rng(seed + 98000)
    ppm = np.random.default_rng(seed + 198000)
    homes = [
        cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
        for i in range(3)
    ]
    distinct_homes = (len(set(homes)) == 3)

    org_shuf = SeqOrganismV22(actions, seed=seed, cfg=cfg)
    shuf_rng = np.random.default_rng(seed + 98500)
    for _ in range(18):
        org_shuf.run_iti()
        order = list(shuf_rng.permutation(3)) + [int(shuf_rng.integers(0, 3))]
        for idx in order:
            org_shuf.present_cue(
                cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                target_action=targets[idx], run_ep=True,
            )
    cl_ps = org_shuf.clone()
    homes_shuf = [
        cl_ps.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
        for i in range(3)
    ]

    W_dir = org.W_seq_c.copy()
    W_zero = np.zeros_like(W_dir)
    W_sym_edge = hermitian_symmetrize_blocks(W_dir, mode="edge")
    W_shuf = org_shuf.W_seq_c.copy()

    cond_specs = {
        "directed_cycle": (org, homes, W_dir, 0, cfg.seq_scale),
        "scalar_phase_preserving_cycle": (org, homes, None, 2, cfg.seq_scale),
        "scalar_real_naive_cycle": (org, homes, None, 1, cfg.seq_scale),
        "sym_edge": (org, homes, W_sym_edge, 0, cfg.seq_scale),
        "zero": (org, homes, W_zero, 0, 0.0),
        "shuffled": (org_shuf, homes_shuf, W_shuf, 0, cfg.seq_scale),
    }

    cond_out = {}
    for cname, (model, h_list, Wmat, smode, s_scale) in cond_specs.items():
        cl = model.clone()
        erng = np.random.default_rng(seed + 99000)
        pmr = np.random.default_rng(seed + 199000)
        rev_cycle = [h_list[0], h_list[2], h_list[1]]
        r_fwd, r_rev, m_fwd, dm_fwd, j2r, post_pks, gated_pks, rail_h = [], [], [], [], [], [], [], 0
        for _ in range(n_rollouts):
            o = cl.free_roll(
                cues[0], cue_steps=180, roll_steps=1650, seq_scale=s_scale, ctx_gain=0.0,
                seq_mode=smode, mouth_from_hidden_scale=cfg.mouth_free_gain,
                W_seq_c_override=Wmat if smode == 0 else None,
                mouth_coherence_thresh=MOUTH_COH_THRESH, rng=erng, pm_rng=pmr,
            )
            rh = count_cyclic_prefix_hops(o["sequence"], h_list)
            rhr = count_cyclic_prefix_hops(o["sequence"], rev_cycle)
            mh = count_cyclic_prefix_hops(o["mouth_sequence"], targets)
            dmh = count_cyclic_prefix_hops(o["dwell_spoken_actions"], targets)
            r_fwd.append(rh); r_rev.append(rhr); m_fwd.append(mh); dm_fwd.append(dmh)
            j2r.append(rh >= 6 and mh >= 6 and dmh >= 6)
            post_pks.append(o["post_release_peak_unit_amp"])
            gated_pks.append(o["gated_peak_unit_amp"])
            rail_h += o["post_release_rail_hits_hidden"]

        cond_out[cname] = {
            "joint_ge_2rev_rate": float(np.mean(j2r)),
            "reg_ge_2rev_rate": float(np.mean([h >= 6 for h in r_fwd])),
            "mouth_ge_2rev_rate": float(np.mean([h >= 6 for h in m_fwd])),
            "reg_rev_ge_2rev_rate": float(np.mean([h >= 6 for h in r_rev])),
            "mean_reg_fwd_hops": float(np.mean(r_fwd)),
            "mean_mouth_fwd_hops": float(np.mean(m_fwd)),
            "post_release_peak_unit_amp": float(max(post_pks)),
            "gated_peak_unit_amp": float(max(gated_pks)),
            "rail_hits_hidden": int(rail_h),
        }

    return {
        "seed": seed,
        "homes": homes,
        "distinct_homes": distinct_homes,
        "carving_stats": dict(org.carving_stats),
        "conditions": cond_out,
    }


# =================================================================================================
# FALSIFIER 2: gamma_f BAND-CLIFF SWEEP {0.10, 0.11, 0.13, 0.30, 0.50, 0.75} /tu
# =================================================================================================
GAMMA_F_GRID = [0.10, 0.11, 0.13, 0.30, 0.50, 0.75]


def run_f2_gamma_seed(seed: int, n_rollouts: int = 10) -> dict:
    cues, actions = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=16)
    targets = [0, 1, 2, 3]
    out_by_gf = {}
    for gf in GAMMA_F_GRID:
        cfg = SeqConfigV22(fast_decay=gf)
        org = SeqOrganismV22(actions, seed=seed, cfg=cfg)
        for _ in range(16):
            org.run_iti()
            for idx in range(4):
                org.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=targets[idx], run_ep=True,
                )
        cl_p = org.clone()
        prng = np.random.default_rng(seed + 80000)
        ppm = np.random.default_rng(seed + 180000)
        homes = [
            cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
            for i in range(4)
        ]
        W = org.W_seq_c
        fwd = float(np.mean([np.linalg.norm(W[b, :, a, :]) for a, b in zip(homes[:-1], homes[1:])]))
        rev = float(np.mean([np.linalg.norm(W[a, :, b, :]) for a, b in zip(homes[:-1], homes[1:])]))
        skip_ac = float(np.linalg.norm(W[homes[2], :, homes[0], :]))
        skip_bd = float(np.linalg.norm(W[homes[3], :, homes[1], :]))
        skip_ad = float(np.linalg.norm(W[homes[3], :, homes[0], :]))

        cl_e = org.clone()
        erng = np.random.default_rng(seed + 85000)
        pmr = np.random.default_rng(seed + 185000)
        s75, s12, r12, m12 = [], [], [], []
        for _ in range(n_rollouts):
            o = cl_e.free_roll(
                cues[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                rng=erng, pm_rng=pmr,
            )
            sc12 = score_chain_rollout(o["sequence"], homes, o["mouth_sequence"], o["dwell_spoken_actions"], targets)
            sc75 = score_horizon_slice(o, homes, targets, max_samples=376)
            s75.append(sc75["joint_exact"])
            s12.append(sc12["joint_exact"])
            r12.append(sc12["reg_exact"])
            m12.append(sc12["mouth_exact"])

        out_by_gf[f"{gf:.2f}"] = {
            "distinct_homes": (len(set(homes)) == 4),
            "fwd_mean": fwd,
            "skip_ac": skip_ac,
            "skip_bd": skip_bd,
            "skip_ad": skip_ad,
            "rev_mean": rev,
            "joint_exact_7_5tu": float(np.mean(s75)),
            "joint_exact_12tu": float(np.mean(s12)),
            "reg_exact_12tu": float(np.mean(r12)),
            "mouth_exact_12tu": float(np.mean(m12)),
        }
    return {"seed": seed, "by_gamma_f": out_by_gf}


# =================================================================================================
# FALSIFIER 3: CONTINUOUS-CLOCK & EPISODE-BOUNDARY FALSIFIER (C0, C1, C2a, C2b, C3a, C3b, C4)
# =================================================================================================
def _f3_condition_specs() -> list[tuple[str, SeqConfigV22, str, bool, bool]]:
    # (name, cfg, iti_mode, continuous_clock, clear_free_roll)
    return [
        ("C0_d394_scaffold", SeqConfigV22(), "analytic", False, True),
        ("C1_no_free_roll_clear", SeqConfigV22(), "analytic", False, False),
        ("C2a_cont_iti_suppressed_40tu", SeqConfigV22(pm_half_cycle_steps=2000), "cont_sup", True, False),
        ("C2b_cont_iti_suppressed_200tu", SeqConfigV22(pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.03), "cont_sup", True, False),
        ("C3a_cont_iti_unforced_40tu", SeqConfigV22(pm_half_cycle_steps=2000), "cont_unforced", True, False),
        ("C3b_cont_iti_unforced_200tu", SeqConfigV22(pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.03), "cont_unforced", True, False),
        ("C4_pm_rest_trough_200tu", SeqConfigV22(pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.03, pm_quiet_inh_strength=8.0, pm_quiet_phase_lo=4.20, pm_quiet_phase_hi=6.26), "cont_unforced", True, False),
    ]


def run_f3_seed(seed: int, n_rollouts: int = 10) -> dict:
    cues, actions = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=16)
    targets = [0, 1, 2, 3]
    conds = {}

    for cname, cfg, iti_mode, cclock, clr_fr in _f3_condition_specs():
        org = SeqOrganismV22(actions, seed=seed, cfg=cfg)
        org_z = SeqOrganismV22(actions, seed=seed, cfg=cfg)
        max_gate_train = 0.0
        iti_lit_fracs = []
        enc_hi = 0.12 if cfg.pm_half_cycle_steps >= 10000 else 0.20

        for _ in range(16):
            if iti_mode == "analytic":
                org.run_iti()
                org_z.run_iti()
            else:
                sup = (iti_mode == "cont_sup")
                info = org.run_iti_continuous(iti_tu=55.0, suppressed=sup, wait_encode_window=True, encode_phase_lo=0.0, encode_phase_hi=enc_hi)
                org_z.run_iti_continuous(iti_tu=55.0, suppressed=sup, wait_encode_window=True, encode_phase_lo=0.0, encode_phase_hi=enc_hi)
                iti_lit_fracs.append(info["lit_frac"])
            for idx in range(4):
                r = org.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=targets[idx], run_ep=True, continuous_clock=cclock,
                )
                org_z.present_cue(
                    cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                    target_action=targets[idx], run_ep=True, continuous_clock=cclock,
                )
                max_gate_train = max(max_gate_train, r["max_gate_during_encode_ep"])

        e2e_dC = float(np.max(np.abs(org.body.C - org_z.body.C)))
        teleports_train = int(org.carving_stats["phase_teleports"])

        cl_p = org.clone()
        prng = np.random.default_rng(seed + 80000)
        ppm = np.random.default_rng(seed + 180000)
        homes = [
            cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
            for i in range(4)
        ]
        distinct_homes = (len(set(homes)) == 4)
        W = org.W_seq_c
        fwd_mean = float(np.mean([np.linalg.norm(W[b, :, a, :]) for a, b in zip(homes[:-1], homes[1:])]))
        d_to_a = float(np.linalg.norm(W[homes[0], :, homes[3], :]))

        cl_e = org.clone()
        erng = np.random.default_rng(seed + 85000)
        pmr = np.random.default_rng(seed + 185000)
        j75, j12, jpg75, r12, m12, cue_gs, open_tus = [], [], [], [], [], [], []
        for _ in range(n_rollouts):
            o = cl_e.free_roll(
                cues[0], cue_steps=180, roll_steps=1600, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                clear_state=clr_fr, continuous_clock=cclock, rng=erng, pm_rng=pmr,
            )
            sc75 = score_horizon_slice(o, homes, targets, max_samples=376)
            sc12 = score_horizon_slice(o, homes, targets, max_samples=601)
            fgs = o["first_gate_open_sample"]
            pg_samples = (fgs + 375) if fgs >= 0 else 376
            sc_pg = score_horizon_slice(o, homes, targets, max_samples=pg_samples)
            j75.append(sc75["joint_exact"])
            j12.append(sc12["joint_exact"])
            jpg75.append(sc_pg["joint_exact"])
            r12.append(sc12["reg_exact"])
            m12.append(sc12["mouth_exact"])
            cue_gs.append(o["cue_max_gate"])
            if o["first_gate_open_tu"] >= 0.0:
                open_tus.append(o["first_gate_open_tu"])

        conds[cname] = {
            "distinct_homes": distinct_homes,
            "phase_teleports_train": teleports_train,
            "phase_teleports_total": int(cl_e.carving_stats["phase_teleports"]),
            "max_gate_during_encode_ep": float(max_gate_train),
            "e2e_C_max_diff_vs_zero": e2e_dC,
            "mean_iti_lit_frac": float(np.mean(iti_lit_fracs)) if iti_lit_fracs else 0.0,
            "fwd_mean": fwd_mean,
            "cross_ep_D_to_A_norm": d_to_a,
            "joint_exact_7_5tu": float(np.mean(j75)),
            "joint_exact_12tu": float(np.mean(j12)),
            "joint_exact_post_gate_7_5tu": float(np.mean(jpg75)),
            "reg_exact_12tu": float(np.mean(r12)),
            "mouth_exact_12tu": float(np.mean(m12)),
            "max_cue_gate": float(max(cue_gs)),
            "mean_first_gate_open_tu": float(np.mean(open_tus)) if open_tus else -1.0,
        }

    # Secondary C1 check on Test 3 (context branch) comparing clear_state=True vs False (chained vs after-ITI)
    cfg3 = SeqConfigV22()
    cues3, acts3 = make_cues_and_actions(seed + 500, n_cues=5, n_actions=5, width=16)
    org3 = SeqOrganismV22(acts3, seed=seed, cfg=cfg3)
    ord_rng = np.random.default_rng(seed + 90500)
    for _ in range(16):
        brs = [(0, 2, 3), (1, 2, 4)]
        if ord_rng.random() < 0.5:
            brs = brs[::-1]
        for br in brs:
            org3.run_iti()
            for idx in br:
                org3.present_cue(cues3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
    cl_p3 = org3.clone()
    h3 = [cl_p3.present_cue(cues3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=np.random.default_rng(seed + 91000 + i), pm_rng=np.random.default_rng(seed + 191000 + i))["winner"] for i in range(5)]

    c1_t3 = {}
    for mode_name, clr_flag, do_iti in [("C0_clear", True, False), ("C1_no_clear_chained", False, False), ("C1_no_clear_with_iti", False, True)]:
        cl = org3.clone()
        erng = np.random.default_rng(seed + 95000)
        pmr = np.random.default_rng(seed + 195000)
        js = []
        for _ in range(10):
            for ci, th, ta in [(0, [h3[0], h3[2], h3[3]], [0, 2, 3]), (1, [h3[1], h3[2], h3[4]], [1, 2, 4])]:
                if do_iti:
                    cl.run_iti(rng=erng, pm_rng=pmr)
                o = cl.free_roll(
                    cues3[ci], cue_steps=180, roll_steps=650, seq_scale=cfg3.seq_scale, ctx_gain=cfg3.ctx_gain,
                    mouth_from_hidden_scale=cfg3.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                    clear_state=clr_flag, rng=erng, pm_rng=pmr,
                )
                js.append(o["sequence"] == th and o["mouth_sequence"] == ta and o["dwell_spoken_actions"] == ta)
        c1_t3[mode_name] = float(np.mean(js))

    return {"seed": seed, "t2_conditions": conds, "c1_t3_carryover": c1_t3, "t3_distinct_homes": (len(set(h3)) == 5)}


# =================================================================================================
# FALSIFIER 4: S2 MOUTH-IN-GAP CLEARING & S10 RERACE_MATCH_RETRY COLLISION FIX
# =================================================================================================
def run_f4_seed(seed: int, n_rollouts: int = 10) -> dict:
    # S2: clear_mouth_in_gap = False vs True on T2, T3, T4
    s2_out = {}
    for cm in (False, True):
        key = "clear_mouth_true" if cm else "clear_mouth_false"
        cfg = SeqConfigV22(clear_mouth_in_gap=cm)

        # T2
        c2, a2 = make_cues_and_actions(seed, 4, 4, 16)
        o2 = SeqOrganismV22(a2, seed=seed, cfg=cfg)
        for _ in range(16):
            o2.run_iti()
            for idx in range(4):
                o2.present_cue(c2[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
        cl_p = o2.clone()
        prng = np.random.default_rng(seed + 80000); ppm = np.random.default_rng(seed + 180000)
        h2 = [cl_p.present_cue(c2[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]
        W2 = o2.W_seq_c
        max_rev = float(max(np.linalg.norm(W2[a, :, b, :]) for a, b in zip(h2[:-1], h2[1:])))
        skip_ac = float(np.linalg.norm(W2[h2[2], :, h2[0], :]))
        cl_e = o2.clone()
        erng = np.random.default_rng(seed + 85000); pmr = np.random.default_rng(seed + 185000)
        t2_j75, t2_j12 = [], []
        for _ in range(n_rollouts):
            out = cl_e.free_roll(c2[0], cue_steps=180, roll_steps=1200, seq_scale=cfg.seq_scale, ctx_gain=0.0, mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr)
            t2_j12.append(score_chain_rollout(out["sequence"], h2, out["mouth_sequence"], out["dwell_spoken_actions"], [0, 1, 2, 3])["joint_exact"])
            t2_j75.append(score_horizon_slice(out, h2, [0, 1, 2, 3], 376)["joint_exact"])

        # T3
        c3, a3 = make_cues_and_actions(seed + 500, 5, 5, 16)
        o3 = SeqOrganismV22(a3, seed=seed, cfg=cfg)
        ord_rng = np.random.default_rng(seed + 90500)
        for _ in range(16):
            brs = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                brs = brs[::-1]
            for br in brs:
                o3.run_iti()
                for idx in br:
                    o3.present_cue(c3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
        cl_p = o3.clone()
        prng = np.random.default_rng(seed + 91000); ppm = np.random.default_rng(seed + 191000)
        h3 = [cl_p.present_cue(c3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(5)]
        cl_e = o3.clone()
        erng = np.random.default_rng(seed + 95000); pmr = np.random.default_rng(seed + 195000)
        t3_j = []
        for _ in range(n_rollouts):
            for ci, th, ta in [(0, [h3[0], h3[2], h3[3]], [0, 2, 3]), (1, [h3[1], h3[2], h3[4]], [1, 2, 4])]:
                out = cl_e.free_roll(c3[ci], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain, mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr)
                t3_j.append(out["sequence"] == th and out["mouth_sequence"] == ta and out["dwell_spoken_actions"] == ta)

        # T4
        c4, a4 = make_cues_and_actions(seed + 700, 3, 3, 16)
        o4 = SeqOrganismV22(a4, seed=seed, cfg=cfg)
        for ep in range(18):
            o4.run_iti()
            st = ep % 3
            for idx in [(st + k) % 3 for k in range(4)]:
                o4.present_cue(c4[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
        cl_p = o4.clone()
        prng = np.random.default_rng(seed + 98000); ppm = np.random.default_rng(seed + 198000)
        h4 = [cl_p.present_cue(c4[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(3)]
        cl_e = o4.clone()
        erng = np.random.default_rng(seed + 99000); pmr = np.random.default_rng(seed + 199000)
        t4_j = []
        for _ in range(n_rollouts):
            out = cl_e.free_roll(c4[0], cue_steps=180, roll_steps=1650, seq_scale=cfg.seq_scale, ctx_gain=0.0, mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr)
            rh = count_cyclic_prefix_hops(out["sequence"], h4)
            mh = count_cyclic_prefix_hops(out["mouth_sequence"], [0, 1, 2])
            dmh = count_cyclic_prefix_hops(out["dwell_spoken_actions"], [0, 1, 2])
            t4_j.append(rh >= 6 and mh >= 6 and dmh >= 6)

        s2_out[key] = {
            "t2_joint_7_5tu": float(np.mean(t2_j75)),
            "t2_joint_12tu": float(np.mean(t2_j12)),
            "t2_max_rev_norm": max_rev,
            "t2_skip_ac_norm": skip_ac,
            "t3_joint_exact_both": float(np.mean(t3_j)),
            "t4_joint_ge_2rev_rate": float(np.mean(t4_j)),
        }

    # S10: rerace_match_retry & accept_bar comparison across T2, T3, T4
    s10_out = {}
    for vname, fix_flag, abar in [
        ("baseline_v21", False, 0.50),
        ("fix_logic_only_bar50", True, 0.50),
        ("fix_logic_plus_bar65", True, 0.65),
    ]:
        cfg = SeqConfigV22(fix_rerace_match_retry=fix_flag, accept_bar=abar)
        # T2
        c2, a2 = make_cues_and_actions(seed, 4, 4, 16)
        o2 = SeqOrganismV22(a2, seed=seed, cfg=cfg)
        for _ in range(16):
            o2.run_iti()
            for idx in range(4):
                o2.present_cue(c2[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
        cl_p = o2.clone()
        prng = np.random.default_rng(seed + 80000); ppm = np.random.default_rng(seed + 180000)
        h2 = [cl_p.present_cue(c2[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(4)]

        # T3 (primary collision stress test: 5 cues)
        c3, a3 = make_cues_and_actions(seed + 500, 5, 5, 16)
        o3 = SeqOrganismV22(a3, seed=seed, cfg=cfg)
        ord_rng = np.random.default_rng(seed + 90500)
        for _ in range(16):
            brs = [(0, 2, 3), (1, 2, 4)]
            if ord_rng.random() < 0.5:
                brs = brs[::-1]
            for br in brs:
                o3.run_iti()
                for idx in br:
                    o3.present_cue(c3[idx], learn_keys=True, learn_seq=True, learn_ctx=True, target_action=idx, run_ep=True)
        cl_p = o3.clone()
        prng = np.random.default_rng(seed + 91000); ppm = np.random.default_rng(seed + 191000)
        h3 = [cl_p.present_cue(c3[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(5)]
        cl_e = o3.clone()
        erng = np.random.default_rng(seed + 95000); pmr = np.random.default_rng(seed + 195000)
        t3_j = []
        for _ in range(n_rollouts):
            for ci, th, ta in [(0, [h3[0], h3[2], h3[3]], [0, 2, 3]), (1, [h3[1], h3[2], h3[4]], [1, 2, 4])]:
                out = cl_e.free_roll(c3[ci], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain, mouth_from_hidden_scale=cfg.mouth_free_gain, rng=erng, pm_rng=pmr)
                t3_j.append(out["sequence"] == th and out["mouth_sequence"] == ta and out["dwell_spoken_actions"] == ta)

        # T4
        c4, a4 = make_cues_and_actions(seed + 700, 3, 3, 16)
        o4 = SeqOrganismV22(a4, seed=seed, cfg=cfg)
        for ep in range(18):
            o4.run_iti()
            st = ep % 3
            for idx in [(st + k) % 3 for k in range(4)]:
                o4.present_cue(c4[idx], learn_keys=True, learn_seq=True, learn_ctx=False, target_action=idx, run_ep=True)
        cl_p = o4.clone()
        prng = np.random.default_rng(seed + 98000); ppm = np.random.default_rng(seed + 198000)
        h4 = [cl_p.present_cue(c4[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"] for i in range(3)]

        s10_out[vname] = {
            "t2_distinct": (len(set(h2)) == 4),
            "t3_distinct": (len(set(h3)) == 5),
            "t4_distinct": (len(set(h4)) == 3),
            "t2_rerace_match_retry": int(o2.carving_stats["rerace_match_retry_count"]),
            "t3_rerace_match_retry": int(o3.carving_stats["rerace_match_retry_count"]),
            "t4_rerace_match_retry": int(o4.carving_stats["rerace_match_retry_count"]),
            "t3_carved_new": int(o3.carving_stats["carved_new_count"]),
            "t3_joint_exact_both": float(np.mean(t3_j)),
        }

    return {"seed": seed, "s2_mouth_in_gap": s2_out, "s10_collision_fix": s10_out}


# =================================================================================================
# AGGREGATION & PRE-DECLARED HOLM FAMILIES
# =================================================================================================
def aggregate_suite(suite_name: str, per_seed_records: list[dict], runtime_seconds: float) -> dict:
    per_seed_records = sorted(per_seed_records, key=lambda r: r["seed"])
    seeds = [r["seed"] for r in per_seed_records]
    b0_rows = [r["block0_ep"] for r in per_seed_records]
    t2_rows = [r["f1_t2"] for r in per_seed_records]
    t3_rows = [r["f1_t3"] for r in per_seed_records]
    t4_rows = [r["f1_t4"] for r in per_seed_records]
    f2_rows = [r["f2_gamma"] for r in per_seed_records]
    f3_rows = [r["f3_clock"] for r in per_seed_records]
    f4_rows = [r["f4_s2_s10"] for r in per_seed_records]

    # Block 0 summary
    b0_sum = {
        "max_pm_gate_during_encode_ep": max(r["max_pm_gate_during_encode_ep"] for r in b0_rows),
        "max_pm_end_phase_rad": max(r["max_pm_end_phase_rad"] for r in b0_rows),
        "max_bit_exact_grad_diff": max(r["bit_exact_grad_max_diff"] for r in b0_rows),
        "max_bit_exact_C_diff": max(r["bit_exact_C_max_diff"] for r in b0_rows),
        "max_bit_exact_state_diff": max(r["bit_exact_state_max_diff"] for r in b0_rows),
        "max_e2e_C_diff_pm_vs_zero": max(r["e2e_C_max_diff_pm_vs_zero"] for r in b0_rows),
        "max_hermiticity_error": max(r["hermiticity_error"] for r in b0_rows),
        "e2e_C_diff_broken_vs_zero": seed_stats([r["e2e_C_max_diff_broken_vs_zero"] for r in b0_rows]),
        "broken_ep_rel_frob_err": seed_stats([r["broken_ep_rel_frob_err"] for r in b0_rows]),
        "mean_w_seq_c_frobenius": round(float(np.mean([r["w_seq_c_frobenius"] for r in b0_rows])), 6),
    }

    # Helper for distinct-home subgroup
    def summarize_cond_map(rows, cond_names, metric_names, distinct_key="distinct_homes"):
        all_sum = {}
        dist_rows = [r for r in rows if r[distinct_key]]
        dist_sum = {}
        for cn in cond_names:
            all_sum[cn] = {mn: seed_stats([r["conditions"][cn][mn] for r in rows]) for mn in metric_names}
            dist_sum[cn] = {mn: seed_stats([r["conditions"][cn][mn] for r in dist_rows]) for mn in metric_names}
        return all_sum, dist_sum, len(dist_rows)

    t2_conds = ["directed_complex", "scalar_phase_preserving", "scalar_real_naive", "sym_edge", "zero", "shuffled"]
    t2_metrics = ["joint_exact_7_5tu", "reg_exact_7_5tu", "mouth_exact_7_5tu", "joint_exact_12tu", "reg_exact_12tu", "reg_prefix4_12tu", "mouth_exact_12tu", "dwell_mouth_exact_12tu"]
    t2_all, t2_dist, t2_ndist = summarize_cond_map(t2_rows, t2_conds, t2_metrics)
    for cn in t2_conds:
        t2_all[cn]["post_release_peak_unit_amp"] = max(r["conditions"][cn]["post_release_peak_unit_amp"] for r in t2_rows)
        t2_all[cn]["gated_peak_unit_amp"] = max(r["conditions"][cn]["gated_peak_unit_amp"] for r in t2_rows)
        t2_all[cn]["total_rail_hits_hidden"] = sum(r["conditions"][cn]["rail_hits_hidden"] for r in t2_rows)

    gain_vals = ["1.0", "1.6", "2.4", "3.2", "4.0"]
    t2_gain_sum = {
        an: {
            gv: {
                m: seed_stats([r["mouth_gain_sweep"][an][gv][m] for r in t2_rows])
                for m in ("joint_7_5tu", "joint_12tu", "mouth_12tu")
            }
            for gv in gain_vals
        }
        for an in ("directed_complex", "scalar_phase_preserving", "scalar_real_naive")
    }

    t3_conds = [
        "directed_ctx", "scalar_phase_preserving_ctx", "scalar_real_naive_ctx",
        "directed_ctx_nofat_8", "directed_ctx_nofat_26",
        "ctx_off", "sym_both_edge", "zero", "shuffled",
    ]
    t3_metrics = ["joint_exact_both", "reg_exact_both", "mouth_exact_both", "hub_exit_correct_rate", "mean_hub_dwell_tu", "mean_rel_at_hop", "effective_drive"]
    t3_all, t3_dist, t3_ndist = summarize_cond_map(t3_rows, t3_conds, t3_metrics)

    t4_conds = ["directed_cycle", "scalar_phase_preserving_cycle", "scalar_real_naive_cycle", "sym_edge", "zero", "shuffled"]
    t4_metrics = ["joint_ge_2rev_rate", "reg_ge_2rev_rate", "mouth_ge_2rev_rate", "reg_rev_ge_2rev_rate", "mean_reg_fwd_hops", "mean_mouth_fwd_hops"]
    t4_all, t4_dist, t4_ndist = summarize_cond_map(t4_rows, t4_conds, t4_metrics)
    for cn in t4_conds:
        t4_all[cn]["post_release_peak_unit_amp"] = max(r["conditions"][cn]["post_release_peak_unit_amp"] for r in t4_rows)
        t4_all[cn]["gated_peak_unit_amp"] = max(r["conditions"][cn]["gated_peak_unit_amp"] for r in t4_rows)
        t4_all[cn]["total_rail_hits_hidden"] = sum(r["conditions"][cn]["rail_hits_hidden"] for r in t4_rows)

    # F2 gamma_f sweep summary
    f2_sum = {}
    for gf in GAMMA_F_GRID:
        gk = f"{gf:.2f}"
        f2_sum[gk] = {
            m: seed_stats([r["by_gamma_f"][gk][m] for r in f2_rows])
            for m in ("fwd_mean", "skip_ac", "skip_bd", "skip_ad", "rev_mean", "joint_exact_7_5tu", "joint_exact_12tu", "reg_exact_12tu", "mouth_exact_12tu")
        }

    # F3 continuous-clock summary
    f3_cnames = [c[0] for c in _f3_condition_specs()]
    f3_sum = {}
    f3_dist_sum = {}
    for cn in f3_cnames:
        dist_r = [r for r in f3_rows if r["t2_conditions"][cn]["distinct_homes"]]
        f3_sum[cn] = {
            "n_distinct_homes": len(dist_r),
            "phase_teleports_train_total": sum(r["t2_conditions"][cn]["phase_teleports_train"] for r in f3_rows),
            "phase_teleports_total": sum(r["t2_conditions"][cn]["phase_teleports_total"] for r in f3_rows),
            "max_gate_during_encode_ep_max": max(r["t2_conditions"][cn]["max_gate_during_encode_ep"] for r in f3_rows),
            "max_cue_gate_max": max(r["t2_conditions"][cn]["max_cue_gate"] for r in f3_rows),
            **{
                m: seed_stats([r["t2_conditions"][cn][m] for r in f3_rows])
                for m in (
                    "max_gate_during_encode_ep", "e2e_C_max_diff_vs_zero", "mean_iti_lit_frac",
                    "fwd_mean", "cross_ep_D_to_A_norm", "joint_exact_7_5tu", "joint_exact_12tu",
                    "joint_exact_post_gate_7_5tu", "reg_exact_12tu", "mouth_exact_12tu",
                    "mean_first_gate_open_tu",
                )
            },
        }
        f3_dist_sum[cn] = {
            m: seed_stats([r["t2_conditions"][cn][m] for r in dist_r])
            for m in ("joint_exact_7_5tu", "joint_exact_12tu", "joint_exact_post_gate_7_5tu", "cross_ep_D_to_A_norm")
        }

    f3_c1_t3_sum = {
        k: seed_stats([r["c1_t3_carryover"][k] for r in f3_rows])
        for k in ("C0_clear", "C1_no_clear_chained", "C1_no_clear_with_iti")
    }

    # F4 S2 & S10 summary
    f4_s2_sum = {
        k: {
            m: seed_stats([r["s2_mouth_in_gap"][k][m] for r in f4_rows])
            for m in ("t2_joint_7_5tu", "t2_joint_12tu", "t2_max_rev_norm", "t2_skip_ac_norm", "t3_joint_exact_both", "t4_joint_ge_2rev_rate")
        }
        for k in ("clear_mouth_false", "clear_mouth_true")
    }
    f4_s10_sum = {}
    for vn in ("baseline_v21", "fix_logic_only_bar50", "fix_logic_plus_bar65"):
        f4_s10_sum[vn] = {
            "t2_distinct_count": sum(1 for r in f4_rows if r["s10_collision_fix"][vn]["t2_distinct"]),
            "t3_distinct_count": sum(1 for r in f4_rows if r["s10_collision_fix"][vn]["t3_distinct"]),
            "t4_distinct_count": sum(1 for r in f4_rows if r["s10_collision_fix"][vn]["t4_distinct"]),
            "total_distinct_of_3n": sum(
                int(r["s10_collision_fix"][vn]["t2_distinct"])
                + int(r["s10_collision_fix"][vn]["t3_distinct"])
                + int(r["s10_collision_fix"][vn]["t4_distinct"])
                for r in f4_rows
            ),
            "t2_rerace_match_retry_total": sum(r["s10_collision_fix"][vn]["t2_rerace_match_retry"] for r in f4_rows),
            "t3_rerace_match_retry_total": sum(r["s10_collision_fix"][vn]["t3_rerace_match_retry"] for r in f4_rows),
            "t4_rerace_match_retry_total": sum(r["s10_collision_fix"][vn]["t4_rerace_match_retry"] for r in f4_rows),
            "t3_joint_exact_both": seed_stats([r["s10_collision_fix"][vn]["t3_joint_exact_both"] for r in f4_rows]),
        }

    # =============================================================================================
    # PRE-DECLARED PAIRED TESTS & HOLM-BONFERRONI FAMILIES (Primary = exact Wilcoxon; Secondary = sign)
    # =============================================================================================
    paired = {}

    # Family 1a: F1_core (13 tests: directed vs non-phase-preserving controls across T2/T3/T4)
    for ctrl in ("scalar_real_naive", "sym_edge", "zero", "shuffled"):
        paired[f"F1_core::T2_7_5tu::directed_vs_{ctrl}"] = paired_seed_test(
            [r["conditions"]["directed_complex"]["joint_exact_7_5tu"] for r in t2_rows],
            [r["conditions"][ctrl]["joint_exact_7_5tu"] for r in t2_rows],
        )
    for ctrl in ("scalar_real_naive_ctx", "ctx_off", "sym_both_edge", "zero", "shuffled"):
        paired[f"F1_core::T3_joint::directed_ctx_vs_{ctrl}"] = paired_seed_test(
            [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3_rows],
            [r["conditions"][ctrl]["joint_exact_both"] for r in t3_rows],
        )
    for ctrl in ("scalar_real_naive_cycle", "sym_edge", "zero", "shuffled"):
        paired[f"F1_core::T4_2rev::directed_cycle_vs_{ctrl}"] = paired_seed_test(
            [r["conditions"]["directed_cycle"]["joint_ge_2rev_rate"] for r in t4_rows],
            [r["conditions"][ctrl]["joint_ge_2rev_rate"] for r in t4_rows],
        )

    # Family 1b: F1_scalar_equivalence (4 head-to-head tests: directed_complex vs scalar_phase_preserving)
    paired["F1_scalar_eq::T2_7_5tu::directed_vs_spp"] = paired_seed_test(
        [r["conditions"]["directed_complex"]["joint_exact_7_5tu"] for r in t2_rows],
        [r["conditions"]["scalar_phase_preserving"]["joint_exact_7_5tu"] for r in t2_rows],
    )
    paired["F1_scalar_eq::T2_12tu::directed_vs_spp"] = paired_seed_test(
        [r["conditions"]["directed_complex"]["joint_exact_12tu"] for r in t2_rows],
        [r["conditions"]["scalar_phase_preserving"]["joint_exact_12tu"] for r in t2_rows],
    )
    paired["F1_scalar_eq::T3_joint::directed_vs_spp"] = paired_seed_test(
        [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3_rows],
        [r["conditions"]["scalar_phase_preserving_ctx"]["joint_exact_both"] for r in t3_rows],
    )
    paired["F1_scalar_eq::T4_2rev::directed_vs_spp"] = paired_seed_test(
        [r["conditions"]["directed_cycle"]["joint_ge_2rev_rate"] for r in t4_rows],
        [r["conditions"]["scalar_phase_preserving_cycle"]["joint_ge_2rev_rate"] for r in t4_rows],
    )

    # Family 1c: F1_spp_vs_naive (3 tests: scalar_phase_preserving vs scalar_real_naive)
    paired["F1_spp_vs_naive::T2_7_5tu::spp_vs_naive"] = paired_seed_test(
        [r["conditions"]["scalar_phase_preserving"]["joint_exact_7_5tu"] for r in t2_rows],
        [r["conditions"]["scalar_real_naive"]["joint_exact_7_5tu"] for r in t2_rows],
    )
    paired["F1_spp_vs_naive::T3_joint::spp_vs_naive"] = paired_seed_test(
        [r["conditions"]["scalar_phase_preserving_ctx"]["joint_exact_both"] for r in t3_rows],
        [r["conditions"]["scalar_real_naive_ctx"]["joint_exact_both"] for r in t3_rows],
    )
    paired["F1_spp_vs_naive::T4_2rev::spp_vs_naive"] = paired_seed_test(
        [r["conditions"]["scalar_phase_preserving_cycle"]["joint_ge_2rev_rate"] for r in t4_rows],
        [r["conditions"]["scalar_real_naive_cycle"]["joint_ge_2rev_rate"] for r in t4_rows],
    )

    # Family 2: F2_band_and_nofat (5 tests)
    paired["F2_band::skip_AC::gf0.10_vs_gf0.13"] = paired_seed_test(
        [r["by_gamma_f"]["0.10"]["skip_ac"] for r in f2_rows],
        [r["by_gamma_f"]["0.13"]["skip_ac"] for r in f2_rows],
    )
    paired["F2_band::skip_AC::gf0.11_vs_gf0.13"] = paired_seed_test(
        [r["by_gamma_f"]["0.11"]["skip_ac"] for r in f2_rows],
        [r["by_gamma_f"]["0.13"]["skip_ac"] for r in f2_rows],
    )
    paired["F2_band::T2_7_5tu::gf0.13_vs_gf0.75"] = paired_seed_test(
        [r["by_gamma_f"]["0.13"]["joint_exact_7_5tu"] for r in f2_rows],
        [r["by_gamma_f"]["0.75"]["joint_exact_7_5tu"] for r in f2_rows],
    )
    paired["F2_band::T3_joint::directed_ctx_vs_nofat_8"] = paired_seed_test(
        [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3_rows],
        [r["conditions"]["directed_ctx_nofat_8"]["joint_exact_both"] for r in t3_rows],
    )
    paired["F2_band::T3_joint::directed_ctx_vs_nofat_26"] = paired_seed_test(
        [r["conditions"]["directed_ctx"]["joint_exact_both"] for r in t3_rows],
        [r["conditions"]["directed_ctx_nofat_26"]["joint_exact_both"] for r in t3_rows],
    )

    # Family 3: F3_continuous_clock (6 tests)
    paired["F3_clock::e2e_dC::C2a_40tu_vs_C0"] = paired_seed_test(
        [r["t2_conditions"]["C2a_cont_iti_suppressed_40tu"]["e2e_C_max_diff_vs_zero"] for r in f3_rows],
        [r["t2_conditions"]["C0_d394_scaffold"]["e2e_C_max_diff_vs_zero"] for r in f3_rows],
    )
    paired["F3_clock::e2e_dC::C2a_40tu_vs_C2b_200tu"] = paired_seed_test(
        [r["t2_conditions"]["C2a_cont_iti_suppressed_40tu"]["e2e_C_max_diff_vs_zero"] for r in f3_rows],
        [r["t2_conditions"]["C2b_cont_iti_suppressed_200tu"]["e2e_C_max_diff_vs_zero"] for r in f3_rows],
    )
    paired["F3_clock::D_to_A::C3a_unf40_vs_C2a_sup40"] = paired_seed_test(
        [r["t2_conditions"]["C3a_cont_iti_unforced_40tu"]["cross_ep_D_to_A_norm"] for r in f3_rows],
        [r["t2_conditions"]["C2a_cont_iti_suppressed_40tu"]["cross_ep_D_to_A_norm"] for r in f3_rows],
    )
    paired["F3_clock::D_to_A::C3b_unf200_vs_C2b_sup200"] = paired_seed_test(
        [r["t2_conditions"]["C3b_cont_iti_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in f3_rows],
        [r["t2_conditions"]["C2b_cont_iti_suppressed_200tu"]["cross_ep_D_to_A_norm"] for r in f3_rows],
    )
    paired["F3_clock::D_to_A::C3b_unf200_vs_C4_trough200"] = paired_seed_test(
        [r["t2_conditions"]["C3b_cont_iti_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in f3_rows],
        [r["t2_conditions"]["C4_pm_rest_trough_200tu"]["cross_ep_D_to_A_norm"] for r in f3_rows],
    )
    paired["F3_clock::T2_7_5tu::C0_vs_C1_no_clear"] = paired_seed_test(
        [r["t2_conditions"]["C0_d394_scaffold"]["joint_exact_7_5tu"] for r in f3_rows],
        [r["t2_conditions"]["C1_no_free_roll_clear"]["joint_exact_7_5tu"] for r in f3_rows],
    )

    # Family 4: F4_s2_and_s10 (4 tests)
    paired["F4_s2_s10::S2_T2_7_5tu::clear_mouth_true_vs_false"] = paired_seed_test(
        [r["s2_mouth_in_gap"]["clear_mouth_true"]["t2_joint_7_5tu"] for r in f4_rows],
        [r["s2_mouth_in_gap"]["clear_mouth_false"]["t2_joint_7_5tu"] for r in f4_rows],
    )
    paired["F4_s2_s10::S2_T3_joint::clear_mouth_true_vs_false"] = paired_seed_test(
        [r["s2_mouth_in_gap"]["clear_mouth_true"]["t3_joint_exact_both"] for r in f4_rows],
        [r["s2_mouth_in_gap"]["clear_mouth_false"]["t3_joint_exact_both"] for r in f4_rows],
    )
    paired["F4_s2_s10::S2_T4_2rev::clear_mouth_true_vs_false"] = paired_seed_test(
        [r["s2_mouth_in_gap"]["clear_mouth_true"]["t4_joint_ge_2rev_rate"] for r in f4_rows],
        [r["s2_mouth_in_gap"]["clear_mouth_false"]["t4_joint_ge_2rev_rate"] for r in f4_rows],
    )
    paired["F4_s2_s10::S10_T3_joint::bar65_fix_vs_baseline"] = paired_seed_test(
        [r["s10_collision_fix"]["fix_logic_plus_bar65"]["t3_joint_exact_both"] for r in f4_rows],
        [r["s10_collision_fix"]["baseline_v21"]["t3_joint_exact_both"] for r in f4_rows],
    )

    # Secondary diagnostic paired tests (outside primary Holm families)
    paired["secondary::C1_T3_joint::C0_clear_vs_C1_chained"] = paired_seed_test(
        [r["c1_t3_carryover"]["C0_clear"] for r in f3_rows],
        [r["c1_t3_carryover"]["C1_no_clear_chained"] for r in f3_rows],
    )
    paired["secondary::C1_T3_joint::C0_clear_vs_C1_with_iti"] = paired_seed_test(
        [r["c1_t3_carryover"]["C0_clear"] for r in f3_rows],
        [r["c1_t3_carryover"]["C1_no_clear_with_iti"] for r in f3_rows],
    )

    # Holm-Bonferroni per pre-declared family (using primary exact Wilcoxon p-values AND secondary sign p-values)
    families = {}
    for fam_prefix in ("F1_core", "F1_scalar_eq", "F1_spp_vs_naive", "F2_band", "F3_clock", "F4_s2_s10"):
        members = [k for k in paired if k.startswith(fam_prefix + "::")]
        families[fam_prefix] = {
            "n_tests": len(members),
            "members": members,
            "holm_wilcoxon_primary": holm_bonferroni({k: paired[k]["exact_wilcoxon_p_two_sided"] for k in members}),
            "holm_sign_secondary": holm_bonferroni({k: paired[k]["exact_sign_p_two_sided"] for k in members}),
        }

    return {
        "suite_name": suite_name,
        "seeds": seeds,
        "n_seeds": len(seeds),
        "runtime_seconds": round(runtime_seconds, 3),
        "block0_ep_invariance": {"summary": b0_sum, "per_seed": b0_rows},
        "f1_t2_chain": {
            "n_distinct_homes": t2_ndist,
            "post_vec_svd_cos": seed_stats([r["post_vec_svd_cos_mean"] for r in t2_rows]),
            "post_vec_svd_cos_min": min(r["post_vec_svd_cos_min"] for r in t2_rows),
            "summary_all_seeds": t2_all,
            "summary_distinct_homes": t2_dist,
            "mouth_gain_sweep": t2_gain_sum,
            "per_seed": t2_rows,
        },
        "f1_t3_context_and_s9_nofat": {
            "n_distinct_homes": t3_ndist,
            "summary_all_seeds": t3_all,
            "summary_distinct_homes": t3_dist,
            "per_seed": t3_rows,
        },
        "f1_t4_cyclic": {
            "n_distinct_homes": t4_ndist,
            "summary_all_seeds": t4_all,
            "summary_distinct_homes": t4_dist,
            "per_seed": t4_rows,
        },
        "f2_gamma_f_band_cliff": {"gamma_f_grid": GAMMA_F_GRID, "summary": f2_sum, "per_seed": f2_rows},
        "f3_continuous_clock": {
            "summary_all_seeds": f3_sum,
            "summary_distinct_homes": f3_dist_sum,
            "c1_t3_carryover_summary": f3_c1_t3_sum,
            "per_seed": f3_rows,
        },
        "f4_s2_and_s10": {
            "s2_mouth_in_gap_summary": f4_s2_sum,
            "s10_collision_fix_summary": f4_s10_sum,
            "per_seed": f4_rows,
        },
        "paired_tests": paired,
        "holm_families": families,
    }


def run_seed_all(seed: int, cfg: SeqConfigV22) -> dict:
    ts = time.time()
    rec = {
        "seed": seed,
        "block0_ep": run_block0_seed(seed, cfg),
        "f1_t2": run_f1_t2_seed(seed, cfg),
        "f1_t3": run_f1_t3_seed(seed, cfg),
        "f1_t4": run_f1_t4_seed(seed, cfg),
        "f2_gamma": run_f2_gamma_seed(seed),
        "f3_clock": run_f3_seed(seed),
        "f4_s2_s10": run_f4_seed(seed),
    }
    rec["seed_runtime_seconds"] = round(time.time() - ts, 3)
    print(
        f"  [seed {seed}] done in {rec['seed_runtime_seconds']:.1f}s | "
        f"T2 dir/spp/naive(7.5)={rec['f1_t2']['conditions']['directed_complex']['joint_exact_7_5tu']:.2f}/"
        f"{rec['f1_t2']['conditions']['scalar_phase_preserving']['joint_exact_7_5tu']:.2f}/"
        f"{rec['f1_t2']['conditions']['scalar_real_naive']['joint_exact_7_5tu']:.2f} | "
        f"T3 dir/spp/nf8={rec['f1_t3']['conditions']['directed_ctx']['joint_exact_both']:.2f}/"
        f"{rec['f1_t3']['conditions']['scalar_phase_preserving_ctx']['joint_exact_both']:.2f}/"
        f"{rec['f1_t3']['conditions']['directed_ctx_nofat_8']['joint_exact_both']:.2f} | "
        f"C2a_dC={rec['f3_clock']['t2_conditions']['C2a_cont_iti_suppressed_40tu']['e2e_C_max_diff_vs_zero']:.4f} "
        f"C2b_dC={rec['f3_clock']['t2_conditions']['C2b_cont_iti_suppressed_200tu']['e2e_C_max_diff_vs_zero']:.4f} "
        f"C3b_DA={rec['f3_clock']['t2_conditions']['C3b_cont_iti_unforced_200tu']['cross_ep_D_to_A_norm']:.3f} "
        f"C4_DA={rec['f3_clock']['t2_conditions']['C4_pm_rest_trough_200tu']['cross_ep_D_to_A_norm']:.3f}",
        flush=True,
    )
    return rec


def check_repo_git_status() -> dict:
    repos = {
        "foundation_lean_integrate2": "/Users/parzival/workspace/foundation-lean-integrate2",
        "foundation_organism": "/Users/parzival/workspace/foundation-organism",
        "wayfaring": "/Users/parzival/workspace/oneirocom/project89/wayfaring",
    }
    res = {}
    for k, p in repos.items():
        if Path(p).exists():
            proc = subprocess.run(["git", "-C", p, "status", "--short"], capture_output=True, text=True)
            res[k] = {"path": p, "returncode": proc.returncode, "git_status_short": proc.stdout.strip()}
    return res


def verify_prereg_lock(code_hashes: dict[str, str]):
    lock_path = OUT_DIR / "PREREG_LOCK.json"
    if not lock_path.exists():
        raise RuntimeError("STRICT PREREGISTRATION VIOLATION: PREREG_LOCK.json does not exist! Write PREREG_LOCK.json before running fresh seeds 301-320.")
    lock = json.loads(lock_path.read_text())
    for fname, cur_h in code_hashes.items():
        locked_h = lock.get("frozen_code_sha256", {}).get(fname)
        if locked_h != cur_h:
            raise RuntimeError(
                f"STRICT PREREGISTRATION VIOLATION: {fname} SHA-256 mismatch!\n"
                f"  PREREG_LOCK.json: {locked_h}\n"
                f"  Current file:     {cur_h}"
            )
    return lock


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", choices=["dev", "fresh"], required=True)
    parser.add_argument("--shard", type=str, default=None, help="Optional shard k/N (e.g. 0/2 or 1/2)")
    parser.add_argument("--merge-shards", type=int, default=None, help="Merge N shard files into final suite JSON")
    args = parser.parse_args()

    cfg = SeqConfigV22()
    assert cfg.bell_hold is False, "bell_hold MUST be False everywhere in v2.2!"

    org_path = OUT_DIR / "seq_organism_v2_2.py"
    run_path = OUT_DIR / "run_v2_2.py"
    code_hashes = {
        "seq_organism_v2_2.py": sha256_file(org_path),
        "run_v2_2.py": sha256_file(run_path),
    }

    if args.suite == "fresh":
        lock = verify_prereg_lock(code_hashes)
        print(f"PREREG_LOCK.json VERIFIED (locked_at_utc={lock['locked_at_utc']})", flush=True)

    all_seeds = DEV_SEEDS if args.suite == "dev" else FRESH_SEEDS

    if args.merge_shards is not None:
        n_shards = args.merge_shards
        records = []
        tot_rt = 0.0
        for k in range(n_shards):
            sp = OUT_DIR / f"results_{args.suite}_shard_{k}_of_{n_shards}.json"
            data = json.loads(sp.read_text())
            records.extend(data["per_seed_records"])
            tot_rt = max(tot_rt, data["shard_runtime_seconds"])
        seen = sorted(r["seed"] for r in records)
        assert seen == all_seeds, f"Shard seed mismatch: got {seen}, expected {all_seeds}"
        agg = aggregate_suite(f"{args.suite}_{all_seeds[0]}_{all_seeds[-1]}", records, tot_rt)
        out = {
            "version": "track_e_wseq_v2_2",
            "suite": args.suite,
            "code_sha256": code_hashes,
            "prereg_lock_sha256": sha256_file(OUT_DIR / "PREREG_LOCK.json") if (OUT_DIR / "PREREG_LOCK.json").exists() else None,
            "mouth_coherence_thresh": MOUTH_COH_THRESH,
            "amp_max_rail": AMP_MAX,
            "config": cfg.__dict__,
            "readonly_repo_git_status": check_repo_git_status(),
            "results": agg,
        }
        out_path = OUT_DIR / f"results_{args.suite}.json"
        out_path.write_text(json.dumps(out, indent=2))
        print(f"MERGED {n_shards} shards into {out_path} (n={len(all_seeds)})", flush=True)
        return

    if args.shard is not None:
        k_str, n_str = args.shard.split("/")
        k_idx, n_shards = int(k_str), int(n_str)
        run_seeds = [s for idx, s in enumerate(all_seeds) if idx % n_shards == k_idx]
        t0 = time.time()
        print(f"Running {args.suite} shard {k_idx}/{n_shards}: seeds={run_seeds}", flush=True)
        records = [run_seed_all(s, cfg) for s in run_seeds]
        rt = round(time.time() - t0, 3)
        sp = OUT_DIR / f"results_{args.suite}_shard_{k_idx}_of_{n_shards}.json"
        sp.write_text(json.dumps({
            "suite": args.suite,
            "shard": args.shard,
            "code_sha256": code_hashes,
            "shard_runtime_seconds": rt,
            "per_seed_records": records,
        }, indent=2))
        print(f"Shard {args.shard} done in {rt:.1f}s -> {sp}", flush=True)
        return

    t0 = time.time()
    print(f"Running {args.suite} full suite: seeds={all_seeds}", flush=True)
    records = [run_seed_all(s, cfg) for s in all_seeds]
    rt = round(time.time() - t0, 3)
    agg = aggregate_suite(f"{args.suite}_{all_seeds[0]}_{all_seeds[-1]}", records, rt)
    out = {
        "version": "track_e_wseq_v2_2",
        "suite": args.suite,
        "code_sha256": code_hashes,
        "prereg_lock_sha256": sha256_file(OUT_DIR / "PREREG_LOCK.json") if (OUT_DIR / "PREREG_LOCK.json").exists() else None,
        "mouth_coherence_thresh": MOUTH_COH_THRESH,
        "amp_max_rail": AMP_MAX,
        "config": cfg.__dict__,
        "readonly_repo_git_status": check_repo_git_status(),
        "results": agg,
    }
    out_path = OUT_DIR / f"results_{args.suite}.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"DONE {args.suite} in {rt:.1f}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
