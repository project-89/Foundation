"""
Stage 1B (v2.5 / d413_self_gated_ode_credit_context) Frozen Preregistered Evaluation Runner
===========================================================================================

Unifies inside ONE continuous-time coupled-oscillator body (SeqOrganismV25):
  - Zero-(-8)-gap Sensory-Onset Fast Refractory Pulse (`onset_mode=1`, `ext_-8 = 0/0/0/0`, `retries=0`)
  - Flux-Gated FHN Global Homeostat (`refrac_mode=6`, preserves `D->A=0` & `80-tu` free-roll)
  - Bistable Landau-Ginzburg Working-Context Latch (`wc_mode=1`)
  - Internal Bistable Branch-Commit Latch (`bc_mode=1`) + Self-Gated Continuous ODE Bond Eligibility (`elig_mode=1`)

Pre-Registered Primary Holm-Bonferroni Family (`PRIMARY_SG1_SG3`, m = 4 directional paired tests, n = 20 fresh seeds 361-380):
  1. `SG1::T2_J12::OnsetON_vs_OnsetOFF` (positive):
       Sensory-onset pulse rescues d405 A4c collapse with literally 0/0/0/0 ext -8 steps and 0 match-retries.
  2. `SG2::delayed_branch_joint::SelfGated_vs_NoElig` (positive):
       Self-gated continuous ODE eligibility learns delayed-outcome context branching across X1,X2 + 25-tu obs-OFF
       + post-branch distractor + 45-tu outcome delay, beating tau_e=0 passive carry.
  3. `SG3a::delayed_branch_joint::SelfGated_vs_ShuffledOutcome` (positive):
       Causal credit alignment against permuted-episode outcomes with matched ODE trace & update magnitudes.
  4. `SG3b::delayed_branch_joint::SelfGated_Intact_vs_MidDelayWCReset` (positive):
       Zeroing ONLY `org.wc[:] = 0.0` mid-delay during obs-OFF collapses learned branching toward chance.

Pre-Registered Secondary Isolating Family (`SECONDARY_ISOLATION`, m = 5 directional paired tests, Holm-Bonferroni):
  1. `S1::delayed_branch_joint::SelfGated_vs_Ungated` (positive): isolates internal self-gate g_self(t) vs g_self==1.
  2. `S2::delayed_branch_joint::SelfGated_vs_PreLearningBase` (positive): confirms Phase-2 delayed-reward learning.
  3. `S3::delayed_branch_acc_given_exit::Intact_vs_MidDelayWCReset` (positive): isolates branch choice from hub exit.
  4. `S4::T4_80tu_last_lit_tu::OnsetON_M6_vs_OnsetON_M5` (positive): preserves >=60 tu continuous free-roll at 0 -8 gaps.
  5. `S5::silent50_joint::SelfGated_Intact_vs_MidDelayWCReset` (positive): verifies 50-tu silent retention at 0 -8 gaps.

Pre-Registered Deterministic Invariant Audit (`SG4`, 20/20 fresh seeds):
  - `ext_minus8_steps == 0` across ALL four buckets (ITI / Pre / Re / FR = 0 / 0 / 0 / 0) and ALL arms
  - `match_retries == 0` across ALL arms
  - `max_refrac_inh_during_ep == 0.0`, `max_onset_pulse_during_ep == 0.0`, `max_gate_during_encode_ep == 0.0`
  - `ep_grad_rel_err_active_vs_frozen == 0.0` (refrac + onset + wc + bc + e_ctx simultaneously active vs frozen)
  - `e2e |dC| <= 1e-6`, `Hermiticity <= 1e-12`, `0` phase teleports, `0` hidden rail hits.

Strict guardrails:
  - Strictly 1 single-threaded CPU worker (`OMP/OPENBLAS/MKL/NUMBA_NUM_THREADS=1`).
  - Zero bare `assert` statements (`_require` raising RuntimeError).
  - Records `python_optimize_flag`, `runtime_import_trace`, and `prereg_lock_sha256` in every output.
  - Locks ALL code files including `generate_report.py` in `PREREG_LOCK.json` strictly BEFORE `--suite fresh`.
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
    "studies/d413_self_gated_ode_credit_context/.numba_cache"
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

from seq_organism_v2_5 import (
    AMP_MAX,
    DT,
    LIT_THRESHOLD,
    SeqConfigV25,
    SeqOrganismV25,
    _require,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    make_cues_and_actions,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
FRESH_SEEDS = list(range(361, 381))  # n = 20 fresh seeds, strictly disjoint from all 75 prior W_seq seeds (101-360)
OUT_DIR = Path(
    "/Users/parzival/workspace/foundation-frontier/experiments/lm_core/organism/"
    "studies/d413_self_gated_ode_credit_context"
)
FRONTIER_ROOT = Path("/Users/parzival/workspace/foundation-frontier")
MOUTH_COH_THRESH = 0.68
POST_GATE_BRANCH_WINDOW_SAMPLES = 225  # 4.5 tu at power_every=2 (0.02 tu/sample)
N_DELAYED_EPISODES = 24  # 12 P + 12 Q balanced delayed-outcome episodes
POST_BRANCH_DELAY_TU = 45.0  # > ~33 tu FHN quench time so fast registers are erased before t_outcome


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
            "ci95_low": 0.0, "ci95_high": 0.0, "median": 0.0, "q25": 0.0, "q75": 0.0,
            "min": 0.0, "max": 0.0,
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
        "q25": round(float(np.percentile(arr, 25)), 6),
        "q75": round(float(np.percentile(arr, 75)), 6),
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
        "median_diff": st["median"],
        "q25_diff": st["q25"],
        "q75_diff": st["q75"],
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
    other_act: int,
    post_gate_samples: int = POST_GATE_BRANCH_WINDOW_SAMPLES,
) -> dict:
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

    reg_exact = (rseq == [mA, tgt_reg])
    mouth_exact = (mseq == [2, tgt_act])
    dwell_exact = (dm == [2, tgt_act])
    joint_exact = reg_exact and mouth_exact and dwell_exact

    # Observable spoken branch action (environment observes ONLY spoken mouth output!)
    spoken_branch = -1
    if len(mseq) >= 2 and mseq[0] == 2 and mseq[1] in (tgt_act, other_act):
        spoken_branch = mseq[1]
    elif len(mseq) >= 1 and mseq[-1] in (tgt_act, other_act):
        spoken_branch = mseq[-1]

    exited_to_bc = (len(rseq) >= 2 and rseq[0] == mA and rseq[1] in (tgt_reg, other_reg))
    correct_first_exit = (
        exited_to_bc and rseq[1] == tgt_reg and len(dm) >= 2 and dm[0] == 2 and dm[1] == tgt_act
    )
    return {
        "joint_exact": bool(joint_exact),
        "reg_exact": bool(reg_exact),
        "mouth_exact": bool(mouth_exact),
        "exited_to_bc": bool(exited_to_bc),
        "correct_first_exit": bool(correct_first_exit),
        "spoken_branch": int(spoken_branch),
    }


def _sg1_cfg(onset_mode: int, refrac_mode: int = 6) -> SeqConfigV25:
    return SeqConfigV25(
        refrac_mode=refrac_mode,
        onset_mode=onset_mode,
        wc_mode=0,
        bc_mode=0,
        precue_gap_suppressed=False,
        rerace_gap_suppressed=False,
        freeroll_suppressed=False,
        allow_rerace_match_retry=False,
    )


def _sg23_cfg(elig_mode: int) -> SeqConfigV25:
    return SeqConfigV25(
        refrac_mode=6,
        onset_mode=1,
        wc_mode=1,
        bc_mode=1,
        elig_mode=elig_mode,
        elig_tau=38.0,
        elig_kappa=1.0,
        elig_ungated_kappa=1.0 / 38.0,
        elig_lr=1.85,
        elig_w_decay=0.01,
        precue_gap_suppressed=False,
        rerace_gap_suppressed=False,
        freeroll_suppressed=False,
        allow_rerace_match_retry=False,
        ctx_baseline=0.0,
        ctx_min=0.45,
        ctx_max=1.55,
    )


# =================================================================================================
# SG1 + SG4: ZERO-(-8)-GAP SENSORY-ONSET FAST REFRACTORY PULSE (T2 A4c RESCUE + T4 80-tu FREE-ROLL)
# =================================================================================================
def eval_sg1_t2(seed: int, onset_mode: int, run_twin_and_ep_audit: bool) -> dict:
    cfg = _sg1_cfg(onset_mode=onset_mode, refrac_mode=6)
    cues2, actions2 = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
    org2 = SeqOrganismV25(actions2, seed=seed, cfg=cfg)
    org2_z = SeqOrganismV25(actions2, seed=seed, cfg=cfg) if run_twin_and_ep_audit else None

    max_gate_t2 = 0.0
    iti_lits2, iti_lastlits2 = [], []
    for _ in range(16):
        info = org2.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
        if org2_z is not None:
            org2_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
        iti_lits2.append(info["lit_frac"])
        iti_lastlits2.append(info["last_lit_tu"])
        for idx in range(4):
            r = org2.present_cue(
                cues2[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                target_action=idx, run_ep=True, continuous_clock=True,
            )
            if org2_z is not None:
                org2_z.present_cue(
                    cues2[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )
            max_gate_t2 = max(max_gate_t2, r["max_gate_during_encode_ep"])

    e2e_dC = float(np.max(np.abs(org2.body.C - org2_z.body.C))) if org2_z is not None else -1.0
    herm_err = float(np.max(np.abs(org2.body.C - np.conj(org2.body.C.T))))

    ep_rel_err = -1.0
    ep_max_abs_err = -1.0
    if run_twin_and_ep_audit:
        cl_a, cl_f = org2.clone(), org2.clone()
        reg3 = int(np.argmax(cl_a.register_powers()))
        mask = np.ones(cfg.width, dtype=bool)
        ga, _, _, _ = cl_a.ep_measure(
            cues2[3], mask, actions2[3], reg3,
            refrac_freeze_override=False, onset_freeze_override=False, wc_freeze_override=False,
            rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000),
        )
        gf, _, _, _ = cl_f.ep_measure(
            cues2[3], mask, actions2[3], reg3,
            refrac_freeze_override=True, onset_freeze_override=True, wc_freeze_override=True,
            rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000),
        )
        ep_rel_err = float(np.linalg.norm(ga - gf) / (np.linalg.norm(gf) + 1e-12))
        ep_max_abs_err = float(np.max(np.abs(ga - gf)))

    # Unbiased home probe on separate clone (uses precue_gap_suppressed=True only in isolated phase-set home probe?
    # NO: keep zero -8 steps everywhere! Onset pulse handles clean cue isolation on its own!)
    cl_p = org2.clone()
    cl_p.cfg = SeqConfigV25(
        accept_bar=cfg.accept_bar, onset_mode=1, refrac_mode=0, wc_mode=0, bc_mode=0,
        precue_gap_suppressed=False, rerace_gap_suppressed=False, freeroll_suppressed=False,
    )
    prng, ppm = np.random.default_rng(seed + 80000), np.random.default_rng(seed + 180000)
    homes = [
        cl_p.present_cue(
            cues2[i], learn_keys=False, learn_seq=False, learn_ctx=False,
            run_ep=False, continuous_clock=False, rng=prng, pm_rng=ppm,
        )["winner"]
        for i in range(4)
    ]
    distinct = (len(set(homes)) == 4)
    d_to_a = float(np.linalg.norm(org2.W_seq_c[homes[0], :, homes[3], :]))

    cl_e = org2.clone()
    erng, pmr = np.random.default_rng(seed + 85000), np.random.default_rng(seed + 185000)
    j12_list, jpg75_list, roll_r, rail_h = [], [], [], 0
    for _ in range(10):
        o = cl_e.free_roll(
            cues2[0], cue_steps=180, roll_steps=1600, seq_scale=cfg.seq_scale, ctx_gain=0.0,
            mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
            clear_state=False, continuous_clock=True, rng=erng, pm_rng=pmr,
        )
        sc12 = score_t2_horizon(o, homes, [0, 1, 2, 3], max_samples=601)
        fgs = o["first_gate_open_sample"]
        sc_pg = score_t2_horizon(o, homes, [0, 1, 2, 3], max_samples=(fgs + 375) if fgs >= 0 else 376)
        j12_list.append(sc12["joint_exact"])
        jpg75_list.append(sc_pg["joint_exact"])
        roll_r.append(o["roll_max_refrac_inh"])
        rail_h += o["post_release_rail_hits_hidden"]

    return {
        "onset_mode": int(onset_mode),
        "homes": homes,
        "distinct_homes": bool(distinct),
        "ext_clamp_steps_iti": int(cl_e.clamp_stats["ext_clamp_steps_iti"]),
        "ext_clamp_steps_precue": int(cl_e.clamp_stats["ext_clamp_steps_precue"]),
        "ext_clamp_steps_rerace": int(cl_e.clamp_stats["ext_clamp_steps_rerace"]),
        "ext_clamp_steps_freeroll": int(cl_e.clamp_stats["ext_clamp_steps_freeroll"]),
        "ext_minus8_total": int(cl_e.total_ext_minus8_steps()),
        "ext_filing_suppress_steps": int(org2.clamp_stats["ext_filing_suppress_steps"]),
        "match_retries": int(org2.carving_stats["rerace_match_retry_count"]),
        "phase_teleports_total": int(cl_e.carving_stats["phase_teleports"]),
        "max_gate_during_encode_ep": float(max_gate_t2),
        "max_refrac_inh_during_ep": float(org2.carving_stats["max_refrac_inh_during_ep"]),
        "max_onset_pulse_during_ep": float(org2.carving_stats["max_onset_pulse_during_ep"]),
        "max_onset_pulse_during_race": float(org2.carving_stats["max_onset_pulse_during_race"]),
        "max_refrac_inh_during_roll": float(max(roll_r)),
        "ep_grad_rel_err_active_vs_frozen": ep_rel_err,
        "ep_grad_max_abs_err_active_vs_frozen": ep_max_abs_err,
        "e2e_C_max_diff_vs_zero": e2e_dC,
        "hermiticity_error": herm_err,
        "mean_iti_lit_frac": float(np.mean(iti_lits2)),
        "mean_iti_last_lit_tu": float(np.mean(iti_lastlits2)),
        "cross_ep_D_to_A_norm": d_to_a,
        "joint_exact_12tu": float(np.mean(j12_list)),
        "joint_exact_post_gate_7_5tu": float(np.mean(jpg75_list)),
        "rail_hits_hidden": int(rail_h),
    }


def eval_sg1_t4(seed: int, refrac_mode: int, run_twin_and_ep_audit: bool) -> dict:
    cfg = _sg1_cfg(onset_mode=1, refrac_mode=refrac_mode)
    cues4, actions4 = make_cues_and_actions(seed + 700, n_cues=3, n_actions=3, width=cfg.width)
    org4 = SeqOrganismV25(actions4, seed=seed, cfg=cfg)
    org4_z = SeqOrganismV25(actions4, seed=seed, cfg=cfg) if run_twin_and_ep_audit else None

    max_gate_t4 = 0.0
    for ep in range(18):
        org4.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
        if org4_z is not None:
            org4_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
        st = ep % 3
        for idx in [(st + k) % 3 for k in range(4)]:
            r = org4.present_cue(
                cues4[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                target_action=idx, run_ep=True, continuous_clock=True,
            )
            if org4_z is not None:
                org4_z.present_cue(
                    cues4[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )
            max_gate_t4 = max(max_gate_t4, r["max_gate_during_encode_ep"])

    e2e_dC = float(np.max(np.abs(org4.body.C - org4_z.body.C))) if org4_z is not None else -1.0
    herm_err = float(np.max(np.abs(org4.body.C - np.conj(org4.body.C.T))))

    ep_rel_err = -1.0
    if run_twin_and_ep_audit:
        cl_a, cl_f = org4.clone(), org4.clone()
        reg0 = int(np.argmax(cl_a.register_powers()))
        mask = np.ones(cfg.width, dtype=bool)
        ga, _, _, _ = cl_a.ep_measure(
            cues4[0], mask, actions4[0], reg0,
            refrac_freeze_override=False, onset_freeze_override=False, wc_freeze_override=False,
            rng=np.random.default_rng(seed + 77200), pm_rng=np.random.default_rng(seed + 177200),
        )
        gf, _, _, _ = cl_f.ep_measure(
            cues4[0], mask, actions4[0], reg0,
            refrac_freeze_override=True, onset_freeze_override=True, wc_freeze_override=True,
            rng=np.random.default_rng(seed + 77200), pm_rng=np.random.default_rng(seed + 177200),
        )
        ep_rel_err = float(np.linalg.norm(ga - gf) / (np.linalg.norm(gf) + 1e-12))

    cl_p4 = org4.clone()
    cl_p4.cfg = SeqConfigV25(
        accept_bar=cfg.accept_bar, onset_mode=1, refrac_mode=0, wc_mode=0, bc_mode=0,
        precue_gap_suppressed=False, rerace_gap_suppressed=False, freeroll_suppressed=False,
    )
    prng4, ppm4 = np.random.default_rng(seed + 98000), np.random.default_rng(seed + 198000)
    homes4 = [
        cl_p4.present_cue(
            cues4[i], learn_keys=False, learn_seq=False, learn_ctx=False,
            run_ep=False, continuous_clock=False, rng=prng4, pm_rng=ppm4,
        )["winner"]
        for i in range(3)
    ]
    distinct4 = (len(set(homes4)) == 3)

    cl_e4 = org4.clone()
    erng4, pmr4 = np.random.default_rng(seed + 99500), np.random.default_rng(seed + 199500)
    ll80, rh80, mh80, ri80, rail_h4 = [], [], [], [], 0
    for _ in range(5):
        ol = cl_e4.free_roll(
            cues4[0], cue_steps=180, roll_steps=8000, seq_scale=cfg.seq_scale, ctx_gain=0.0,
            mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
            clear_state=False, continuous_clock=True, rng=erng4, pm_rng=pmr4,
        )
        ll80.append(ol["last_lit_tu"])
        rh80.append(count_cyclic_prefix_hops(ol["sequence"], homes4))
        mh80.append(count_cyclic_prefix_hops(ol["mouth_sequence"], [0, 1, 2]))
        ri80.append(ol["roll_max_refrac_inh"])
        rail_h4 += ol["post_release_rail_hits_hidden"]

    return {
        "refrac_mode": int(refrac_mode),
        "homes": homes4,
        "distinct_homes": bool(distinct4),
        "ext_clamp_steps_iti": int(cl_e4.clamp_stats["ext_clamp_steps_iti"]),
        "ext_clamp_steps_precue": int(cl_e4.clamp_stats["ext_clamp_steps_precue"]),
        "ext_clamp_steps_rerace": int(cl_e4.clamp_stats["ext_clamp_steps_rerace"]),
        "ext_clamp_steps_freeroll": int(cl_e4.clamp_stats["ext_clamp_steps_freeroll"]),
        "ext_minus8_total": int(cl_e4.total_ext_minus8_steps()),
        "ext_filing_suppress_steps": int(org4.clamp_stats["ext_filing_suppress_steps"]),
        "match_retries": int(org4.carving_stats["rerace_match_retry_count"]),
        "phase_teleports_total": int(cl_e4.carving_stats["phase_teleports"]),
        "max_gate_during_encode_ep": float(max_gate_t4),
        "max_refrac_inh_during_ep": float(org4.carving_stats["max_refrac_inh_during_ep"]),
        "max_onset_pulse_during_ep": float(org4.carving_stats["max_onset_pulse_during_ep"]),
        "ep_grad_rel_err_active_vs_frozen": ep_rel_err,
        "e2e_C_max_diff_vs_zero": e2e_dC,
        "hermiticity_error": herm_err,
        "t4_80tu_last_lit_tu": float(np.mean(ll80)),
        "t4_80tu_ge_60tu_rate": float(np.mean([x >= 60.0 for x in ll80])),
        "t4_80tu_coherent_reg_hops": float(np.mean(rh80)),
        "t4_80tu_coherent_mouth_hops": float(np.mean(mh80)),
        "t4_80tu_max_refrac_inh": float(max(ri80)),
        "rail_hits_hidden": int(rail_h4),
    }


# =================================================================================================
# SG2 + SG3 + SG4: UNIFIED SELF-GATED CONTINUOUS ODE DELAYED CREDIT & WORKING-CONTEXT LATCH
# =================================================================================================
def eval_sg23_seed(seed: int) -> dict:
    cfg_base = _sg23_cfg(elig_mode=1)
    # 7 cues/actions: 0=P, 1=Q, 2=A, 3=B, 4=C, 5=X1, 6=X2
    cues, actions = make_cues_and_actions(seed + 500, n_cues=7, n_actions=7, width=cfg_base.width)
    base_org = SeqOrganismV25(actions, seed=seed, cfg=cfg_base)
    base_org_z = SeqOrganismV25(actions, seed=seed, cfg=cfg_base)
    ord_rng = np.random.default_rng(seed + 90500)

    max_gate_p1 = 0.0
    iti_wc_after = []

    # Phase 1a: Familiarize P(0), Q(1), X1(5), X2(6) (4 episodes each, zero ctx learning)
    for _ in range(4):
        for c_idx in (0, 1, 5, 6):
            base_org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
            base_org_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
            r = base_org.present_cue(
                cues[c_idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                target_action=c_idx, run_ep=True, continuous_clock=True,
            )
            base_org_z.present_cue(
                cues[c_idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                target_action=c_idx, run_ep=True, continuous_clock=True,
            )
            max_gate_p1 = max(max_gate_p1, r["max_gate_during_encode_ep"])

    # Phase 1b: Symmetric transitions A->B and A->C (14 alternating blocks, learn_ctx=False -> W_ctx == 0.0!)
    for _ in range(14):
        pairs = [(2, 3), (2, 4)]
        if ord_rng.random() < 0.5:
            pairs = pairs[::-1]
        for pair in pairs:
            info = base_org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
            base_org_z.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
            iti_wc_after.append(info["max_wc_after"])
            for idx in pair:
                r = base_org.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )
                base_org_z.present_cue(
                    cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )
                max_gate_p1 = max(max_gate_p1, r["max_gate_during_encode_ep"])

    _require(float(np.max(np.abs(base_org.W_ctx))) == 0.0, "W_ctx must be identically 0.0 after Phase 1!")
    e2e_dC = float(np.max(np.abs(base_org.body.C - base_org_z.body.C)))
    herm_err = float(np.max(np.abs(base_org.body.C - np.conj(base_org.body.C.T))))

    # SG4 exact EP gradient isolation check: refrac + onset + wc + bc + e_ctx ALL active vs ALL frozen
    cl_a, cl_f = base_org.clone(), base_org.clone()
    reg_ep = int(np.argmax(cl_a.register_powers()))
    mask = np.ones(cfg_base.width, dtype=bool)
    ga, _, _, _ = cl_a.ep_measure(
        cues[3], mask, actions[3], reg_ep,
        refrac_freeze_override=False, onset_freeze_override=False, wc_freeze_override=False,
        rng=np.random.default_rng(seed + 77100), pm_rng=np.random.default_rng(seed + 177100),
    )
    gf, _, _, _ = cl_f.ep_measure(
        cues[3], mask, actions[3], reg_ep,
        refrac_freeze_override=True, onset_freeze_override=True, wc_freeze_override=True,
        rng=np.random.default_rng(seed + 77100), pm_rng=np.random.default_rng(seed + 177100),
    )
    ep_rel_err = float(np.linalg.norm(ga - gf) / (np.linalg.norm(gf) + 1e-12))
    ep_max_abs_err = float(np.max(np.abs(ga - gf)))

    # Unbiased home probe on separate clone
    cl_p = base_org.clone()
    cl_p.cfg = SeqConfigV25(
        accept_bar=cfg_base.accept_bar, onset_mode=1, refrac_mode=0, wc_mode=0, bc_mode=0,
        precue_gap_suppressed=False, rerace_gap_suppressed=False, freeroll_suppressed=False,
    )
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

    # Balanced deterministic Phase-2 episode schedule (24 episodes = 12 P + 12 Q)
    ep_rng = np.random.default_rng(seed + 92000)
    ep_contexts = [0, 1] * (N_DELAYED_EPISODES // 2)
    ep_rng.shuffle(ep_contexts)
    shuf_contexts = list(ep_contexts)
    ep_rng.shuffle(shuf_contexts)
    post_dists = [int(ep_rng.choice([3, 4])) for _ in range(N_DELAYED_EPISODES)]

    def _train_delayed_arm(elig_mode: int, shuffled: bool = False) -> tuple[SeqOrganismV25, dict]:
        org = base_org.clone()
        org.cfg = _sg23_cfg(elig_mode=elig_mode)
        trng = np.random.default_rng(seed + 93000)
        tpm = np.random.default_rng(seed + 193000)
        upd_norms, g_self_rolls, g_self_dists, out_fast_pows, rewards_seen = [], [], [], [], []
        rail_h_tr = 0
        for ep_i, ci in enumerate(ep_contexts):
            tgt_reg, other_reg = (mB, mC) if ci == 0 else (mC, mB)
            tgt_act, other_act = (3, 4) if ci == 0 else (4, 3)
            o = org.delayed_context_branch_episode(
                cues[ci], cues[2],
                distractor_cues=[cues[5], cues[6]],
                pre_distractor_tu=1.5,
                post_distractor_tu=25.0,
                between_distractors_tu=2.0,
                roll_steps=900,
                post_branch_distractor=cues[post_dists[ep_i]],
                post_branch_pre_dist_tu=1.5,
                post_branch_delay_tu=POST_BRANCH_DELAY_TU,
                elig_active=True,
                ablate_wc_mid_delay=False,
                rng=trng,
                pm_rng=tpm,
            )
            sc = score_branch_post_gate(o, mA, tgt_reg, other_reg, tgt_act, other_act)
            spoken = sc["spoken_branch"]
            if not shuffled:
                rew = +1.0 if spoken == tgt_act else (-1.0 if spoken == other_act else 0.0)
            else:
                sh_tgt = 3 if shuf_contexts[ep_i] == 0 else 4
                sh_oth = 4 if shuf_contexts[ep_i] == 0 else 3
                rew = +1.0 if spoken == sh_tgt else (-1.0 if spoken == sh_oth else 0.0)
            un = org.apply_delayed_reward_local(rew)
            upd_norms.append(un)
            g_self_rolls.append(o["roll_g_self_int"])
            g_self_dists.append(o["post_dist_g_self_int"])
            out_fast_pows.append(o["max_fast_power_at_outcome"])
            rewards_seen.append(rew)
            rail_h_tr += o["rail_hits_hidden"]

        w_sep = 0.5 * (
            (org.W_ctx[mB, mP] - org.W_ctx[mC, mP]) + (org.W_ctx[mC, mQ] - org.W_ctx[mB, mQ])
        )
        return org, {
            "mean_upd_norm": float(np.mean(upd_norms)),
            "mean_g_self_roll": float(np.mean(g_self_rolls)),
            "mean_g_self_dist": float(np.mean(g_self_dists)),
            "mean_fast_pow_at_outcome": float(np.mean(out_fast_pows)),
            "max_fast_pow_at_outcome": float(max(out_fast_pows)),
            "mean_reward_train": float(np.mean(rewards_seen)),
            "W_ctx_B_P": float(org.W_ctx[mB, mP]),
            "W_ctx_C_P": float(org.W_ctx[mC, mP]),
            "W_ctx_C_Q": float(org.W_ctx[mC, mQ]),
            "W_ctx_B_Q": float(org.W_ctx[mB, mQ]),
            "W_ctx_sep": float(w_sep),
            "ext_minus8_total": int(org.total_ext_minus8_steps()),
            "phase_teleports": int(org.carving_stats["phase_teleports"]),
            "rail_hits_hidden": int(rail_h_tr),
        }

    def _eval_heldout(
        org: SeqOrganismV25,
        *,
        distractors: list[np.ndarray],
        pre_tu: float,
        post_tu: float,
        betw_tu: float,
        n_per_branch: int,
        ablate: bool,
        rng_offset: int,
    ) -> dict:
        cl = org.clone()
        erng = np.random.default_rng(seed + rng_offset)
        epm = np.random.default_rng(seed + 100000 + rng_offset)
        joints, exits, corr_exits, dist_ok = [], [], [], []
        wc_commit_vals, wc_release_vals = [], []
        probe_g_max, roll_r_max, rail_h = 0.0, 0.0, 0
        for _ in range(n_per_branch):
            for ci, tgt_reg, other_reg, tgt_act, other_act in [(0, mB, mC, 3, 4), (1, mC, mB, 4, 3)]:
                o = cl.delayed_context_branch_episode(
                    cues[ci], cues[2],
                    distractor_cues=distractors,
                    pre_distractor_tu=pre_tu,
                    post_distractor_tu=post_tu,
                    between_distractors_tu=betw_tu,
                    roll_steps=900,
                    post_branch_distractor=None,
                    post_branch_delay_tu=0.0,
                    elig_active=False,
                    ablate_wc_mid_delay=ablate,
                    rng=erng,
                    pm_rng=epm,
                )
                sc = score_branch_post_gate(o, mA, tgt_reg, other_reg, tgt_act, other_act)
                joints.append(sc["joint_exact"])
                exits.append(sc["exited_to_bc"])
                if sc["exited_to_bc"]:
                    corr_exits.append(sc["correct_first_exit"])
                if len(distractors) == 2:
                    dist_ok.append(o["distractor_winners"] == [mX1, mX2])
                wc_commit_vals.append(float(o["wc_after_commit"][homes[ci]]))
                wc_release_vals.append(float(o["wc_at_release"][homes[ci]]))
                probe_g_max = max(probe_g_max, o["probe_max_gate"])
                roll_r_max = max(roll_r_max, o["roll_max_refrac_inh"])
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
            "max_probe_gate": float(probe_g_max),
            "max_roll_refrac_inh": float(roll_r_max),
            "ext_minus8_total": int(cl.total_ext_minus8_steps()),
            "teleports_total": int(cl.carving_stats["phase_teleports"]),
            "rail_hits_hidden": int(rail_h),
        }

    # Baseline pre-learning eval (12 trials: 6 P + 6 Q)
    ev_base = _eval_heldout(
        base_org, distractors=[cues[5], cues[6]], pre_tu=1.5, post_tu=25.0, betw_tu=2.0,
        n_per_branch=6, ablate=False, rng_offset=95000,
    )

    # Train 4 delayed-outcome credit arms from exact same Phase-1 base_org clone
    org_sg, tr_sg = _train_delayed_arm(elig_mode=1, shuffled=False)
    org_no, tr_no = _train_delayed_arm(elig_mode=0, shuffled=False)
    org_sh, tr_sh = _train_delayed_arm(elig_mode=1, shuffled=True)
    org_ug, tr_ug = _train_delayed_arm(elig_mode=2, shuffled=False)

    # Held-out Distractor (X1, X2) + 25-tu obs-OFF evaluation (12 trials/arm = 6 P + 6 Q, matched RNG streams)
    ev_sg = _eval_heldout(
        org_sg, distractors=[cues[5], cues[6]], pre_tu=1.5, post_tu=25.0, betw_tu=2.0,
        n_per_branch=6, ablate=False, rng_offset=95000,
    )
    ev_sg_abl = _eval_heldout(
        org_sg, distractors=[cues[5], cues[6]], pre_tu=1.5, post_tu=25.0, betw_tu=2.0,
        n_per_branch=6, ablate=True, rng_offset=95000,
    )
    ev_no = _eval_heldout(
        org_no, distractors=[cues[5], cues[6]], pre_tu=1.5, post_tu=25.0, betw_tu=2.0,
        n_per_branch=6, ablate=False, rng_offset=95000,
    )
    ev_sh = _eval_heldout(
        org_sh, distractors=[cues[5], cues[6]], pre_tu=1.5, post_tu=25.0, betw_tu=2.0,
        n_per_branch=6, ablate=False, rng_offset=95000,
    )
    ev_ug = _eval_heldout(
        org_ug, distractors=[cues[5], cues[6]], pre_tu=1.5, post_tu=25.0, betw_tu=2.0,
        n_per_branch=6, ablate=False, rng_offset=95000,
    )

    # Secondary Silent 50-tu obs-OFF retention & causal mid-delay ablation on SelfGated_ODE_Elig (8 trials = 4 P + 4 Q)
    ev_sg_sil50 = _eval_heldout(
        org_sg, distractors=[], pre_tu=0.0, post_tu=50.0, betw_tu=0.0,
        n_per_branch=4, ablate=False, rng_offset=95500,
    )
    ev_sg_sil50_abl = _eval_heldout(
        org_sg, distractors=[], pre_tu=0.0, post_tu=50.0, betw_tu=0.0,
        n_per_branch=4, ablate=True, rng_offset=95500,
    )

    return {
        "phase1": {
            "homes": homes,
            "distinct_homes": bool(distinct_homes),
            "ext_clamp_steps_iti": int(base_org.clamp_stats["ext_clamp_steps_iti"]),
            "ext_clamp_steps_precue": int(base_org.clamp_stats["ext_clamp_steps_precue"]),
            "ext_clamp_steps_rerace": int(base_org.clamp_stats["ext_clamp_steps_rerace"]),
            "ext_clamp_steps_freeroll": int(base_org.clamp_stats["ext_clamp_steps_freeroll"]),
            "ext_minus8_total": int(base_org.total_ext_minus8_steps()),
            "ext_filing_suppress_steps": int(base_org.clamp_stats["ext_filing_suppress_steps"]),
            "match_retries": int(base_org.carving_stats["rerace_match_retry_count"]),
            "phase_teleports": int(base_org.carving_stats["phase_teleports"]),
            "max_gate_during_encode_ep": float(max_gate_p1),
            "max_refrac_inh_during_ep": float(base_org.carving_stats["max_refrac_inh_during_ep"]),
            "max_onset_pulse_during_ep": float(base_org.carving_stats["max_onset_pulse_during_ep"]),
            "max_onset_pulse_during_race": float(base_org.carving_stats["max_onset_pulse_during_race"]),
            "ep_grad_rel_err_active_vs_frozen": ep_rel_err,
            "ep_grad_max_abs_err_active_vs_frozen": ep_max_abs_err,
            "e2e_C_max_diff_vs_zero": e2e_dC,
            "hermiticity_error": herm_err,
            "max_wc_after_iti": float(max(iti_wc_after)) if iti_wc_after else 0.0,
        },
        "PreLearning_Base": {"eval": ev_base},
        "SelfGated_ODE_Elig": {
            "train": tr_sg,
            "eval": ev_sg,
            "eval_mid_wc_reset": ev_sg_abl,
            "eval_silent50": ev_sg_sil50,
            "eval_silent50_mid_wc_reset": ev_sg_sil50_abl,
        },
        "NoElig_Passive": {"train": tr_no, "eval": ev_no},
        "ShuffledOutcome_ODE_Elig": {"train": tr_sh, "eval": ev_sh},
        "Ungated_Continuous_ODE_Elig": {"train": tr_ug, "eval": ev_ug},
    }


def run_seed_all(seed: int) -> dict:
    ts = time.time()
    sg1_off = eval_sg1_t2(seed, onset_mode=0, run_twin_and_ep_audit=False)
    sg1_on = eval_sg1_t2(seed, onset_mode=1, run_twin_and_ep_audit=True)
    sg1_t4_m6 = eval_sg1_t4(seed, refrac_mode=6, run_twin_and_ep_audit=True)
    sg1_t4_m5 = eval_sg1_t4(seed, refrac_mode=5, run_twin_and_ep_audit=False)
    sg23 = eval_sg23_seed(seed)

    rt = round(time.time() - ts, 3)
    print(
        f"  [seed {seed}] done in {rt:.1f}s | "
        f"SG1 T2 J12 OFF/ON={sg1_off['joint_exact_12tu']:.2f}/{sg1_on['joint_exact_12tu']:.2f} "
        f"DA={sg1_on['cross_ep_D_to_A_norm']:.3f} T4 M5/M6={sg1_t4_m5['t4_80tu_last_lit_tu']:.1f}/{sg1_t4_m6['t4_80tu_last_lit_tu']:.1f}tu | "
        f"SG23 Base/SG/NoE/Shuf/Abl/Ung="
        f"{sg23['PreLearning_Base']['eval']['joint_acc']:.2f}/"
        f"{sg23['SelfGated_ODE_Elig']['eval']['joint_acc']:.2f}/"
        f"{sg23['NoElig_Passive']['eval']['joint_acc']:.2f}/"
        f"{sg23['ShuffledOutcome_ODE_Elig']['eval']['joint_acc']:.2f}/"
        f"{sg23['SelfGated_ODE_Elig']['eval_mid_wc_reset']['joint_acc']:.2f}/"
        f"{sg23['Ungated_Continuous_ODE_Elig']['eval']['joint_acc']:.2f} | "
        f"ext8={sg1_on['ext_minus8_total']}+{sg23['phase1']['ext_minus8_total']} "
        f"oEP={sg1_on['max_onset_pulse_during_ep']:.1e}/{sg23['phase1']['max_onset_pulse_during_ep']:.1e}",
        flush=True,
    )
    return {
        "seed": seed,
        "seed_runtime_seconds": rt,
        "sg1": {
            "SG1_OnsetOFF_T2": sg1_off,
            "SG1_OnsetON_T2": sg1_on,
            "SG1_OnsetON_T4_M6": sg1_t4_m6,
            "SG1_OnsetON_T4_M5": sg1_t4_m5,
        },
        "sg23": sg23,
    }


# =================================================================================================
# PRE-DECLARED HOLM FAMILIES & AGGREGATION
# =================================================================================================
DECLARED_TESTS_SPEC = {
    "PRIMARY_SG1_SG3": [
        ("SG1::T2_J12::OnsetON_vs_OnsetOFF", "positive"),
        ("SG2::delayed_branch_joint::SelfGated_vs_NoElig", "positive"),
        ("SG3a::delayed_branch_joint::SelfGated_vs_ShuffledOutcome", "positive"),
        ("SG3b::delayed_branch_joint::SelfGated_Intact_vs_MidDelayWCReset", "positive"),
    ],
    "SECONDARY_ISOLATION": [
        ("S1::delayed_branch_joint::SelfGated_vs_Ungated", "positive"),
        ("S2::delayed_branch_joint::SelfGated_vs_PreLearningBase", "positive"),
        ("S3::delayed_branch_acc_given_exit::Intact_vs_MidDelayWCReset", "positive"),
        ("S4::T4_80tu_last_lit_tu::OnsetON_M6_vs_OnsetON_M5", "positive"),
        ("S5::silent50_joint::SelfGated_Intact_vs_MidDelayWCReset", "positive"),
    ],
}


def _sum_sg1_t2(rows: list[dict], arm: str) -> dict:
    sub = [r["sg1"][arm] for r in rows]
    return {
        "n_distinct_homes": sum(1 for x in sub if x["distinct_homes"]),
        "D_to_A_exact_zero_count": sum(1 for x in sub if x["cross_ep_D_to_A_norm"] == 0.0),
        "ext_minus8_iti_total": sum(x["ext_clamp_steps_iti"] for x in sub),
        "ext_minus8_precue_total": sum(x["ext_clamp_steps_precue"] for x in sub),
        "ext_minus8_rerace_total": sum(x["ext_clamp_steps_rerace"] for x in sub),
        "ext_minus8_freeroll_total": sum(x["ext_clamp_steps_freeroll"] for x in sub),
        "ext_minus8_total": sum(x["ext_minus8_total"] for x in sub),
        "mean_ext_filing_suppress_steps": round(float(np.mean([x["ext_filing_suppress_steps"] for x in sub])), 2),
        "match_retries_total": sum(x["match_retries"] for x in sub),
        "phase_teleports_total": sum(x["phase_teleports_total"] for x in sub),
        "max_gate_during_encode_ep_max": max(x["max_gate_during_encode_ep"] for x in sub),
        "max_refrac_inh_during_ep_max": max(x["max_refrac_inh_during_ep"] for x in sub),
        "max_onset_pulse_during_ep_max": max(x["max_onset_pulse_during_ep"] for x in sub),
        "max_onset_pulse_during_race_max": max(x["max_onset_pulse_during_race"] for x in sub),
        "max_ep_grad_rel_err": max(x["ep_grad_rel_err_active_vs_frozen"] for x in sub),
        "max_e2e_C_diff_vs_zero": max(x["e2e_C_max_diff_vs_zero"] for x in sub),
        "max_hermiticity_error": max(x["hermiticity_error"] for x in sub),
        "rail_hits_hidden_total": sum(x["rail_hits_hidden"] for x in sub),
        "cross_ep_D_to_A_norm": seed_stats([x["cross_ep_D_to_A_norm"] for x in sub]),
        "joint_exact_12tu": seed_stats([x["joint_exact_12tu"] for x in sub]),
        "joint_exact_post_gate_7_5tu": seed_stats([x["joint_exact_post_gate_7_5tu"] for x in sub]),
        "mean_iti_lit_frac": seed_stats([x["mean_iti_lit_frac"] for x in sub]),
        "mean_iti_last_lit_tu": seed_stats([x["mean_iti_last_lit_tu"] for x in sub]),
    }


def _sum_sg1_t4(rows: list[dict], arm: str) -> dict:
    sub = [r["sg1"][arm] for r in rows]
    return {
        "n_distinct_homes": sum(1 for x in sub if x["distinct_homes"]),
        "ext_minus8_total": sum(x["ext_minus8_total"] for x in sub),
        "mean_ext_filing_suppress_steps": round(float(np.mean([x["ext_filing_suppress_steps"] for x in sub])), 2),
        "match_retries_total": sum(x["match_retries"] for x in sub),
        "phase_teleports_total": sum(x["phase_teleports_total"] for x in sub),
        "max_gate_during_encode_ep_max": max(x["max_gate_during_encode_ep"] for x in sub),
        "max_refrac_inh_during_ep_max": max(x["max_refrac_inh_during_ep"] for x in sub),
        "max_onset_pulse_during_ep_max": max(x["max_onset_pulse_during_ep"] for x in sub),
        "max_ep_grad_rel_err": max(x["ep_grad_rel_err_active_vs_frozen"] for x in sub),
        "max_e2e_C_diff_vs_zero": max(x["e2e_C_max_diff_vs_zero"] for x in sub),
        "max_hermiticity_error": max(x["hermiticity_error"] for x in sub),
        "rail_hits_hidden_total": sum(x["rail_hits_hidden"] for x in sub),
        "t4_80tu_last_lit_tu": seed_stats([x["t4_80tu_last_lit_tu"] for x in sub]),
        "t4_80tu_ge_60tu_rate": seed_stats([x["t4_80tu_ge_60tu_rate"] for x in sub]),
        "t4_80tu_coherent_reg_hops": seed_stats([x["t4_80tu_coherent_reg_hops"] for x in sub]),
        "t4_80tu_coherent_mouth_hops": seed_stats([x["t4_80tu_coherent_mouth_hops"] for x in sub]),
        "t4_80tu_max_refrac_inh_max": max(x["t4_80tu_max_refrac_inh"] for x in sub),
    }


def _sum_eval(ev_list: list[dict]) -> dict:
    return {
        "joint_acc": seed_stats([e["joint_acc"] for e in ev_list]),
        "hub_exit_rate": seed_stats([e["hub_exit_rate"] for e in ev_list]),
        "acc_given_exit": seed_stats([e["acc_given_exit"] for e in ev_list]),
        "distractor_capture_rate": seed_stats([e["distractor_capture_rate"] for e in ev_list]),
        "mean_wc_after_commit": seed_stats([e["mean_wc_after_commit"] for e in ev_list]),
        "mean_wc_at_release": seed_stats([e["mean_wc_at_release"] for e in ev_list]),
        "max_probe_gate_max": max(e["max_probe_gate"] for e in ev_list),
        "ext_minus8_total": sum(e["ext_minus8_total"] for e in ev_list),
        "teleports_total": sum(e["teleports_total"] for e in ev_list),
        "rail_hits_hidden_total": sum(e["rail_hits_hidden"] for e in ev_list),
    }


def _sum_train(tr_list: list[dict]) -> dict:
    return {
        "mean_upd_norm": seed_stats([t["mean_upd_norm"] for t in tr_list]),
        "mean_g_self_roll": seed_stats([t["mean_g_self_roll"] for t in tr_list]),
        "mean_g_self_dist": seed_stats([t["mean_g_self_dist"] for t in tr_list]),
        "mean_fast_pow_at_outcome": seed_stats([t["mean_fast_pow_at_outcome"] for t in tr_list]),
        "max_fast_pow_at_outcome_max": max(t["max_fast_pow_at_outcome"] for t in tr_list),
        "W_ctx_sep": seed_stats([t["W_ctx_sep"] for t in tr_list]),
        "ext_minus8_total": sum(t["ext_minus8_total"] for t in tr_list),
        "teleports_total": sum(t["phase_teleports"] for t in tr_list),
        "rail_hits_hidden_total": sum(t["rail_hits_hidden"] for t in tr_list),
    }


def aggregate_suite(suite_name: str, per_seed_records: list[dict], runtime_seconds: float) -> dict:
    rows = sorted(per_seed_records, key=lambda r: r["seed"])
    seeds = [r["seed"] for r in rows]

    sg1_sum = {
        "SG1_OnsetOFF_T2": _sum_sg1_t2(rows, "SG1_OnsetOFF_T2"),
        "SG1_OnsetON_T2": _sum_sg1_t2(rows, "SG1_OnsetON_T2"),
        "SG1_OnsetON_T4_M6": _sum_sg1_t4(rows, "SG1_OnsetON_T4_M6"),
        "SG1_OnsetON_T4_M5": _sum_sg1_t4(rows, "SG1_OnsetON_T4_M5"),
    }

    p1s = [r["sg23"]["phase1"] for r in rows]
    sg23_sum = {
        "phase1": {
            "n_distinct_homes": sum(1 for x in p1s if x["distinct_homes"]),
            "ext_minus8_iti_total": sum(x["ext_clamp_steps_iti"] for x in p1s),
            "ext_minus8_precue_total": sum(x["ext_clamp_steps_precue"] for x in p1s),
            "ext_minus8_rerace_total": sum(x["ext_clamp_steps_rerace"] for x in p1s),
            "ext_minus8_freeroll_total": sum(x["ext_clamp_steps_freeroll"] for x in p1s),
            "ext_minus8_total": sum(x["ext_minus8_total"] for x in p1s),
            "mean_ext_filing_suppress_steps": round(float(np.mean([x["ext_filing_suppress_steps"] for x in p1s])), 2),
            "match_retries_total": sum(x["match_retries"] for x in p1s),
            "phase_teleports_total": sum(x["phase_teleports"] for x in p1s),
            "max_gate_during_encode_ep_max": max(x["max_gate_during_encode_ep"] for x in p1s),
            "max_refrac_inh_during_ep_max": max(x["max_refrac_inh_during_ep"] for x in p1s),
            "max_onset_pulse_during_ep_max": max(x["max_onset_pulse_during_ep"] for x in p1s),
            "max_onset_pulse_during_race_max": max(x["max_onset_pulse_during_race"] for x in p1s),
            "max_ep_grad_rel_err": max(x["ep_grad_rel_err_active_vs_frozen"] for x in p1s),
            "max_e2e_C_diff_vs_zero": max(x["e2e_C_max_diff_vs_zero"] for x in p1s),
            "max_hermiticity_error": max(x["hermiticity_error"] for x in p1s),
            "max_wc_after_iti_max": max(x["max_wc_after_iti"] for x in p1s),
        },
        "PreLearning_Base": {"eval": _sum_eval([r["sg23"]["PreLearning_Base"]["eval"] for r in rows])},
        "SelfGated_ODE_Elig": {
            "train": _sum_train([r["sg23"]["SelfGated_ODE_Elig"]["train"] for r in rows]),
            "eval": _sum_eval([r["sg23"]["SelfGated_ODE_Elig"]["eval"] for r in rows]),
            "eval_mid_wc_reset": _sum_eval([r["sg23"]["SelfGated_ODE_Elig"]["eval_mid_wc_reset"] for r in rows]),
            "eval_silent50": _sum_eval([r["sg23"]["SelfGated_ODE_Elig"]["eval_silent50"] for r in rows]),
            "eval_silent50_mid_wc_reset": _sum_eval([r["sg23"]["SelfGated_ODE_Elig"]["eval_silent50_mid_wc_reset"] for r in rows]),
        },
        "NoElig_Passive": {
            "train": _sum_train([r["sg23"]["NoElig_Passive"]["train"] for r in rows]),
            "eval": _sum_eval([r["sg23"]["NoElig_Passive"]["eval"] for r in rows]),
        },
        "ShuffledOutcome_ODE_Elig": {
            "train": _sum_train([r["sg23"]["ShuffledOutcome_ODE_Elig"]["train"] for r in rows]),
            "eval": _sum_eval([r["sg23"]["ShuffledOutcome_ODE_Elig"]["eval"] for r in rows]),
        },
        "Ungated_Continuous_ODE_Elig": {
            "train": _sum_train([r["sg23"]["Ungated_Continuous_ODE_Elig"]["train"] for r in rows]),
            "eval": _sum_eval([r["sg23"]["Ungated_Continuous_ODE_Elig"]["eval"] for r in rows]),
        },
    }

    paired = {
        # Primary family (m = 4)
        "SG1::T2_J12::OnsetON_vs_OnsetOFF": paired_seed_test(
            [r["sg1"]["SG1_OnsetON_T2"]["joint_exact_12tu"] for r in rows],
            [r["sg1"]["SG1_OnsetOFF_T2"]["joint_exact_12tu"] for r in rows],
            "positive",
        ),
        "SG2::delayed_branch_joint::SelfGated_vs_NoElig": paired_seed_test(
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["NoElig_Passive"]["eval"]["joint_acc"] for r in rows],
            "positive",
        ),
        "SG3a::delayed_branch_joint::SelfGated_vs_ShuffledOutcome": paired_seed_test(
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["ShuffledOutcome_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            "positive",
        ),
        "SG3b::delayed_branch_joint::SelfGated_Intact_vs_MidDelayWCReset": paired_seed_test(
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["SelfGated_ODE_Elig"]["eval_mid_wc_reset"]["joint_acc"] for r in rows],
            "positive",
        ),
        # Secondary isolating family (m = 5)
        "S1::delayed_branch_joint::SelfGated_vs_Ungated": paired_seed_test(
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["Ungated_Continuous_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            "positive",
        ),
        "S2::delayed_branch_joint::SelfGated_vs_PreLearningBase": paired_seed_test(
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["joint_acc"] for r in rows],
            [r["sg23"]["PreLearning_Base"]["eval"]["joint_acc"] for r in rows],
            "positive",
        ),
        "S3::delayed_branch_acc_given_exit::Intact_vs_MidDelayWCReset": paired_seed_test(
            [r["sg23"]["SelfGated_ODE_Elig"]["eval"]["acc_given_exit"] for r in rows],
            [r["sg23"]["SelfGated_ODE_Elig"]["eval_mid_wc_reset"]["acc_given_exit"] for r in rows],
            "positive",
        ),
        "S4::T4_80tu_last_lit_tu::OnsetON_M6_vs_OnsetON_M5": paired_seed_test(
            [r["sg1"]["SG1_OnsetON_T4_M6"]["t4_80tu_last_lit_tu"] for r in rows],
            [r["sg1"]["SG1_OnsetON_T4_M5"]["t4_80tu_last_lit_tu"] for r in rows],
            "positive",
        ),
        "S5::silent50_joint::SelfGated_Intact_vs_MidDelayWCReset": paired_seed_test(
            [r["sg23"]["SelfGated_ODE_Elig"]["eval_silent50"]["joint_acc"] for r in rows],
            [r["sg23"]["SelfGated_ODE_Elig"]["eval_silent50_mid_wc_reset"]["joint_acc"] for r in rows],
            "positive",
        ),
    }

    families = {}
    for fam_name, spec_list in DECLARED_TESTS_SPEC.items():
        members = [name for name, _ in spec_list]
        families[fam_name] = {
            "n_tests": len(members),
            "members": members,
            "holm_wilcoxon_primary": holm_bonferroni({k: paired[k]["exact_wilcoxon_p_two_sided"] for k in members}),
            "holm_sign_secondary": holm_bonferroni({k: paired[k]["exact_sign_p_two_sided"] for k in members}),
        }

    # SG4 deterministic invariants across ALL arms and ALL 20 seeds
    total_ext8 = (
        sg1_sum["SG1_OnsetOFF_T2"]["ext_minus8_total"]
        + sg1_sum["SG1_OnsetON_T2"]["ext_minus8_total"]
        + sg1_sum["SG1_OnsetON_T4_M6"]["ext_minus8_total"]
        + sg1_sum["SG1_OnsetON_T4_M5"]["ext_minus8_total"]
        + sg23_sum["phase1"]["ext_minus8_total"]
        + sg23_sum["PreLearning_Base"]["eval"]["ext_minus8_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["train"]["ext_minus8_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval"]["ext_minus8_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval_mid_wc_reset"]["ext_minus8_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval_silent50"]["ext_minus8_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval_silent50_mid_wc_reset"]["ext_minus8_total"]
        + sg23_sum["NoElig_Passive"]["train"]["ext_minus8_total"]
        + sg23_sum["NoElig_Passive"]["eval"]["ext_minus8_total"]
        + sg23_sum["ShuffledOutcome_ODE_Elig"]["train"]["ext_minus8_total"]
        + sg23_sum["ShuffledOutcome_ODE_Elig"]["eval"]["ext_minus8_total"]
        + sg23_sum["Ungated_Continuous_ODE_Elig"]["train"]["ext_minus8_total"]
        + sg23_sum["Ungated_Continuous_ODE_Elig"]["eval"]["ext_minus8_total"]
    )
    total_retries = (
        sg1_sum["SG1_OnsetOFF_T2"]["match_retries_total"]
        + sg1_sum["SG1_OnsetON_T2"]["match_retries_total"]
        + sg1_sum["SG1_OnsetON_T4_M6"]["match_retries_total"]
        + sg1_sum["SG1_OnsetON_T4_M5"]["match_retries_total"]
        + sg23_sum["phase1"]["match_retries_total"]
    )
    total_teleports = (
        sg1_sum["SG1_OnsetOFF_T2"]["phase_teleports_total"]
        + sg1_sum["SG1_OnsetON_T2"]["phase_teleports_total"]
        + sg1_sum["SG1_OnsetON_T4_M6"]["phase_teleports_total"]
        + sg1_sum["SG1_OnsetON_T4_M5"]["phase_teleports_total"]
        + sg23_sum["phase1"]["phase_teleports_total"]
        + sg23_sum["PreLearning_Base"]["eval"]["teleports_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["train"]["teleports_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval"]["teleports_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval_mid_wc_reset"]["teleports_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval_silent50"]["teleports_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval_silent50_mid_wc_reset"]["teleports_total"]
        + sg23_sum["NoElig_Passive"]["train"]["teleports_total"]
        + sg23_sum["NoElig_Passive"]["eval"]["teleports_total"]
        + sg23_sum["ShuffledOutcome_ODE_Elig"]["train"]["teleports_total"]
        + sg23_sum["ShuffledOutcome_ODE_Elig"]["eval"]["teleports_total"]
        + sg23_sum["Ungated_Continuous_ODE_Elig"]["train"]["teleports_total"]
        + sg23_sum["Ungated_Continuous_ODE_Elig"]["eval"]["teleports_total"]
    )
    total_rail_hits = (
        sg1_sum["SG1_OnsetOFF_T2"]["rail_hits_hidden_total"]
        + sg1_sum["SG1_OnsetON_T2"]["rail_hits_hidden_total"]
        + sg1_sum["SG1_OnsetON_T4_M6"]["rail_hits_hidden_total"]
        + sg1_sum["SG1_OnsetON_T4_M5"]["rail_hits_hidden_total"]
        + sg23_sum["PreLearning_Base"]["eval"]["rail_hits_hidden_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["train"]["rail_hits_hidden_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval"]["rail_hits_hidden_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval_mid_wc_reset"]["rail_hits_hidden_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval_silent50"]["rail_hits_hidden_total"]
        + sg23_sum["SelfGated_ODE_Elig"]["eval_silent50_mid_wc_reset"]["rail_hits_hidden_total"]
        + sg23_sum["NoElig_Passive"]["train"]["rail_hits_hidden_total"]
        + sg23_sum["NoElig_Passive"]["eval"]["rail_hits_hidden_total"]
        + sg23_sum["ShuffledOutcome_ODE_Elig"]["train"]["rail_hits_hidden_total"]
        + sg23_sum["ShuffledOutcome_ODE_Elig"]["eval"]["rail_hits_hidden_total"]
        + sg23_sum["Ungated_Continuous_ODE_Elig"]["train"]["rail_hits_hidden_total"]
        + sg23_sum["Ungated_Continuous_ODE_Elig"]["eval"]["rail_hits_hidden_total"]
    )

    sg4_audit = {
        "n_seeds": len(rows),
        "all_arms_ext_minus8_total": int(total_ext8),
        "all_arms_match_retries_total": int(total_retries),
        "all_arms_phase_teleports_total": int(total_teleports),
        "all_arms_rail_hits_hidden_total": int(total_rail_hits),
        "max_refrac_inh_during_ep": max(
            sg1_sum["SG1_OnsetON_T2"]["max_refrac_inh_during_ep_max"],
            sg1_sum["SG1_OnsetON_T4_M6"]["max_refrac_inh_during_ep_max"],
            sg23_sum["phase1"]["max_refrac_inh_during_ep_max"],
        ),
        "max_onset_pulse_during_ep": max(
            sg1_sum["SG1_OnsetON_T2"]["max_onset_pulse_during_ep_max"],
            sg1_sum["SG1_OnsetON_T4_M6"]["max_onset_pulse_during_ep_max"],
            sg23_sum["phase1"]["max_onset_pulse_during_ep_max"],
        ),
        "max_gate_during_encode_ep": max(
            sg1_sum["SG1_OnsetON_T2"]["max_gate_during_encode_ep_max"],
            sg1_sum["SG1_OnsetON_T4_M6"]["max_gate_during_encode_ep_max"],
            sg23_sum["phase1"]["max_gate_during_encode_ep_max"],
        ),
        "max_ep_grad_rel_err": max(
            sg1_sum["SG1_OnsetON_T2"]["max_ep_grad_rel_err"],
            sg1_sum["SG1_OnsetON_T4_M6"]["max_ep_grad_rel_err"],
            sg23_sum["phase1"]["max_ep_grad_rel_err"],
        ),
        "max_e2e_C_diff_vs_zero": max(
            sg1_sum["SG1_OnsetON_T2"]["max_e2e_C_diff_vs_zero"],
            sg1_sum["SG1_OnsetON_T4_M6"]["max_e2e_C_diff_vs_zero"],
            sg23_sum["phase1"]["max_e2e_C_diff_vs_zero"],
        ),
        "max_hermiticity_error": max(
            sg1_sum["SG1_OnsetON_T2"]["max_hermiticity_error"],
            sg1_sum["SG1_OnsetON_T4_M6"]["max_hermiticity_error"],
            sg23_sum["phase1"]["max_hermiticity_error"],
        ),
    }
    sg4_audit["all_invariants_pass"] = bool(
        sg4_audit["all_arms_ext_minus8_total"] == 0
        and sg4_audit["all_arms_match_retries_total"] == 0
        and sg4_audit["all_arms_phase_teleports_total"] == 0
        and sg4_audit["all_arms_rail_hits_hidden_total"] == 0
        and sg4_audit["max_refrac_inh_during_ep"] == 0.0
        and sg4_audit["max_onset_pulse_during_ep"] == 0.0
        and sg4_audit["max_gate_during_encode_ep"] == 0.0
        and sg4_audit["max_ep_grad_rel_err"] == 0.0
        and sg4_audit["max_e2e_C_diff_vs_zero"] <= 1e-6
        and sg4_audit["max_hermiticity_error"] <= 1e-12
    )

    return {
        "suite_name": suite_name,
        "seeds": seeds,
        "n_seeds": len(seeds),
        "runtime_seconds": round(runtime_seconds, 3),
        "sg1_summary": sg1_sum,
        "sg23_summary": sg23_sum,
        "sg4_invariants": sg4_audit,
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
        if "lm_core" in s or "d413_self_gated_ode_credit_context" in s:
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
    head = subprocess.run(
        ["git", "-C", str(FRONTIER_ROOT), "rev-parse", "HEAD"],
        capture_output=True, text=True,
    ).stdout.strip()
    st_core = subprocess.run(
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
        if d.is_dir() and d.name != "d413_self_gated_ode_credit_context"
        and any(k in d.name for k in ("wseq", "directed_seq", "d394", "d399", "d405", "d410"))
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
        "n_prior_wseq_seeds": len(used),
        "overlap_with_361_380": overlap,
    }


def get_frozen_code_hashes() -> dict[str, str]:
    files = ["seq_organism_v2_5.py", "run_d413.py", "generate_report.py"]
    hashes = {}
    for fname in files:
        p = OUT_DIR / fname
        _require(p.exists(), f"Missing required code file for lock: {p}")
        hashes[fname] = sha256_file(p)
    return hashes


def write_prereg_lock(code_hashes: dict[str, str]) -> Path:
    lock_path = OUT_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), "PREREG_LOCK.json already exists! Refusing to overwrite.")
    fresh_present = sorted(p.name for p in OUT_DIR.glob("results_fresh*.json"))
    _require(len(fresh_present) == 0, f"Fresh files already present at lock time: {fresh_present}")
    p1 = scan_prior_wseq_seeds()
    _require(len(p1["overlap_with_361_380"]) == 0, f"Seed overlap detected: {p1['overlap_with_361_380']}")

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
        "study_id": "d413_self_gated_ode_credit_context",
        "version": "stage1b_wseq_v2_5",
        "locked_at_utc": utc_now_iso(),
        "fresh_files_present_at_lock": fresh_present,
        "dev_seeds": DEV_SEEDS,
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "n_delayed_episodes": N_DELAYED_EPISODES,
        "post_branch_delay_tu": POST_BRANCH_DELAY_TU,
        "primary_test": "exact_two_sided_wilcoxon_signed_rank_dp_zero_diffs_dropped",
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
        "sg4_deterministic_invariant_gates": {
            "ext_minus8_steps_all_buckets": "== 0 (ITI/Pre/Re/FR = 0/0/0/0) across all arms & 20/20 seeds",
            "match_retries": "== 0 across all arms & 20/20 seeds",
            "max_refrac_inh_during_ep": "== 0.0 on 20/20 seeds",
            "max_onset_pulse_during_ep": "== 0.0 on 20/20 seeds",
            "max_gate_during_encode_ep": "== 0.0 on 20/20 seeds",
            "ep_grad_rel_err_active_vs_frozen": "== 0.0 on 20/20 seeds (refrac+onset+wc+bc+e_ctx active vs frozen)",
            "max_e2e_C_diff_vs_zero_live_iti": "<= 1e-6 on 20/20 seeds",
            "max_hermiticity_error": "<= 1e-12 on 20/20 seeds",
            "phase_teleports_total": "== 0 across all continuous-clock arms & 20/20 seeds",
            "hidden_rail_hits": "== 0 across all arms & 20/20 seeds",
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

    cfg_ref = SeqConfigV25()
    _require(cfg_ref.bell_hold is False, "bell_hold MUST be False everywhere in v2.5!")
    _require(cfg_ref.precue_gap_suppressed is False, "precue_gap_suppressed MUST be False in v2.5!")
    _require(cfg_ref.rerace_gap_suppressed is False, "rerace_gap_suppressed MUST be False in v2.5!")
    _require(cfg_ref.freeroll_suppressed is False, "freeroll_suppressed MUST be False in v2.5!")
    _require(cfg_ref.allow_rerace_match_retry is False, "allow_rerace_match_retry MUST be False in v2.5!")

    code_hashes = get_frozen_code_hashes()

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
            "version": "d413_self_gated_ode_credit_context_v2_5",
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
        "version": "d413_self_gated_ode_credit_context_v2_5",
        "suite": args.suite,
        "python_optimize_flag": int(sys.flags.optimize),
        "code_sha256": code_hashes,
        "prereg_lock_sha256": lock_sha,
        "started_at_utc": started_utc,
        "finished_at_utc": finished_utc,
        "mouth_coherence_thresh": MOUTH_COH_THRESH,
        "amp_max_rail": AMP_MAX,
        "post_gate_branch_window_tu": round(POST_GATE_BRANCH_WINDOW_SAMPLES * 2 * DT, 3),
        "n_delayed_episodes": N_DELAYED_EPISODES,
        "post_branch_delay_tu": POST_BRANCH_DELAY_TU,
        "config_sg1_on": _sg1_cfg(1, 6).__dict__,
        "config_sg1_off": _sg1_cfg(0, 6).__dict__,
        "config_sg23_selfgated": _sg23_cfg(1).__dict__,
        "config_sg23_noelig": _sg23_cfg(0).__dict__,
        "config_sg23_ungated": _sg23_cfg(2).__dict__,
        "runtime_import_trace": collect_runtime_import_trace(),
        "readonly_repo_git_status": check_repo_git_status(),
        "results": agg,
    }
    out_path = OUT_DIR / f"results_{args.suite}.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n")
    print(f"DONE {args.suite} in {rt:.1f}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
