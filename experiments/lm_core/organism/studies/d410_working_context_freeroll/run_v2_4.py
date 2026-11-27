"""
Wave 6 Track 6B (v2.4 / d410_working_context_freeroll) Frozen Preregistered Evaluation Runner
=============================================================================================

Covers 3 statistical Holm-Bonferroni families (W1, W2, W3; 11 directional paired tests)
plus 1 deterministic zero-perturbation invariant audit family (W4) on fresh seeds 341-360 (n=20):

  - Family W1 (Active Bistable Working-Context Latch Beats Passive Carry Across Distractors & Delays):
      W1_passive_carry (wc_mode=0, slow_bell only) vs W1_active_wc (wc_mode=1, Landau-Ginzburg latch)
      under identical 200-tu continuous clock, flux-gated FHN homeostat (refrac_mode=6), and exact
      d405 ctx_* defaults (ctx_gain=0.90, ctx_baseline=0.90, ctx_min=0.45, ctx_max=1.45).
      Evaluated on:
        (a) Distractor+Delay: Commit(P/Q) -> 1.5tu -> X1 -> 2.0tu -> X2 -> 25tu obs-OFF -> Probe A -> B/C
        (b) Extended Silent Obs-OFF Delay: Commit(P/Q) -> 50tu obs-OFF -> Probe A -> B/C
        (c) Delay Sweep Diagnostic: Commit(P/Q) -> 1.5tu -> X1 -> Delta in {5, 15, 30, 50} tu -> Probe A -> B/C
  - Family W2 (Causal Mid-Delay Ablation Proves Internal State Mediates Later Behavior):
      Exact same adapted W1_active_wc organism; at the exact midpoint of the obs-OFF delay,
      zeros ONLY org.wc[:] = 0.0 (leaving body.C, fast registers, W_seq_c, W_ctx, slow_bell,
      fatigue, refrac, pacemaker untouched). Reports both strict post-gate joint accuracy AND
      hub exit rate + conditional branch accuracy given hub exit.
  - Family W3 (Flux-Gated FHN Homeostat Sustains >=60 tu Continuous Free-Roll While Preserving D->A=0):
      W3_C3b_unforced (refrac_mode=0), W3_M5_static_fhn (refrac_mode=5), W3_M6_flux_fhn (refrac_mode=6)
      evaluated on BOTH T4 80-tu continuous free-roll (last-lit time, coherent reg & mouth hops,
      measured flux & rollout inhibition) AND T2 unforced live-ITI clearing (D->A, J12, last-lit time).
  - Family W4 (Deterministic Zero EP Perturbation & W_seq Isolation Invariants on 20/20 Seeds):
      max_refrac_inh_during_ep == 0.0, max_gate_during_encode_ep == 0.0,
      ep_grad_rel_err_active_vs_frozen == 0.0 (simultaneous refrac + wc active vs frozen),
      e2e |dC| vs W_seq/W_ctx=0 twin, Hermiticity error, and 0 hidden rail hits.

Strict guardrails:
  - Strictly 1 single-threaded CPU worker (OMP/OPENBLAS/MKL/NUMBA_NUM_THREADS=1).
  - Zero bare `assert` statements (explicit `_require` raising RuntimeError).
  - Records `python_optimize_flag`, `runtime_import_trace`, and `prereg_lock_sha256` in every output.
  - Refuses `--suite fresh` unless PREREG_LOCK.json exists and matches frozen code SHA-256 digests.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = (
    "/Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/"
    "studies/d410_working_context_freeroll/.numba_cache"
)
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numba
import numpy as np
import scipy
from scipy.stats import t as student_t

from seq_organism_v2_4 import (
    AMP_MAX,
    DT,
    LIT_THRESHOLD,
    SeqConfigV24,
    SeqOrganismV24,
    _require,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    make_cues_and_actions,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
FRESH_SEEDS = list(range(341, 361))  # n = 20 fresh seeds, strictly disjoint from all prior W_seq seeds
OUT_DIR = Path(
    "/Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/"
    "studies/d410_working_context_freeroll"
)
FRONTIER_ROOT = Path("/Users/parzival/workspace/foundation-frontier")
MOUTH_COH_THRESH = 0.68
POST_GATE_BRANCH_WINDOW_SAMPLES = 225  # 4.5 tu at power_every=2 (0.02 tu/sample)


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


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
    """Exact two-sided Wilcoxon signed-rank p-value via exact DP over doubled average ranks (zero diffs dropped)."""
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


def paired_seed_test(treat: list[float], ctrl: list[float], expected_direction: str) -> dict:
    _require(expected_direction in ("positive", "negative"), f"Invalid direction: {expected_direction}")
    t_arr = np.asarray(treat, dtype=np.float64)
    c_arr = np.asarray(ctrl, dtype=np.float64)
    _require(len(t_arr) == len(c_arr) and len(t_arr) > 0, "Paired vectors must have equal nonzero length")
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
    dir_match = (st["mean"] > 0.0) if expected_direction == "positive" else (st["mean"] < 0.0)
    return {
        "n_seeds": len(diffs),
        "expected_direction": expected_direction,
        "direction_matched": bool(dir_match),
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


def score_t2_horizon(out: dict, target_homes: list[int], target_actions: list[int], max_samples: int) -> dict:
    ms_clamped = min(max_samples, len(out["power_traj"]))
    p = out["power_traj"][:ms_clamped]
    ma = out["mouth_actions"][:ms_clamped]
    ms = out["mouth_scores"][:ms_clamped]
    rseq, _, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(
        ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02
    )
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    re = (rseq == target_homes)
    me = (mseq == target_actions)
    dme = (dm == target_actions)
    return {
        "reg_exact": re,
        "mouth_exact": me,
        "dwell_mouth_exact": dme,
        "joint_exact": (re and me and dme),
    }


def score_branch_post_gate(
    out: dict,
    mA: int,
    tgt_reg: int,
    other_reg: int,
    tgt_act: int,
    post_gate_samples: int = POST_GATE_BRANCH_WINDOW_SAMPLES,
) -> dict:
    """
    Score delayed branch readout on the fixed post-gate horizon `[0, first_gate_open + 4.5 tu]`.
    Returns strict joint accuracy (register exact + spoken mouth exact + dwell-aligned mouth exact)
    AND separate hub-exit indicator + conditional branch correctness given hub exit to {B, C}.
    """
    fgs = out["first_gate_open_sample"]
    max_s = (fgs + post_gate_samples) if fgs >= 0 else min(len(out["power_traj"]), post_gate_samples)
    ms_clamped = min(max_s, len(out["power_traj"]))
    p = out["power_traj"][:ms_clamped]
    ma = out["mouth_actions"][:ms_clamped]
    ms = out["mouth_scores"][:ms_clamped]

    rseq, _, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(
        ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02
    )
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)

    target_regs = [mA, tgt_reg]
    target_acts = [2, tgt_act]
    reg_exact = (rseq == target_regs)
    mouth_exact = (mseq == target_acts)
    dwell_exact = (dm == target_acts)
    joint_exact = reg_exact and mouth_exact and dwell_exact

    exited_to_bc = (len(rseq) >= 2 and rseq[0] == mA and rseq[1] in (tgt_reg, other_reg))
    correct_first_exit = (
        exited_to_bc
        and rseq[1] == tgt_reg
        and len(dm) >= 2
        and dm[0] == 2
        and dm[1] == tgt_act
    )
    return {
        "joint_exact": bool(joint_exact),
        "reg_exact": bool(reg_exact),
        "mouth_exact": bool(mouth_exact),
        "exited_to_bc": bool(exited_to_bc),
        "correct_first_exit": bool(correct_first_exit),
    }


def _w3_cfg(refrac_mode: int) -> SeqConfigV24:
    return SeqConfigV24(
        refrac_mode=refrac_mode,
        refrac_charge=0.04,
        refrac_decay=0.0,
        refrac_strength=6.0,
        refrac_thresh=0.58,
        refrac_off_thresh=0.15,
        refrac_tau_v=0.05,
        refrac_arousal_gain=4.0,
        refrac_flux_tau=0.50,
        refrac_flux_thresh=2.0,
        refrac_flux_gain=0.45,
        wc_mode=0,
        freeroll_suppressed=False,
    )


def _w1_cfg(wc_mode: int) -> SeqConfigV24:
    return SeqConfigV24(
        refrac_mode=6,
        refrac_charge=0.04,
        refrac_decay=0.0,
        refrac_strength=6.0,
        refrac_thresh=0.58,
        refrac_off_thresh=0.15,
        refrac_tau_v=0.05,
        refrac_arousal_gain=4.0,
        refrac_flux_tau=0.50,
        refrac_flux_thresh=2.0,
        refrac_flux_gain=0.45,
        wc_mode=wc_mode,
        wc_well=0.25,
        wc_theta=0.40,
        wc_write_gain=1.60,
        wc_occ_inh=2.20,
        wc_lat_inh=1.00,
        wc_clear_rate=0.033,
        freeroll_suppressed=False,
    )


# =================================================================================================
# W1 + W2 + W4: WORKING-CONTEXT DELAYED DISTRACTOR & CAUSAL ABLATION RUNNER
# =================================================================================================
def eval_w1_w2_arm(seed: int, wc_mode: int, run_ablation: bool = True) -> dict:
    cfg = _w1_cfg(wc_mode)
    # 7 cues/actions: 0=P, 1=Q, 2=A, 3=B, 4=C, 5=X1, 6=X2
    cues, actions = make_cues_and_actions(seed + 500, n_cues=7, n_actions=7, width=cfg.width)
    org = SeqOrganismV24(actions, seed=seed, cfg=cfg)
    org_z = SeqOrganismV24(actions, seed=seed, cfg=cfg)
    ord_rng = np.random.default_rng(seed + 90500)

    max_gate_train = 0.0
    iti_wc_after = []
    iti_lit_fracs = []

    # 1. Familiarize real sensory distractors X1 (5) and X2 (6) (4 episodes each)
    for _ in range(4):
        for d_idx in (5, 6):
            org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
            org_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
            r = org.present_cue(
                cues[d_idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                target_action=d_idx, run_ep=True, continuous_clock=True,
            )
            org_z.present_cue(
                cues[d_idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                target_action=d_idx, run_ep=True, continuous_clock=True,
            )
            max_gate_train = max(max_gate_train, r["max_gate_during_encode_ep"])

    # 2. Train context-branching episodes P->A->B and Q->A->C (16 alternating blocks)
    for _ in range(16):
        branches = [(0, 2, 3), (1, 2, 4)]
        if ord_rng.random() < 0.5:
            branches = branches[::-1]
        for br in branches:
            info = org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
            org_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
            iti_wc_after.append(info["max_wc_after"])
            iti_lit_fracs.append(info["lit_frac"])
            for idx in br:
                r = org.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )
                org_z.present_cue(
                    cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )
                max_gate_train = max(max_gate_train, r["max_gate_during_encode_ep"])

    e2e_dC = float(np.max(np.abs(org.body.C - org_z.body.C)))
    herm_err = float(np.max(np.abs(org.body.C - np.conj(org.body.C.T))))

    # W4 exact EP gradient isolation check: active (refrac + wc) vs frozen (refrac + wc)
    cl_a, cl_f = org.clone(), org.clone()
    reg_ep = int(np.argmax(cl_a.register_powers()))
    mask = np.ones(cfg.width, dtype=bool)
    ga, _, _ = cl_a.ep_measure(
        cues[3], mask, actions[3], reg_ep, refrac_freeze_override=False, wc_freeze_override=False,
        rng=np.random.default_rng(seed + 77100), pm_rng=np.random.default_rng(seed + 177100),
    )
    gf, _, _ = cl_f.ep_measure(
        cues[3], mask, actions[3], reg_ep, refrac_freeze_override=True, wc_freeze_override=True,
        rng=np.random.default_rng(seed + 77100), pm_rng=np.random.default_rng(seed + 177100),
    )
    ep_grad_rel_err = float(np.linalg.norm(ga - gf) / (np.linalg.norm(gf) + 1e-12))
    ep_grad_max_abs_err = float(np.max(np.abs(ga - gf)))

    # Unbiased home probe on separate clone
    cl_p = org.clone()
    cl_p.cfg = SeqConfigV24(accept_bar=cfg.accept_bar)
    prng, ppm = np.random.default_rng(seed + 91000), np.random.default_rng(seed + 191000)
    homes = [
        cl_p.present_cue(
            cues[i], learn_keys=False, learn_seq=False, learn_ctx=False,
            run_ep=False, continuous_clock=False, rng=prng, pm_rng=ppm,
        )["winner"]
        for i in range(7)
    ]
    distinct_homes = (len(set(homes)) == 7)
    mP, mQ, mA, mB, mC, mX1, mX2 = homes

    def _run_condition(
        distractors: list[np.ndarray],
        pre_tu: float,
        post_tu: float,
        betw_tu: float,
        n_per_branch: int,
        ablate: bool,
        rng_offset: int,
    ) -> dict:
        cl_e = org.clone()
        erng = np.random.default_rng(seed + rng_offset)
        pmr = np.random.default_rng(seed + 100000 + rng_offset)
        joints, exits, corr_exits, dist_ok = [], [], [], []
        wc_commit_vals, wc_release_vals, slow_probe_vals = [], [], []
        probe_g_max = 0.0
        roll_r_inh_max = 0.0
        gated_pk = 0.0
        rail_h = 0
        for _ in range(n_per_branch):
            for ci, tgt_reg, other_reg, tgt_act in [(0, mB, mC, 3), (1, mC, mB, 4)]:
                o = cl_e.delayed_distractor_probe(
                    cues[ci], cues[2],
                    distractor_cues=distractors,
                    pre_distractor_tu=pre_tu,
                    post_distractor_tu=post_tu,
                    between_distractors_tu=betw_tu,
                    roll_steps=1100,
                    ablate_wc_mid_delay=ablate,
                    rng=erng,
                    pm_rng=pmr,
                )
                sc = score_branch_post_gate(o, mA, tgt_reg, other_reg, tgt_act)
                joints.append(sc["joint_exact"])
                exits.append(sc["exited_to_bc"])
                if sc["exited_to_bc"]:
                    corr_exits.append(sc["correct_first_exit"])
                if len(distractors) == 2:
                    dist_ok.append(o["distractor_winners"] == [mX1, mX2])
                elif len(distractors) == 1:
                    dist_ok.append(o["distractor_winners"] == [mX1])
                wc_commit_vals.append(float(o["wc_after_commit"][homes[ci]]))
                wc_release_vals.append(float(o["wc_at_release"][homes[ci]]))
                slow_probe_vals.append(float(o["slow_before_probe"][homes[ci]]))
                probe_g_max = max(probe_g_max, o["probe_max_gate"])
                roll_r_inh_max = max(roll_r_inh_max, o["roll_max_refrac_inh"])
                gated_pk = max(gated_pk, o["gated_peak_unit_amp"])
                rail_h += o["rail_hits_hidden"]

        return {
            "joint_acc": float(np.mean(joints)),
            "hub_exit_rate": float(np.mean(exits)),
            "acc_given_exit": float(np.mean(corr_exits)) if corr_exits else 0.0,
            "n_exits": int(len(corr_exits)),
            "n_trials": int(len(joints)),
            "distractor_capture_rate": float(np.mean(dist_ok)) if dist_ok else -1.0,
            "mean_wc_after_commit": float(np.mean(wc_commit_vals)),
            "mean_wc_at_release": float(np.mean(wc_release_vals)),
            "mean_slow_before_probe": float(np.mean(slow_probe_vals)),
            "max_probe_gate": float(probe_g_max),
            "max_roll_refrac_inh": float(roll_r_inh_max),
            "gated_peak_unit_amp": float(gated_pk),
            "rail_hits_hidden": int(rail_h),
            "teleports_in_eval": int(cl_e.carving_stats["phase_teleports"]),
        }

    # Condition 1: Primary Distractor + Delay (X1, X2 + 25 tu obs-OFF, 6 trials/branch = 12 trials)
    dist_intact = _run_condition([cues[5], cues[6]], 1.5, 25.0, 2.0, 6, False, 95000)
    # Condition 2: Extended Silent Obs-OFF Delay (no distractors, 50 tu obs-OFF, 4 trials/branch = 8 trials)
    silent_intact = _run_condition([], 0.0, 50.0, 0.0, 4, False, 95500)
    # Condition 3: Delay Sweep Diagnostic (X1 + Delta in {5, 15, 30, 50} tu, 4 trials/branch = 8 trials/Delta)
    sweep = {}
    for d_tu in (5, 15, 30, 50):
        sweep[str(d_tu)] = _run_condition([cues[5]], 1.5, float(d_tu), 0.0, 4, False, 96000 + d_tu)
    sweep_30_50_mean = 0.5 * (sweep["30"]["joint_acc"] + sweep["50"]["joint_acc"])

    # W2 Causal Mid-Delay Ablation (on identical RNG streams)
    dist_abl = None
    silent_abl = None
    if run_ablation:
        dist_abl = _run_condition([cues[5], cues[6]], 1.5, 25.0, 2.0, 6, True, 95000)
        silent_abl = _run_condition([], 0.0, 50.0, 0.0, 4, True, 95500)

    return {
        "wc_mode": int(wc_mode),
        "homes": homes,
        "distinct_homes": bool(distinct_homes),
        "phase_teleports_train": int(org.carving_stats["phase_teleports"]),
        "max_gate_during_encode_ep": float(max_gate_train),
        "max_refrac_inh_during_ep": float(org.carving_stats["max_refrac_inh_during_ep"]),
        "ep_grad_rel_err_active_vs_frozen": ep_grad_rel_err,
        "ep_grad_max_abs_err_active_vs_frozen": ep_grad_max_abs_err,
        "e2e_C_max_diff_vs_zero": e2e_dC,
        "hermiticity_error": herm_err,
        "max_wc_after_iti": float(max(iti_wc_after)) if iti_wc_after else 0.0,
        "mean_iti_lit_frac": float(np.mean(iti_lit_fracs)) if iti_lit_fracs else 0.0,
        "W_ctx_B_P": float(org.W_ctx[mB, mP]),
        "W_ctx_C_Q": float(org.W_ctx[mC, mQ]),
        "W_ctx_B_Q": float(org.W_ctx[mB, mQ]),
        "W_ctx_C_P": float(org.W_ctx[mC, mP]),
        "distractor_delay": dist_intact,
        "silent_delay_50tu": silent_intact,
        "delay_sweep": sweep,
        "sweep_30_50_mean_joint": float(sweep_30_50_mean),
        "distractor_delay_mid_ablation": dist_abl,
        "silent_delay_50tu_mid_ablation": silent_abl,
    }


# =================================================================================================
# W3 + W4: FLUX-GATED FHN HOMEOSTAT (T2 ITI CLEARING + T4 80-tu CONTINUOUS FREE-ROLL)
# =================================================================================================
def eval_w3_arm(seed: int, refrac_mode: int) -> dict:
    cfg = _w3_cfg(refrac_mode)

    # --- Part A: T2 (A->B->C->D) unforced live-ITI clearing + J12 + W4 EP & e2e checks ---
    cues2, actions2 = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
    org2 = SeqOrganismV24(actions2, seed=seed, cfg=cfg)
    org2_z = SeqOrganismV24(actions2, seed=seed, cfg=cfg)
    max_gate_t2 = 0.0
    iti_lits2, iti_lastlits2, iti_flux2, iti_esens2, cue_esens2 = [], [], [], [], []
    for _ in range(16):
        info = org2.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
        org2_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
        iti_lits2.append(info["lit_frac"])
        iti_lastlits2.append(info["last_lit_tu"])
        iti_flux2.append(info["mean_flux"])
        iti_esens2.append(info["max_esens"])
        for idx in range(4):
            r = org2.present_cue(
                cues2[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                target_action=idx, run_ep=True, continuous_clock=True,
            )
            org2_z.present_cue(
                cues2[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                target_action=idx, run_ep=True, continuous_clock=True,
            )
            max_gate_t2 = max(max_gate_t2, r["max_gate_during_encode_ep"])
            cue_esens2.append(r["mean_esens_tune"])

    t2_e2e_dC = float(np.max(np.abs(org2.body.C - org2_z.body.C)))
    t2_herm_err = float(np.max(np.abs(org2.body.C - np.conj(org2.body.C.T))))

    cl_a, cl_f = org2.clone(), org2.clone()
    reg3 = int(np.argmax(cl_a.register_powers()))
    mask = np.ones(cfg.width, dtype=bool)
    ga, _, _ = cl_a.ep_measure(
        cues2[3], mask, actions2[3], reg3, refrac_freeze_override=False,
        rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000),
    )
    gf, _, _ = cl_f.ep_measure(
        cues2[3], mask, actions2[3], reg3, refrac_freeze_override=True,
        rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000),
    )
    t2_ep_rel_err = float(np.linalg.norm(ga - gf) / (np.linalg.norm(gf) + 1e-12))

    cl_p2 = org2.clone()
    cl_p2.cfg = SeqConfigV24(accept_bar=cfg.accept_bar)
    prng2, ppm2 = np.random.default_rng(seed + 80000), np.random.default_rng(seed + 180000)
    homes2 = [
        cl_p2.present_cue(
            cues2[i], learn_keys=False, learn_seq=False, learn_ctx=False,
            run_ep=False, continuous_clock=False, rng=prng2, pm_rng=ppm2,
        )["winner"]
        for i in range(4)
    ]
    t2_distinct = (len(set(homes2)) == 4)
    t2_d_to_a = float(np.linalg.norm(org2.W_seq_c[homes2[0], :, homes2[3], :]))

    cl_e2 = org2.clone()
    erng2, pmr2 = np.random.default_rng(seed + 85000), np.random.default_rng(seed + 185000)
    j12_list, jpg75_list, roll_r2, rail_h2 = [], [], [], 0
    for _ in range(10):
        o = cl_e2.free_roll(
            cues2[0], cue_steps=180, roll_steps=1600, seq_scale=cfg.seq_scale, ctx_gain=0.0,
            mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
            clear_state=False, continuous_clock=True, rng=erng2, pm_rng=pmr2,
        )
        sc12 = score_t2_horizon(o, homes2, [0, 1, 2, 3], max_samples=601)
        fgs = o["first_gate_open_sample"]
        sc_pg = score_t2_horizon(o, homes2, [0, 1, 2, 3], max_samples=(fgs + 375) if fgs >= 0 else 376)
        j12_list.append(sc12["joint_exact"])
        jpg75_list.append(sc_pg["joint_exact"])
        roll_r2.append(o["roll_max_refrac_inh"])
        rail_h2 += o["post_release_rail_hits_hidden"]

    # --- Part B: T4 (A->B->C->A) cyclic + 5 x 80-tu continuous autonomous free-roll ---
    cues4, actions4 = make_cues_and_actions(seed + 700, n_cues=3, n_actions=3, width=cfg.width)
    org4 = SeqOrganismV24(actions4, seed=seed, cfg=cfg)
    org4_z = SeqOrganismV24(actions4, seed=seed, cfg=cfg)
    max_gate_t4 = 0.0
    iti_lits4, iti_lastlits4, iti_flux4 = [], [], []
    for ep in range(18):
        info4 = org4.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
        org4_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
        iti_lits4.append(info4["lit_frac"])
        iti_lastlits4.append(info4["last_lit_tu"])
        iti_flux4.append(info4["mean_flux"])
        st = ep % 3
        for idx in [(st + k) % 3 for k in range(4)]:
            r = org4.present_cue(
                cues4[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                target_action=idx, run_ep=True, continuous_clock=True,
            )
            org4_z.present_cue(
                cues4[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                target_action=idx, run_ep=True, continuous_clock=True,
            )
            max_gate_t4 = max(max_gate_t4, r["max_gate_during_encode_ep"])

    t4_e2e_dC = float(np.max(np.abs(org4.body.C - org4_z.body.C)))
    cl4_a, cl4_f = org4.clone(), org4.clone()
    reg4_ep = int(np.argmax(cl4_a.register_powers()))
    ga4, _, _ = cl4_a.ep_measure(
        cues4[0], mask, actions4[0], reg4_ep, refrac_freeze_override=False,
        rng=np.random.default_rng(seed + 77200), pm_rng=np.random.default_rng(seed + 177200),
    )
    gf4, _, _ = cl4_f.ep_measure(
        cues4[0], mask, actions4[0], reg4_ep, refrac_freeze_override=True,
        rng=np.random.default_rng(seed + 77200), pm_rng=np.random.default_rng(seed + 177200),
    )
    t4_ep_rel_err = float(np.linalg.norm(ga4 - gf4) / (np.linalg.norm(gf4) + 1e-12))

    cl_p4 = org4.clone()
    cl_p4.cfg = SeqConfigV24(accept_bar=cfg.accept_bar)
    prng4, ppm4 = np.random.default_rng(seed + 98000), np.random.default_rng(seed + 198000)
    homes4 = [
        cl_p4.present_cue(
            cues4[i], learn_keys=False, learn_seq=False, learn_ctx=False,
            run_ep=False, continuous_clock=False, rng=prng4, pm_rng=ppm4,
        )["winner"]
        for i in range(3)
    ]
    t4_distinct = (len(set(homes4)) == 3)

    cl_e4 = org4.clone()
    erng4, pmr4 = np.random.default_rng(seed + 99500), np.random.default_rng(seed + 199500)
    ll80, rh80, mh80, dmh80, fl80, mfl80, ri80, pk80, rail_h4 = [], [], [], [], [], [], [], [], 0
    for _ in range(5):
        ol = cl_e4.free_roll(
            cues4[0], cue_steps=180, roll_steps=8000, seq_scale=cfg.seq_scale, ctx_gain=0.0,
            mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
            clear_state=False, continuous_clock=True, rng=erng4, pm_rng=pmr4,
        )
        ll80.append(ol["last_lit_tu"])
        rh80.append(count_cyclic_prefix_hops(ol["sequence"], homes4))
        mh80.append(count_cyclic_prefix_hops(ol["mouth_sequence"], [0, 1, 2]))
        dmh80.append(count_cyclic_prefix_hops(ol["dwell_spoken_actions"], [0, 1, 2]))
        fl80.append(ol["roll_mean_flux"])
        mfl80.append(ol["roll_max_flux"])
        ri80.append(ol["roll_max_refrac_inh"])
        pk80.append(ol["gated_peak_unit_amp"])
        rail_h4 += ol["post_release_rail_hits_hidden"]

    return {
        "refrac_mode": int(refrac_mode),
        # T2 metrics
        "t2_homes": homes2,
        "t2_distinct_homes": bool(t2_distinct),
        "t2_phase_teleports_total": int(cl_e2.carving_stats["phase_teleports"]),
        "t2_max_gate_during_encode_ep": float(max_gate_t2),
        "t2_max_refrac_inh_during_ep": float(org2.carving_stats["max_refrac_inh_during_ep"]),
        "t2_max_refrac_inh_during_roll": float(max(roll_r2)),
        "t2_ep_grad_rel_err_active_vs_frozen": t2_ep_rel_err,
        "t2_e2e_C_max_diff_vs_zero": t2_e2e_dC,
        "t2_hermiticity_error": t2_herm_err,
        "t2_mean_iti_lit_frac": float(np.mean(iti_lits2)),
        "t2_mean_iti_last_lit_tu": float(np.mean(iti_lastlits2)),
        "t2_mean_iti_flux": float(np.mean(iti_flux2)),
        "t2_max_iti_esens": float(max(iti_esens2)),
        "t2_mean_cue_esens": float(np.mean(cue_esens2)),
        "t2_cross_ep_D_to_A_norm": t2_d_to_a,
        "t2_joint_exact_12tu": float(np.mean(j12_list)),
        "t2_joint_exact_post_gate_7_5tu": float(np.mean(jpg75_list)),
        "t2_rail_hits_hidden": int(rail_h2),
        # T4 80-tu metrics
        "t4_homes": homes4,
        "t4_distinct_homes": bool(t4_distinct),
        "t4_phase_teleports_total": int(cl_e4.carving_stats["phase_teleports"]),
        "t4_max_gate_during_encode_ep": float(max_gate_t4),
        "t4_max_refrac_inh_during_ep": float(org4.carving_stats["max_refrac_inh_during_ep"]),
        "t4_ep_grad_rel_err_active_vs_frozen": t4_ep_rel_err,
        "t4_e2e_C_max_diff_vs_zero": t4_e2e_dC,
        "t4_mean_iti_lit_frac": float(np.mean(iti_lits4)),
        "t4_mean_iti_last_lit_tu": float(np.mean(iti_lastlits4)),
        "t4_mean_iti_flux": float(np.mean(iti_flux4)),
        "t4_80tu_last_lit_tu": float(np.mean(ll80)),
        "t4_80tu_ge_60tu_rate": float(np.mean([x >= 60.0 for x in ll80])),
        "t4_80tu_coherent_reg_hops": float(np.mean(rh80)),
        "t4_80tu_coherent_mouth_hops": float(np.mean(mh80)),
        "t4_80tu_coherent_dwell_mouth_hops": float(np.mean(dmh80)),
        "t4_80tu_mean_flux": float(np.mean(fl80)),
        "t4_80tu_max_flux": float(max(mfl80)),
        "t4_80tu_max_refrac_inh": float(max(ri80)),
        "t4_80tu_gated_peak_unit_amp": float(max(pk80)),
        "t4_80tu_rail_hits_hidden": int(rail_h4),
    }


def run_seed_all(seed: int) -> dict:
    ts = time.time()
    w1_passive = eval_w1_w2_arm(seed, wc_mode=0, run_ablation=False)
    w1_active = eval_w1_w2_arm(seed, wc_mode=1, run_ablation=True)

    w3_c3b = eval_w3_arm(seed, refrac_mode=0)
    w3_m5 = eval_w3_arm(seed, refrac_mode=5)
    w3_m6 = eval_w3_arm(seed, refrac_mode=6)

    rt = round(time.time() - ts, 3)
    print(
        f"  [seed {seed}] done in {rt:.1f}s | "
        f"W1 dist P/A={w1_passive['distractor_delay']['joint_acc']:.2f}/{w1_active['distractor_delay']['joint_acc']:.2f} "
        f"sil50={w1_passive['silent_delay_50tu']['joint_acc']:.2f}/{w1_active['silent_delay_50tu']['joint_acc']:.2f} | "
        f"W2 abl={w1_active['distractor_delay_mid_ablation']['joint_acc']:.2f} "
        f"(age={w1_active['distractor_delay']['acc_given_exit']:.2f}->{w1_active['distractor_delay_mid_ablation']['acc_given_exit']:.2f}) | "
        f"W3 T4_80tu M5/M6={w3_m5['t4_80tu_last_lit_tu']:.1f}/{w3_m6['t4_80tu_last_lit_tu']:.1f}tu "
        f"hops={w3_m5['t4_80tu_coherent_reg_hops']:.1f}/{w3_m6['t4_80tu_coherent_reg_hops']:.1f} "
        f"T2_DA C3b/M5/M6={w3_c3b['t2_cross_ep_D_to_A_norm']:.3f}/{w3_m5['t2_cross_ep_D_to_A_norm']:.3f}/{w3_m6['t2_cross_ep_D_to_A_norm']:.3f}",
        flush=True,
    )
    return {
        "seed": seed,
        "seed_runtime_seconds": rt,
        "w1_w2": {
            "W1_passive_carry": w1_passive,
            "W1_active_wc": w1_active,
        },
        "w3": {
            "W3_C3b_unforced": w3_c3b,
            "W3_M5_static_fhn": w3_m5,
            "W3_M6_flux_fhn": w3_m6,
        },
    }


# =================================================================================================
# AGGREGATION & PRE-DECLARED HOLM FAMILIES W1, W2, W3 (11 DIRECTIONAL TESTS) + W4 INVARIANTS
# =================================================================================================
DECLARED_TESTS_SPEC = {
    "W1_ctx": [
        ("W1_ctx::distractor_delay_joint::ActiveWC_vs_Passive", "positive"),
        ("W1_ctx::silent_delay_50tu_joint::ActiveWC_vs_Passive", "positive"),
        ("W1_ctx::sweep_30_50tu_mean_joint::ActiveWC_vs_Passive", "positive"),
    ],
    "W2_causal": [
        ("W2_causal::distractor_delay_joint::Intact_vs_MidDelayAbl", "positive"),
        ("W2_causal::distractor_delay_acc_given_exit::Intact_vs_MidDelayAbl", "positive"),
        ("W2_causal::silent_delay_50tu_joint::Intact_vs_MidDelayAbl", "positive"),
    ],
    "W3_freeroll_iti": [
        ("W3_freeroll_iti::T4_80tu_last_lit_tu::M6_flux_vs_M5_static", "positive"),
        ("W3_freeroll_iti::T4_80tu_coherent_reg_hops::M6_flux_vs_M5_static", "positive"),
        ("W3_freeroll_iti::T4_80tu_coherent_mouth_hops::M6_flux_vs_M5_static", "positive"),
        ("W3_freeroll_iti::T2_cross_ep_D_to_A::M6_flux_vs_C3b_unforced", "negative"),
        ("W3_freeroll_iti::T2_J12::M6_flux_vs_C3b_unforced", "positive"),
    ],
}


def _summarize_w1_arm(rows: list[dict], arm: str) -> dict:
    sub = [r["w1_w2"][arm] for r in rows]
    out = {
        "n_distinct_homes": sum(1 for x in sub if x["distinct_homes"]),
        "phase_teleports_train_total": sum(x["phase_teleports_train"] for x in sub),
        "max_gate_during_encode_ep_max": max(x["max_gate_during_encode_ep"] for x in sub),
        "max_refrac_inh_during_ep_max": max(x["max_refrac_inh_during_ep"] for x in sub),
        "max_ep_grad_rel_err": max(x["ep_grad_rel_err_active_vs_frozen"] for x in sub),
        "max_e2e_C_diff_vs_zero": max(x["e2e_C_max_diff_vs_zero"] for x in sub),
        "max_hermiticity_error": max(x["hermiticity_error"] for x in sub),
        "max_wc_after_iti_max": max(x["max_wc_after_iti"] for x in sub),
        "W_ctx_B_P": seed_stats([x["W_ctx_B_P"] for x in sub]),
        "W_ctx_C_Q": seed_stats([x["W_ctx_C_Q"] for x in sub]),
        "W_ctx_B_Q": seed_stats([x["W_ctx_B_Q"] for x in sub]),
        "W_ctx_C_P": seed_stats([x["W_ctx_C_P"] for x in sub]),
        "distractor_delay": {
            "joint_acc": seed_stats([x["distractor_delay"]["joint_acc"] for x in sub]),
            "hub_exit_rate": seed_stats([x["distractor_delay"]["hub_exit_rate"] for x in sub]),
            "acc_given_exit": seed_stats([x["distractor_delay"]["acc_given_exit"] for x in sub]),
            "distractor_capture_rate": seed_stats([x["distractor_delay"]["distractor_capture_rate"] for x in sub]),
            "mean_wc_after_commit": seed_stats([x["distractor_delay"]["mean_wc_after_commit"] for x in sub]),
            "mean_wc_at_release": seed_stats([x["distractor_delay"]["mean_wc_at_release"] for x in sub]),
            "mean_slow_before_probe": seed_stats([x["distractor_delay"]["mean_slow_before_probe"] for x in sub]),
            "max_probe_gate_max": max(x["distractor_delay"]["max_probe_gate"] for x in sub),
            "max_roll_refrac_inh_max": max(x["distractor_delay"]["max_roll_refrac_inh"] for x in sub),
            "rail_hits_hidden_total": sum(x["distractor_delay"]["rail_hits_hidden"] for x in sub),
            "teleports_total": sum(x["distractor_delay"]["teleports_in_eval"] for x in sub),
        },
        "silent_delay_50tu": {
            "joint_acc": seed_stats([x["silent_delay_50tu"]["joint_acc"] for x in sub]),
            "hub_exit_rate": seed_stats([x["silent_delay_50tu"]["hub_exit_rate"] for x in sub]),
            "acc_given_exit": seed_stats([x["silent_delay_50tu"]["acc_given_exit"] for x in sub]),
            "mean_wc_at_release": seed_stats([x["silent_delay_50tu"]["mean_wc_at_release"] for x in sub]),
            "max_probe_gate_max": max(x["silent_delay_50tu"]["max_probe_gate"] for x in sub),
            "rail_hits_hidden_total": sum(x["silent_delay_50tu"]["rail_hits_hidden"] for x in sub),
        },
        "delay_sweep": {
            d: {
                "joint_acc": seed_stats([x["delay_sweep"][d]["joint_acc"] for x in sub]),
                "hub_exit_rate": seed_stats([x["delay_sweep"][d]["hub_exit_rate"] for x in sub]),
                "acc_given_exit": seed_stats([x["delay_sweep"][d]["acc_given_exit"] for x in sub]),
                "mean_wc_at_release": seed_stats([x["delay_sweep"][d]["mean_wc_at_release"] for x in sub]),
            }
            for d in ("5", "15", "30", "50")
        },
        "sweep_30_50_mean_joint": seed_stats([x["sweep_30_50_mean_joint"] for x in sub]),
    }
    if sub[0]["distractor_delay_mid_ablation"] is not None:
        out["distractor_delay_mid_ablation"] = {
            "joint_acc": seed_stats([x["distractor_delay_mid_ablation"]["joint_acc"] for x in sub]),
            "hub_exit_rate": seed_stats([x["distractor_delay_mid_ablation"]["hub_exit_rate"] for x in sub]),
            "acc_given_exit": seed_stats([x["distractor_delay_mid_ablation"]["acc_given_exit"] for x in sub]),
            "mean_wc_at_release": seed_stats([x["distractor_delay_mid_ablation"]["mean_wc_at_release"] for x in sub]),
            "rail_hits_hidden_total": sum(x["distractor_delay_mid_ablation"]["rail_hits_hidden"] for x in sub),
        }
        out["silent_delay_50tu_mid_ablation"] = {
            "joint_acc": seed_stats([x["silent_delay_50tu_mid_ablation"]["joint_acc"] for x in sub]),
            "hub_exit_rate": seed_stats([x["silent_delay_50tu_mid_ablation"]["hub_exit_rate"] for x in sub]),
            "acc_given_exit": seed_stats([x["silent_delay_50tu_mid_ablation"]["acc_given_exit"] for x in sub]),
            "mean_wc_at_release": seed_stats([x["silent_delay_50tu_mid_ablation"]["mean_wc_at_release"] for x in sub]),
        }
    return out


def _summarize_w3_arm(rows: list[dict], arm: str) -> dict:
    sub = [r["w3"][arm] for r in rows]
    metrics = (
        "t2_mean_iti_lit_frac", "t2_mean_iti_last_lit_tu", "t2_mean_iti_flux",
        "t2_max_iti_esens", "t2_mean_cue_esens",
        "t2_cross_ep_D_to_A_norm", "t2_joint_exact_12tu", "t2_joint_exact_post_gate_7_5tu",
        "t4_mean_iti_lit_frac", "t4_mean_iti_last_lit_tu", "t4_mean_iti_flux",
        "t4_80tu_last_lit_tu", "t4_80tu_ge_60tu_rate",
        "t4_80tu_coherent_reg_hops", "t4_80tu_coherent_mouth_hops", "t4_80tu_coherent_dwell_mouth_hops",
        "t4_80tu_mean_flux", "t4_80tu_max_flux", "t4_80tu_max_refrac_inh",
    )
    return {
        "n_t2_distinct_homes": sum(1 for x in sub if x["t2_distinct_homes"]),
        "n_t4_distinct_homes": sum(1 for x in sub if x["t4_distinct_homes"]),
        "t2_D_to_A_exact_zero_count": sum(1 for x in sub if x["t2_cross_ep_D_to_A_norm"] == 0.0),
        "phase_teleports_total": sum(x["t2_phase_teleports_total"] + x["t4_phase_teleports_total"] for x in sub),
        "t2_max_gate_during_encode_ep_max": max(x["t2_max_gate_during_encode_ep"] for x in sub),
        "t4_max_gate_during_encode_ep_max": max(x["t4_max_gate_during_encode_ep"] for x in sub),
        "t2_max_refrac_inh_during_ep_max": max(x["t2_max_refrac_inh_during_ep"] for x in sub),
        "t4_max_refrac_inh_during_ep_max": max(x["t4_max_refrac_inh_during_ep"] for x in sub),
        "t2_max_refrac_inh_during_roll_max": max(x["t2_max_refrac_inh_during_roll"] for x in sub),
        "t4_80tu_max_refrac_inh_max": max(x["t4_80tu_max_refrac_inh"] for x in sub),
        "t2_max_ep_grad_rel_err": max(x["t2_ep_grad_rel_err_active_vs_frozen"] for x in sub),
        "t4_max_ep_grad_rel_err": max(x["t4_ep_grad_rel_err_active_vs_frozen"] for x in sub),
        "t2_max_e2e_C_diff_vs_zero": max(x["t2_e2e_C_max_diff_vs_zero"] for x in sub),
        "t4_max_e2e_C_diff_vs_zero": max(x["t4_e2e_C_max_diff_vs_zero"] for x in sub),
        "t2_max_hermiticity_error": max(x["t2_hermiticity_error"] for x in sub),
        "rail_hits_hidden_total": sum(x["t2_rail_hits_hidden"] + x["t4_80tu_rail_hits_hidden"] for x in sub),
        **{m: seed_stats([x[m] for x in sub]) for m in metrics},
    }


def aggregate_suite(suite_name: str, per_seed_records: list[dict], runtime_seconds: float) -> dict:
    rows = sorted(per_seed_records, key=lambda r: r["seed"])
    seeds = [r["seed"] for r in rows]

    w1_sum = {arm: _summarize_w1_arm(rows, arm) for arm in ("W1_passive_carry", "W1_active_wc")}
    w3_sum = {arm: _summarize_w3_arm(rows, arm) for arm in ("W3_C3b_unforced", "W3_M5_static_fhn", "W3_M6_flux_fhn")}

    paired = {}
    # Family W1
    paired["W1_ctx::distractor_delay_joint::ActiveWC_vs_Passive"] = paired_seed_test(
        [r["w1_w2"]["W1_active_wc"]["distractor_delay"]["joint_acc"] for r in rows],
        [r["w1_w2"]["W1_passive_carry"]["distractor_delay"]["joint_acc"] for r in rows],
        "positive",
    )
    paired["W1_ctx::silent_delay_50tu_joint::ActiveWC_vs_Passive"] = paired_seed_test(
        [r["w1_w2"]["W1_active_wc"]["silent_delay_50tu"]["joint_acc"] for r in rows],
        [r["w1_w2"]["W1_passive_carry"]["silent_delay_50tu"]["joint_acc"] for r in rows],
        "positive",
    )
    paired["W1_ctx::sweep_30_50tu_mean_joint::ActiveWC_vs_Passive"] = paired_seed_test(
        [r["w1_w2"]["W1_active_wc"]["sweep_30_50_mean_joint"] for r in rows],
        [r["w1_w2"]["W1_passive_carry"]["sweep_30_50_mean_joint"] for r in rows],
        "positive",
    )

    # Family W2
    paired["W2_causal::distractor_delay_joint::Intact_vs_MidDelayAbl"] = paired_seed_test(
        [r["w1_w2"]["W1_active_wc"]["distractor_delay"]["joint_acc"] for r in rows],
        [r["w1_w2"]["W1_active_wc"]["distractor_delay_mid_ablation"]["joint_acc"] for r in rows],
        "positive",
    )
    paired["W2_causal::distractor_delay_acc_given_exit::Intact_vs_MidDelayAbl"] = paired_seed_test(
        [r["w1_w2"]["W1_active_wc"]["distractor_delay"]["acc_given_exit"] for r in rows],
        [r["w1_w2"]["W1_active_wc"]["distractor_delay_mid_ablation"]["acc_given_exit"] for r in rows],
        "positive",
    )
    paired["W2_causal::silent_delay_50tu_joint::Intact_vs_MidDelayAbl"] = paired_seed_test(
        [r["w1_w2"]["W1_active_wc"]["silent_delay_50tu"]["joint_acc"] for r in rows],
        [r["w1_w2"]["W1_active_wc"]["silent_delay_50tu_mid_ablation"]["joint_acc"] for r in rows],
        "positive",
    )

    # Family W3
    paired["W3_freeroll_iti::T4_80tu_last_lit_tu::M6_flux_vs_M5_static"] = paired_seed_test(
        [r["w3"]["W3_M6_flux_fhn"]["t4_80tu_last_lit_tu"] for r in rows],
        [r["w3"]["W3_M5_static_fhn"]["t4_80tu_last_lit_tu"] for r in rows],
        "positive",
    )
    paired["W3_freeroll_iti::T4_80tu_coherent_reg_hops::M6_flux_vs_M5_static"] = paired_seed_test(
        [r["w3"]["W3_M6_flux_fhn"]["t4_80tu_coherent_reg_hops"] for r in rows],
        [r["w3"]["W3_M5_static_fhn"]["t4_80tu_coherent_reg_hops"] for r in rows],
        "positive",
    )
    paired["W3_freeroll_iti::T4_80tu_coherent_mouth_hops::M6_flux_vs_M5_static"] = paired_seed_test(
        [r["w3"]["W3_M6_flux_fhn"]["t4_80tu_coherent_mouth_hops"] for r in rows],
        [r["w3"]["W3_M5_static_fhn"]["t4_80tu_coherent_mouth_hops"] for r in rows],
        "positive",
    )
    paired["W3_freeroll_iti::T2_cross_ep_D_to_A::M6_flux_vs_C3b_unforced"] = paired_seed_test(
        [r["w3"]["W3_M6_flux_fhn"]["t2_cross_ep_D_to_A_norm"] for r in rows],
        [r["w3"]["W3_C3b_unforced"]["t2_cross_ep_D_to_A_norm"] for r in rows],
        "negative",
    )
    paired["W3_freeroll_iti::T2_J12::M6_flux_vs_C3b_unforced"] = paired_seed_test(
        [r["w3"]["W3_M6_flux_fhn"]["t2_joint_exact_12tu"] for r in rows],
        [r["w3"]["W3_C3b_unforced"]["t2_joint_exact_12tu"] for r in rows],
        "positive",
    )

    families = {}
    for fam_name, spec_list in DECLARED_TESTS_SPEC.items():
        members = [name for name, _ in spec_list]
        families[fam_name] = {
            "n_tests": len(members),
            "members": members,
            "holm_wilcoxon_primary": holm_bonferroni({k: paired[k]["exact_wilcoxon_p_two_sided"] for k in members}),
            "holm_sign_secondary": holm_bonferroni({k: paired[k]["exact_sign_p_two_sided"] for k in members}),
        }

    # Family W4 deterministic invariant audit summary
    w4_audit = {
        "n_seeds": len(rows),
        "W1_active_wc_max_refrac_inh_during_ep": w1_sum["W1_active_wc"]["max_refrac_inh_during_ep_max"],
        "W1_active_wc_max_gate_during_encode_ep": w1_sum["W1_active_wc"]["max_gate_during_encode_ep_max"],
        "W1_active_wc_max_ep_grad_rel_err": w1_sum["W1_active_wc"]["max_ep_grad_rel_err"],
        "W1_active_wc_max_e2e_dC": w1_sum["W1_active_wc"]["max_e2e_C_diff_vs_zero"],
        "W1_active_wc_max_herm_err": w1_sum["W1_active_wc"]["max_hermiticity_error"],
        "W3_M6_t2_max_refrac_inh_during_ep": w3_sum["W3_M6_flux_fhn"]["t2_max_refrac_inh_during_ep_max"],
        "W3_M6_t4_max_refrac_inh_during_ep": w3_sum["W3_M6_flux_fhn"]["t4_max_refrac_inh_during_ep_max"],
        "W3_M6_t2_max_gate_during_encode_ep": w3_sum["W3_M6_flux_fhn"]["t2_max_gate_during_encode_ep_max"],
        "W3_M6_t4_max_gate_during_encode_ep": w3_sum["W3_M6_flux_fhn"]["t4_max_gate_during_encode_ep_max"],
        "W3_M6_t2_max_ep_grad_rel_err": w3_sum["W3_M6_flux_fhn"]["t2_max_ep_grad_rel_err"],
        "W3_M6_t4_max_ep_grad_rel_err": w3_sum["W3_M6_flux_fhn"]["t4_max_ep_grad_rel_err"],
        "W3_M6_t2_max_e2e_dC": w3_sum["W3_M6_flux_fhn"]["t2_max_e2e_C_diff_vs_zero"],
        "W3_M6_t4_max_e2e_dC": w3_sum["W3_M6_flux_fhn"]["t4_max_e2e_C_diff_vs_zero"],
        "W3_M6_t2_max_herm_err": w3_sum["W3_M6_flux_fhn"]["t2_max_hermiticity_error"],
        "all_arms_phase_teleports_total": (
            w1_sum["W1_passive_carry"]["phase_teleports_train_total"]
            + w1_sum["W1_passive_carry"]["distractor_delay"]["teleports_total"]
            + w1_sum["W1_active_wc"]["phase_teleports_train_total"]
            + w1_sum["W1_active_wc"]["distractor_delay"]["teleports_total"]
            + w3_sum["W3_C3b_unforced"]["phase_teleports_total"]
            + w3_sum["W3_M5_static_fhn"]["phase_teleports_total"]
            + w3_sum["W3_M6_flux_fhn"]["phase_teleports_total"]
        ),
        "all_arms_rail_hits_hidden_total": (
            w1_sum["W1_passive_carry"]["distractor_delay"]["rail_hits_hidden_total"]
            + w1_sum["W1_passive_carry"]["silent_delay_50tu"]["rail_hits_hidden_total"]
            + w1_sum["W1_active_wc"]["distractor_delay"]["rail_hits_hidden_total"]
            + w1_sum["W1_active_wc"]["silent_delay_50tu"]["rail_hits_hidden_total"]
            + w1_sum["W1_active_wc"]["distractor_delay_mid_ablation"]["rail_hits_hidden_total"]
            + w3_sum["W3_C3b_unforced"]["rail_hits_hidden_total"]
            + w3_sum["W3_M5_static_fhn"]["rail_hits_hidden_total"]
            + w3_sum["W3_M6_flux_fhn"]["rail_hits_hidden_total"]
        ),
        "all_invariants_pass": bool(
            w1_sum["W1_active_wc"]["max_refrac_inh_during_ep_max"] == 0.0
            and w1_sum["W1_active_wc"]["max_gate_during_encode_ep_max"] == 0.0
            and w1_sum["W1_active_wc"]["max_ep_grad_rel_err"] == 0.0
            and w1_sum["W1_active_wc"]["max_e2e_C_diff_vs_zero"] <= 1e-6
            and w1_sum["W1_active_wc"]["max_hermiticity_error"] <= 1e-12
            and w3_sum["W3_M6_flux_fhn"]["t2_max_refrac_inh_during_ep_max"] == 0.0
            and w3_sum["W3_M6_flux_fhn"]["t4_max_refrac_inh_during_ep_max"] == 0.0
            and w3_sum["W3_M6_flux_fhn"]["t2_max_gate_during_encode_ep_max"] == 0.0
            and w3_sum["W3_M6_flux_fhn"]["t4_max_gate_during_encode_ep_max"] == 0.0
            and w3_sum["W3_M6_flux_fhn"]["t2_max_ep_grad_rel_err"] == 0.0
            and w3_sum["W3_M6_flux_fhn"]["t4_max_ep_grad_rel_err"] == 0.0
            and w3_sum["W3_M6_flux_fhn"]["t2_max_e2e_C_diff_vs_zero"] <= 1e-6
            and w3_sum["W3_M6_flux_fhn"]["t4_max_e2e_C_diff_vs_zero"] <= 1e-6
            and w3_sum["W3_M6_flux_fhn"]["t2_max_hermiticity_error"] <= 1e-12
            and (
                w1_sum["W1_passive_carry"]["phase_teleports_train_total"]
                + w1_sum["W1_passive_carry"]["distractor_delay"]["teleports_total"]
                + w1_sum["W1_active_wc"]["phase_teleports_train_total"]
                + w1_sum["W1_active_wc"]["distractor_delay"]["teleports_total"]
                + w3_sum["W3_C3b_unforced"]["phase_teleports_total"]
                + w3_sum["W3_M5_static_fhn"]["phase_teleports_total"]
                + w3_sum["W3_M6_flux_fhn"]["phase_teleports_total"]
            ) == 0
            and (
                w1_sum["W1_passive_carry"]["distractor_delay"]["rail_hits_hidden_total"]
                + w1_sum["W1_passive_carry"]["silent_delay_50tu"]["rail_hits_hidden_total"]
                + w1_sum["W1_active_wc"]["distractor_delay"]["rail_hits_hidden_total"]
                + w1_sum["W1_active_wc"]["silent_delay_50tu"]["rail_hits_hidden_total"]
                + w1_sum["W1_active_wc"]["distractor_delay_mid_ablation"]["rail_hits_hidden_total"]
                + w3_sum["W3_C3b_unforced"]["rail_hits_hidden_total"]
                + w3_sum["W3_M5_static_fhn"]["rail_hits_hidden_total"]
                + w3_sum["W3_M6_flux_fhn"]["rail_hits_hidden_total"]
            ) == 0
        ),
    }

    return {
        "suite_name": suite_name,
        "seeds": seeds,
        "n_seeds": len(seeds),
        "runtime_seconds": round(runtime_seconds, 3),
        "w1_w2_summary": w1_sum,
        "w3_summary": w3_sum,
        "w4_invariants": w4_audit,
        "paired_tests": paired,
        "holm_families": families,
        "per_seed": rows,
    }


def collect_runtime_import_trace() -> dict:
    loaded = {}
    for name, mod in sorted(sys.modules.items()):
        fpath = getattr(mod, "__file__", None)
        if not fpath:
            continue
        p = Path(fpath).resolve()
        s = str(p)
        if "lm_core" in s or "d410_working_context_freeroll" in s:
            if p.exists() and p.is_file():
                loaded[name] = {"path": s, "sha256": sha256_file(p)}
    lm_files = [v["path"] for k, v in loaded.items() if k == "lm_core" or k.startswith("lm_core.")]
    all_from_frontier = all(p.startswith(str(FRONTIER_ROOT) + "/") for p in lm_files)
    return {
        "python_version": platform.python_version(),
        "python_optimize_flag": int(sys.flags.optimize),
        "numpy_version": np.__version__,
        "scipy_version": scipy.__version__,
        "numba_version": numba.__version__,
        "all_loaded_lm_core_from_frontier": all_from_frontier,
        "loaded_modules": loaded,
    }


def check_repo_git_status() -> dict:
    head = subprocess.run(["git", "-C", str(FRONTIER_ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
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
        capture_output=True, text=True,
    ).stdout.strip()
    return {
        "foundation_frontier": {
            "path": str(FRONTIER_ROOT),
            "head": head,
            "git_status_v1_organism_core": st_core,
        }
    }


def scan_prior_wseq_seeds() -> dict:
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
    return {
        "prior_wseq_dirs": [d.name for d in wseq_dirs],
        "n_prior_json_files": n_files,
        "n_unique_json_contents": len(unique_hashes),
        "prior_wseq_seeds_found": sorted(used),
        "overlap_with_341_360": overlap,
    }


def write_prereg_lock(code_hashes: dict[str, str]) -> Path:
    lock_path = OUT_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), "PREREG_LOCK.json already exists! Refusing to overwrite.")
    fresh_present = sorted(p.name for p in OUT_DIR.glob("results_fresh*.json"))
    _require(len(fresh_present) == 0, f"Fresh files already present at lock time: {fresh_present}")
    p1 = scan_prior_wseq_seeds()
    _require(len(p1["overlap_with_341_360"]) == 0, f"Seed overlap detected: {p1['overlap_with_341_360']}")

    dev_artifacts = {}
    for p in sorted(OUT_DIR.glob("dev_*.py")):
        dev_artifacts[p.name] = sha256_file(p)
    dev_res = OUT_DIR / "results_dev.json"
    _require(dev_res.exists(), "results_dev.json must exist before creating PREREG_LOCK.json")
    dev_data = json.loads(dev_res.read_text())
    _require(
        dev_data.get("code_sha256") == code_hashes,
        "results_dev.json code_sha256 does not match current frozen code! Re-run dev on frozen code first.",
    )
    dev_artifacts["results_dev.json"] = sha256_file(dev_res)

    lock = {
        "study_id": "d410_working_context_freeroll",
        "version": "wave6_track6b_wseq_v2_4",
        "locked_at_utc": utc_now_iso(),
        "fresh_files_present_at_lock": fresh_present,
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "primary_test": "exact_two_sided_wilcoxon_signed_rank_dp_pratt_false",
        "secondary_test": "exact_two_sided_binomial_sign_test",
        "multiple_testing": "holm_bonferroni_within_each_declared_family_alpha_0_05",
        "declared_holm_families": {
            fam: {
                "n_tests": len(spec),
                "members": [name for name, _ in spec],
                "expected_directions": {name: d for name, d in spec},
            }
            for fam, spec in DECLARED_TESTS_SPEC.items()
        },
        "total_preregistered_statistical_tests": sum(len(v) for v in DECLARED_TESTS_SPEC.values()),
        "w4_deterministic_invariant_gates": {
            "max_refrac_inh_during_ep": "== 0.0 on 20/20 seeds",
            "max_gate_during_encode_ep": "== 0.0 on 20/20 seeds",
            "ep_grad_rel_err_active_vs_frozen": "== 0.0 on 20/20 seeds (refrac + wc active vs frozen)",
            "max_e2e_C_diff_vs_zero_live_iti": "<= 1e-6 on 20/20 seeds",
            "max_hermiticity_error": "<= 1e-12 on 20/20 seeds",
            "phase_teleports_total": "== 0 across all continuous-clock arms and seeds",
            "hidden_rail_hits": "== 0 across all arms and seeds",
        },
        "frozen_code_sha256": code_hashes,
        "dev_artifacts_sha256": dev_artifacts,
        "p1_prior_wseq_seed_scan": p1,
        "p2_runtime_import_trace": collect_runtime_import_trace(),
        "p2_git_status_at_lock": check_repo_git_status(),
    }
    lock_path.write_text(json.dumps(lock, indent=2) + "\n")
    return lock_path


def verify_prereg_lock(code_hashes: dict[str, str]) -> tuple[dict, str]:
    lock_path = OUT_DIR / "PREREG_LOCK.json"
    _require(lock_path.exists(), "STRICT PREREGISTRATION VIOLATION: PREREG_LOCK.json does not exist!")
    lock = json.loads(lock_path.read_text())
    for fname, cur_h in code_hashes.items():
        locked_h = lock.get("frozen_code_sha256", {}).get(fname)
        _require(
            locked_h == cur_h,
            f"STRICT PREREGISTRATION VIOLATION: {fname} SHA-256 mismatch!\n"
            f"  PREREG_LOCK.json: {locked_h}\n"
            f"  Current file:     {cur_h}",
        )
    return lock, sha256_file(lock_path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", choices=["dev", "fresh"], default=None)
    parser.add_argument("--make-lock", action="store_true", help="Create PREREG_LOCK.json after dev verification")
    parser.add_argument("--determinism-seed", type=int, default=None, help="Run single seed determinism check")
    parser.add_argument("--out-file", type=str, default=None, help="Output filename for determinism run")
    args = parser.parse_args()

    cfg_ref = SeqConfigV24()
    _require(cfg_ref.bell_hold is False, "bell_hold MUST be False everywhere in v2.4!")

    org_path = OUT_DIR / "seq_organism_v2_4.py"
    run_path = OUT_DIR / "run_v2_4.py"
    code_hashes = {
        "seq_organism_v2_4.py": sha256_file(org_path),
        "run_v2_4.py": sha256_file(run_path),
    }

    if args.make_lock:
        lp = write_prereg_lock(code_hashes)
        print(f"LOCKED PREREG_LOCK.json -> {lp} (sha256={sha256_file(lp)})", flush=True)
        return

    _require(args.suite is not None, "Must specify --suite dev|fresh (or --make-lock)")

    lock_sha = None
    if args.suite == "fresh":
        lock, lock_sha = verify_prereg_lock(code_hashes)
        print(f"PREREG_LOCK.json VERIFIED (locked_at_utc={lock['locked_at_utc']})", flush=True)

    if args.determinism_seed is not None:
        t0 = time.time()
        started_utc = utc_now_iso()
        rec = run_seed_all(args.determinism_seed)
        finished_utc = utc_now_iso()
        out_name = args.out_file or f"determinism_seed_{args.determinism_seed}.json"
        out_p = OUT_DIR / out_name
        out_p.write_text(json.dumps({
            "version": "d410_working_context_freeroll_v2_4",
            "suite": args.suite,
            "python_optimize_flag": int(sys.flags.optimize),
            "code_sha256": code_hashes,
            "prereg_lock_sha256": lock_sha,
            "started_at_utc": started_utc,
            "finished_at_utc": finished_utc,
            "runtime_seconds": round(time.time() - t0, 3),
            "runtime_import_trace": collect_runtime_import_trace(),
            "seed_record": rec,
        }, indent=2) + "\n")
        print(f"DETERMINISM SEED {args.determinism_seed} -> {out_p}", flush=True)
        return

    all_seeds = DEV_SEEDS if args.suite == "dev" else FRESH_SEEDS
    started_utc = utc_now_iso()
    t0 = time.time()
    print(f"Running {args.suite} full suite on 1 single-threaded CPU: seeds={all_seeds}", flush=True)
    records = [run_seed_all(s) for s in all_seeds]
    rt = round(time.time() - t0, 3)
    finished_utc = utc_now_iso()
    agg = aggregate_suite(f"{args.suite}_{all_seeds[0]}_{all_seeds[-1]}", records, rt)
    out = {
        "version": "d410_working_context_freeroll_v2_4",
        "suite": args.suite,
        "python_optimize_flag": int(sys.flags.optimize),
        "code_sha256": code_hashes,
        "prereg_lock_sha256": lock_sha,
        "started_at_utc": started_utc,
        "finished_at_utc": finished_utc,
        "mouth_coherence_thresh": MOUTH_COH_THRESH,
        "amp_max_rail": AMP_MAX,
        "post_gate_branch_window_tu": round(POST_GATE_BRANCH_WINDOW_SAMPLES * 2 * DT, 3),
        "config_w1_passive": _w1_cfg(0).__dict__,
        "config_w1_active": _w1_cfg(1).__dict__,
        "config_w3_m5": _w3_cfg(5).__dict__,
        "config_w3_m6": _w3_cfg(6).__dict__,
        "runtime_import_trace": collect_runtime_import_trace(),
        "readonly_repo_git_status": check_repo_git_status(),
        "results": agg,
    }
    out_path = OUT_DIR / f"results_{args.suite}.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n")
    print(f"DONE {args.suite} in {rt:.1f}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
