"""
Wave 4 Track 4D (v2.3 / d405_wseq_autonomous_clock) Frozen Preregistered Evaluation Runner
==========================================================================================

Solves the two continuous-time seams left open by d399 (`DESIGN 11.369`):
  - Family A1 (C2b -23 pp continuous-clock deficit diagnosis & v_perp = r * omega recovery):
      C0_40tu_scaffold, C2b_200tu_d399_unscaled, C2b_200tu_scaled_N64,
      C2c_200tu_vperp_mu25, C2d_200tu_vperp_mu9_N178 (T2, 16 ep, 10 rollouts/seed).
  - Family A2 (Intrinsic sensory-arousal FHN UP/DOWN global homeostat on unforced 55-tu ITIs):
      C3b_unforced_200tu, C4_d399_trough_200tu, C5_sa_fhn_200tu,
      C5_sa_fhn_liveITI_200tu (live seq_scale=26 in ITI!), C5_sa_fhn_260tu_invariance.
      Includes exact e2e dC vs W=0 twin AND exact EP gradient error (active vs frozen during EP).
  - Family A3 (Generalization to T3 branching [accept_bar=0.65] & T4 cyclic):
      C0_40tu_scaffold, C3b_unforced_200tu, C5_sa_fhn_liveITI_200tu on T3 & T4,
      plus T4 40-tu autonomous persistence horizon measurement.
  - Family A4 (Removal of ALL external -8 clamps stress test & honest failure boundary):
      A4a_noITI_noFR (T2/T3/T4: zero -8 in ITI & free_roll, zero extra retries),
      A4b_zero_ext8_with_retry (T2: literal 0/0/0/0 ext -8 clamps, exposing -10 retry rescue),
      A4c_zero_ext8_no_retry (T2: disabling -10 retry rescue -> honest lateral-inhibition failure boundary).

Strict Preregistration Guard:
  When `--suite fresh` is invoked, REFUSES to run unless `PREREG_LOCK.json` exists in OUT_DIR
  and its recorded SHA-256 digests match current `seq_organism_v2_3.py` and `run_v2_3.py`
  byte-for-byte. Embeds `prereg_lock_sha256`, `started_at_utc`, and `finished_at_utc` in every
  shard and merged JSON.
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
os.environ["NUMBA_CACHE_DIR"] = "/Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock/.numba_cache"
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

from seq_organism_v2_3 import (
    AMP_MAX,
    LIT_THRESHOLD,
    SeqConfigV23,
    SeqOrganismV23,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    make_cues_and_actions,
)

DEV_SEEDS = [101, 102, 103, 104, 105]
FRESH_SEEDS = list(range(321, 341))  # n = 20 brand-new fresh seeds (disjoint from 101-105, 201-210, 301-320)
OUT_DIR = Path("/Users/parzival/workspace/foundation-scratch/wseq_autonomous_clock")
MOUTH_COH_THRESH = 0.68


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
    """Exact two-sided Wilcoxon signed-rank p-value via exact DP over doubled average ranks (Pratt=False)."""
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
    rseq, rdwells, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02)
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    re = (rseq == target_homes)
    me = (mseq == target_actions)
    dme = (dm == target_actions)
    return {
        "reg_exact": re,
        "reg_prefix4": (len(rseq) >= 4 and rseq[:4] == target_homes),
        "mouth_exact": me,
        "dwell_mouth_exact": dme,
        "joint_exact": (re and me and dme),
    }


def _sa_fhn_kwargs(**overrides) -> dict:
    kw = dict(
        accept_bar=0.65,
        fix_rerace_match_retry=True,
        pm_mu=25.0,
        pm_units=64,
        pm_half_cycle_steps=10000,
        pm_gate_thresh=0.16,
        pm_gate_width=0.14,
        refrac_mode=5,
        refrac_charge=0.04,
        refrac_decay=0.0,
        refrac_strength=6.0,
        refrac_thresh=0.58,
        refrac_off_thresh=0.15,
        refrac_tau_v=0.05,
        refrac_arousal_gain=4.0,
    )
    kw.update(overrides)
    return kw


# =================================================================================================
# SHARED T2, T3, T4 RUNNERS FOR ANY CONDITION SPEC
# =================================================================================================
def eval_t2_arm(
    seed: int,
    cfg: SeqConfigV23,
    *,
    iti_mode: str,
    cclock: bool,
    clr_fr: bool,
    iti_seq_scale: float = 0.0,
    enc_lo: float = 0.05,
    enc_hi: float = 0.18,
    n_rollouts: int = 10,
    measure_ep_homeo_err: bool = False,
) -> dict:
    cues, actions = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
    targets = [0, 1, 2, 3]
    org = SeqOrganismV23(actions, seed=seed, cfg=cfg)
    org_z = SeqOrganismV23(actions, seed=seed, cfg=cfg)

    max_gate_train = 0.0
    iti_lit_fracs = []
    quench_tus = []
    for _ in range(16):
        if iti_mode == "analytic":
            org.run_iti()
            org_z.run_iti()
        else:
            sup = (iti_mode == "cont_sup")
            info = org.run_iti_continuous(
                iti_tu=55.0, suppressed=sup, wait_encode_window=True,
                encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=iti_seq_scale,
            )
            org_z.run_iti_continuous(
                iti_tu=55.0, suppressed=sup, wait_encode_window=True,
                encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=0.0,
            )
            iti_lit_fracs.append(info["lit_frac"])
            if info["quench_tu"] >= 0.0:
                quench_tus.append(info["quench_tu"])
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
    herm_err = float(np.max(np.abs(org.body.C - np.conj(org.body.C.T))))
    teleports_train = int(org.carving_stats["phase_teleports"])
    clamps_train = dict(org.clamp_stats)

    # Exact EP gradient error: homeostasis active vs frozen during EP window right after cue 3
    ep_grad_rel_err = 0.0
    ep_grad_max_abs_err = 0.0
    if measure_ep_homeo_err:
        mask = np.ones(cfg.width, dtype=bool)
        cl_act = org.clone()
        cl_frz = org.clone()
        reg3 = int(np.argmax(cl_act.register_powers()))
        g_act, _, _ = cl_act.ep_measure(
            cues[3], mask, actions[3], reg3, refrac_freeze_override=False,
            rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000),
        )
        g_frz, _, _ = cl_frz.ep_measure(
            cues[3], mask, actions[3], reg3, refrac_freeze_override=True,
            rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000),
        )
        ep_grad_rel_err = float(np.linalg.norm(g_act - g_frz) / (np.linalg.norm(g_frz) + 1e-12))
        ep_grad_max_abs_err = float(np.max(np.abs(g_act - g_frz)))

    # Unbiased home probe on separate clone with clean suppressed gap
    cl_p = org.clone()
    cl_p.cfg = SeqConfigV23(accept_bar=cfg.accept_bar)
    prng = np.random.default_rng(seed + 80000)
    ppm = np.random.default_rng(seed + 180000)
    homes = [
        cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
        for i in range(4)
    ]
    distinct_homes = (len(set(homes)) == 4)
    W = org.W_seq_c
    fwd_mean = float(np.mean([np.linalg.norm(W[b, :, a, :]) for a, b in zip(homes[:-1], homes[1:])]))
    rev_mean = float(np.mean([np.linalg.norm(W[a, :, b, :]) for a, b in zip(homes[:-1], homes[1:])]))
    d_to_a = float(np.linalg.norm(W[homes[0], :, homes[3], :]))

    # Free-roll evaluation on exact clone
    cl_e = org.clone()
    erng = np.random.default_rng(seed + 85000)
    pmr = np.random.default_rng(seed + 185000)
    j75, j12, jpg75, r12, rp4_12, m12 = [], [], [], [], [], []
    cue_gs, open_tus, crossings, gated_pks, rail_h, roll_r_inhs = [], [], [], [], 0, []
    for _ in range(n_rollouts):
        o = cl_e.free_roll(
            cues[0], cue_steps=180, roll_steps=1600, seq_scale=cfg.seq_scale, ctx_gain=0.0,
            mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
            clear_state=clr_fr, continuous_clock=cclock, rng=erng, pm_rng=pmr,
        )
        sc75 = score_t2_horizon(o, homes, targets, max_samples=376)
        sc12 = score_t2_horizon(o, homes, targets, max_samples=601)
        fgs = o["first_gate_open_sample"]
        pg_samples = (fgs + 375) if fgs >= 0 else 376
        sc_pg = score_t2_horizon(o, homes, targets, max_samples=pg_samples)

        j75.append(sc75["joint_exact"])
        j12.append(sc12["joint_exact"])
        jpg75.append(sc_pg["joint_exact"])
        r12.append(sc12["reg_exact"])
        rp4_12.append(sc12["reg_prefix4"])
        m12.append(sc12["mouth_exact"])
        cue_gs.append(o["cue_max_gate"])
        if o["first_gate_open_tu"] >= 0.0:
            open_tus.append(o["first_gate_open_tu"])
        crossings.append(o["gate_crossings"])
        gated_pks.append(o["gated_peak_unit_amp"])
        rail_h += o["post_release_rail_hits_hidden"]
        roll_r_inhs.append(o["roll_max_refrac_inh"])

    return {
        "homes": homes,
        "distinct_homes": distinct_homes,
        "phase_teleports_train": teleports_train,
        "phase_teleports_total": int(cl_e.carving_stats["phase_teleports"]),
        "max_gate_during_encode_ep": float(max_gate_train),
        "e2e_C_max_diff_vs_zero": e2e_dC,
        "hermiticity_error": herm_err,
        "max_refrac_inh_during_ep": float(org.carving_stats["max_refrac_inh_during_ep"]),
        "max_refrac_inh_during_roll": float(max(roll_r_inhs)) if roll_r_inhs else 0.0,
        "ep_grad_rel_err_active_vs_frozen": ep_grad_rel_err,
        "ep_grad_max_abs_err_active_vs_frozen": ep_grad_max_abs_err,
        "mean_iti_lit_frac": float(np.mean(iti_lit_fracs)) if iti_lit_fracs else 0.0,
        "mean_quench_tu": float(np.mean(quench_tus)) if quench_tus else -1.0,
        "fwd_mean": fwd_mean,
        "rev_mean": rev_mean,
        "cross_ep_D_to_A_norm": d_to_a,
        "joint_exact_7_5tu": float(np.mean(j75)),
        "joint_exact_12tu": float(np.mean(j12)),
        "joint_exact_post_gate_7_5tu": float(np.mean(jpg75)),
        "reg_exact_12tu": float(np.mean(r12)),
        "reg_prefix4_12tu": float(np.mean(rp4_12)),
        "mouth_exact_12tu": float(np.mean(m12)),
        "max_cue_gate": float(max(cue_gs)),
        "mean_first_gate_open_tu": float(np.mean(open_tus)) if open_tus else -1.0,
        "sd_first_gate_open_tu": float(np.std(open_tus)) if open_tus else 0.0,
        "mean_gate_crossings": float(np.mean(crossings)) if crossings else 0.0,
        "gated_peak_unit_amp": float(max(gated_pks)) if gated_pks else 0.0,
        "rail_hits_hidden": int(rail_h),
        "carved_new_count": int(org.carving_stats["carved_new_count"]),
        "rerace_match_retry_count": int(org.carving_stats["rerace_match_retry_count"]),
        "rerace_unused_search_count": int(org.carving_stats["rerace_unused_search_count"]),
        "clamp_stats_train": clamps_train,
        "clamp_stats_total": dict(cl_e.clamp_stats),
    }


def eval_t3_arm(
    seed: int,
    cfg: SeqConfigV23,
    *,
    iti_mode: str,
    cclock: bool,
    clr_fr: bool,
    iti_seq_scale: float = 0.0,
    enc_lo: float = 0.05,
    enc_hi: float = 0.18,
    n_rollouts_per_branch: int = 10,
) -> dict:
    cues, actions = make_cues_and_actions(seed + 500, n_cues=5, n_actions=5, width=cfg.width)
    org = SeqOrganismV23(actions, seed=seed, cfg=cfg)
    org_z = SeqOrganismV23(actions, seed=seed, cfg=cfg)
    ord_rng = np.random.default_rng(seed + 90500)
    max_gate_train = 0.0
    iti_lit_fracs = []
    for _ in range(16):
        branches = [(0, 2, 3), (1, 2, 4)]
        if ord_rng.random() < 0.5:
            branches = branches[::-1]
        for br in branches:
            if iti_mode == "analytic":
                org.run_iti()
                org_z.run_iti()
            else:
                sup = (iti_mode == "cont_sup")
                info = org.run_iti_continuous(
                    iti_tu=55.0, suppressed=sup, wait_encode_window=True,
                    encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=iti_seq_scale,
                )
                org_z.run_iti_continuous(
                    iti_tu=55.0, suppressed=sup, wait_encode_window=True,
                    encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=0.0,
                )
                iti_lit_fracs.append(info["lit_frac"])
            for idx in br:
                r = org.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=True,
                    target_action=idx, run_ep=True, continuous_clock=cclock,
                )
                org_z.present_cue(
                    cues[idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=cclock,
                )
                max_gate_train = max(max_gate_train, r["max_gate_during_encode_ep"])

    e2e_dC = float(np.max(np.abs(org.body.C - org_z.body.C)))
    cl_p = org.clone()
    cl_p.cfg = SeqConfigV23(accept_bar=cfg.accept_bar)
    prng = np.random.default_rng(seed + 91000)
    ppm = np.random.default_rng(seed + 191000)
    homes = [
        cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
        for i in range(5)
    ]
    distinct_homes = (len(set(homes)) == 5)
    W = org.W_seq_c
    # Cross-episode leakage: B->Q, B->P, C->P, C->Q
    xep_leak = float(np.mean([
        np.linalg.norm(W[homes[1], :, homes[3], :]),
        np.linalg.norm(W[homes[0], :, homes[3], :]),
        np.linalg.norm(W[homes[0], :, homes[4], :]),
        np.linalg.norm(W[homes[1], :, homes[4], :]),
    ]))

    cl_e = org.clone()
    erng = np.random.default_rng(seed + 95000)
    pmr = np.random.default_rng(seed + 195000)
    mP, mQ, mA, mB, mC = homes
    jp, jq, rp, rq, mp, mq, hub_ex, hub_dw, gated_pks, rail_h = [], [], [], [], [], [], [], [], [], 0
    for _ in range(n_rollouts_per_branch):
        for br_i, (ci, th, ta) in enumerate([(0, [mP, mA, mB], [0, 2, 3]), (1, [mQ, mA, mC], [1, 2, 4])]):
            o = cl_e.free_roll(
                cues[ci], cue_steps=180, roll_steps=650, seq_scale=cfg.seq_scale, ctx_gain=cfg.ctx_gain,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                clear_state=clr_fr, continuous_clock=cclock, rng=erng, pm_rng=pmr,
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
            gated_pks.append(o["gated_peak_unit_amp"])
            rail_h += o["post_release_rail_hits_hidden"]

    return {
        "homes": homes,
        "distinct_homes": distinct_homes,
        "phase_teleports_total": int(cl_e.carving_stats["phase_teleports"]),
        "max_gate_during_encode_ep": float(max_gate_train),
        "e2e_C_max_diff_vs_zero": e2e_dC,
        "max_refrac_inh_during_ep": float(org.carving_stats["max_refrac_inh_during_ep"]),
        "mean_iti_lit_frac": float(np.mean(iti_lit_fracs)) if iti_lit_fracs else 0.0,
        "cross_ep_leak_norm": xep_leak,
        "joint_exact_both": float(0.5 * (np.mean(jp) + np.mean(jq))),
        "reg_exact_both": float(0.5 * (np.mean(rp) + np.mean(rq))),
        "mouth_exact_both": float(0.5 * (np.mean(mp) + np.mean(mq))),
        "hub_exit_correct_rate": float(np.mean(hub_ex)) if hub_ex else 0.0,
        "mean_hub_dwell_tu": float(np.mean(hub_dw)) if hub_dw else 0.0,
        "gated_peak_unit_amp": float(max(gated_pks)) if gated_pks else 0.0,
        "rail_hits_hidden": int(rail_h),
        "carved_new_count": int(org.carving_stats["carved_new_count"]),
        "rerace_match_retry_count": int(org.carving_stats["rerace_match_retry_count"]),
        "clamp_stats_total": dict(cl_e.clamp_stats),
    }


def eval_t4_arm(
    seed: int,
    cfg: SeqConfigV23,
    *,
    iti_mode: str,
    cclock: bool,
    clr_fr: bool,
    iti_seq_scale: float = 0.0,
    enc_lo: float = 0.05,
    enc_hi: float = 0.18,
    n_rollouts: int = 10,
    measure_long_horizon: bool = False,
) -> dict:
    cues, actions = make_cues_and_actions(seed + 700, n_cues=3, n_actions=3, width=cfg.width)
    targets = [0, 1, 2]
    org = SeqOrganismV23(actions, seed=seed, cfg=cfg)
    org_z = SeqOrganismV23(actions, seed=seed, cfg=cfg)
    max_gate_train = 0.0
    iti_lit_fracs = []
    for ep in range(18):
        if iti_mode == "analytic":
            org.run_iti()
            org_z.run_iti()
        else:
            sup = (iti_mode == "cont_sup")
            info = org.run_iti_continuous(
                iti_tu=55.0, suppressed=sup, wait_encode_window=True,
                encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=iti_seq_scale,
            )
            org_z.run_iti_continuous(
                iti_tu=55.0, suppressed=sup, wait_encode_window=True,
                encode_phase_lo=enc_lo, encode_phase_hi=enc_hi, seq_scale=0.0,
            )
            iti_lit_fracs.append(info["lit_frac"])
        st = ep % 3
        for idx in [(st + k) % 3 for k in range(4)]:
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
    cl_p = org.clone()
    cl_p.cfg = SeqConfigV23(accept_bar=cfg.accept_bar)
    prng = np.random.default_rng(seed + 98000)
    ppm = np.random.default_rng(seed + 198000)
    homes = [
        cl_p.present_cue(cues[i], learn_keys=False, learn_seq=False, learn_ctx=False, run_ep=False, rng=prng, pm_rng=ppm)["winner"]
        for i in range(3)
    ]
    distinct_homes = (len(set(homes)) == 3)

    cl_e = org.clone()
    erng = np.random.default_rng(seed + 99000)
    pmr = np.random.default_rng(seed + 199000)
    r_fwd, m_fwd, dm_fwd, j2r, gated_pks, rail_h = [], [], [], [], [], 0
    for _ in range(n_rollouts):
        o = cl_e.free_roll(
            cues[0], cue_steps=180, roll_steps=1650, seq_scale=cfg.seq_scale, ctx_gain=0.0,
            mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
            clear_state=clr_fr, continuous_clock=cclock, rng=erng, pm_rng=pmr,
        )
        rh = count_cyclic_prefix_hops(o["sequence"], homes)
        mh = count_cyclic_prefix_hops(o["mouth_sequence"], targets)
        dmh = count_cyclic_prefix_hops(o["dwell_spoken_actions"], targets)
        r_fwd.append(rh); m_fwd.append(mh); dm_fwd.append(dmh)
        j2r.append(rh >= 6 and mh >= 6 and dmh >= 6)
        gated_pks.append(o["gated_peak_unit_amp"])
        rail_h += o["post_release_rail_hits_hidden"]

    long_last_lit_tu = -1.0
    long_n_states = 0
    if measure_long_horizon:
        cl_l = org.clone()
        ol = cl_l.free_roll(
            cues[0], cue_steps=180, roll_steps=4000, seq_scale=cfg.seq_scale, ctx_gain=0.0,
            mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
            clear_state=clr_fr, continuous_clock=cclock,
            rng=np.random.default_rng(seed + 99500), pm_rng=np.random.default_rng(seed + 199500),
        )
        pmax = np.max(ol["power_traj"], axis=1)
        lit_idx = np.where(pmax > LIT_THRESHOLD)[0]
        long_last_lit_tu = float(lit_idx[-1] * 0.02) if len(lit_idx) else 0.0
        long_n_states = int(len(ol["sequence"]))

    return {
        "homes": homes,
        "distinct_homes": distinct_homes,
        "phase_teleports_total": int(cl_e.carving_stats["phase_teleports"]),
        "max_gate_during_encode_ep": float(max_gate_train),
        "e2e_C_max_diff_vs_zero": e2e_dC,
        "max_refrac_inh_during_ep": float(org.carving_stats["max_refrac_inh_during_ep"]),
        "mean_iti_lit_frac": float(np.mean(iti_lit_fracs)) if iti_lit_fracs else 0.0,
        "joint_ge_2rev_rate": float(np.mean(j2r)),
        "reg_ge_2rev_rate": float(np.mean([h >= 6 for h in r_fwd])),
        "mouth_ge_2rev_rate": float(np.mean([h >= 6 for h in m_fwd])),
        "mean_reg_fwd_hops": float(np.mean(r_fwd)),
        "mean_mouth_fwd_hops": float(np.mean(m_fwd)),
        "gated_peak_unit_amp": float(max(gated_pks)) if gated_pks else 0.0,
        "rail_hits_hidden": int(rail_h),
        "carved_new_count": int(org.carving_stats["carved_new_count"]),
        "rerace_match_retry_count": int(org.carving_stats["rerace_match_retry_count"]),
        "clamp_stats_total": dict(cl_e.clamp_stats),
        "t4_long_40tu_last_lit_tu": long_last_lit_tu,
        "t4_long_40tu_n_states": long_n_states,
    }


# =================================================================================================
# FULL PER-SEED EVALUATION ACROSS FAMILIES A1, A2, A3, A4
# =================================================================================================
def run_seed_all(seed: int) -> dict:
    ts = time.time()

    # Family A1: C2b continuous-clock deficit diagnosis & v_perp = r * omega recovery (T2)
    a1 = {
        "C0_40tu_scaffold": eval_t2_arm(
            seed, SeqConfigV23(accept_bar=0.65),
            iti_mode="analytic", cclock=False, clr_fr=True,
        ),
        "C2b_200tu_d399_unscaled": eval_t2_arm(
            seed, SeqConfigV23(accept_bar=0.65, pm_mu=1.0, pm_units=64, pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.03),
            iti_mode="cont_sup", cclock=True, clr_fr=False, enc_lo=0.00, enc_hi=0.12,
        ),
        "C2b_200tu_scaled_N64": eval_t2_arm(
            seed, SeqConfigV23(accept_bar=0.65, pm_mu=1.0, pm_units=64, pm_half_cycle_steps=10000, pm_gate_thresh=0.032, pm_gate_width=0.028),
            iti_mode="cont_sup", cclock=True, clr_fr=False, enc_lo=0.25, enc_hi=0.40,
        ),
        "C2c_200tu_vperp_mu25": eval_t2_arm(
            seed, SeqConfigV23(accept_bar=0.65, pm_mu=25.0, pm_units=64, pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.14),
            iti_mode="cont_sup", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18,
        ),
        "C2d_200tu_vperp_mu9_N178": eval_t2_arm(
            seed, SeqConfigV23(accept_bar=0.65, pm_mu=9.0, pm_units=178, pm_half_cycle_steps=10000, pm_gate_thresh=0.096, pm_gate_width=0.084),
            iti_mode="cont_sup", cclock=True, clr_fr=False, enc_lo=0.05, enc_hi=0.18,
        ),
    }

    # Family A2: Intrinsic sensory-arousal FHN UP/DOWN global homeostat on unforced 55-tu ITIs (T2)
    a2 = {
        "C3b_unforced_200tu": eval_t2_arm(
            seed, SeqConfigV23(accept_bar=0.65, pm_mu=25.0, pm_units=64, pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.14),
            iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=0.0, enc_lo=0.05, enc_hi=0.18,
            measure_ep_homeo_err=True,
        ),
        "C4_d399_trough_200tu": eval_t2_arm(
            seed, SeqConfigV23(accept_bar=0.65, pm_mu=25.0, pm_units=64, pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.14, pm_quiet_inh_strength=8.0, pm_quiet_phase_lo=4.20, pm_quiet_phase_hi=6.26),
            iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=0.0, enc_lo=0.05, enc_hi=0.18,
            measure_ep_homeo_err=True,
        ),
        "C5_sa_fhn_200tu": eval_t2_arm(
            seed, SeqConfigV23(**_sa_fhn_kwargs()),
            iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=0.0, enc_lo=0.05, enc_hi=0.18,
            measure_ep_homeo_err=True,
        ),
        "C5_sa_fhn_liveITI_200tu": eval_t2_arm(
            seed, SeqConfigV23(**_sa_fhn_kwargs()),
            iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0, enc_lo=0.05, enc_hi=0.18,
            measure_ep_homeo_err=True,
        ),
        "C5_sa_fhn_260tu_invariance": eval_t2_arm(
            seed, SeqConfigV23(**_sa_fhn_kwargs(pm_mu=42.25, pm_half_cycle_steps=13000, freeroll_suppressed=False)),
            iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0, enc_lo=0.05, enc_hi=0.18,
            measure_ep_homeo_err=True,
        ),
    }

    # Family A3: Generalization to T3 (branching, accept_bar=0.65) & T4 (cyclic)
    cfg_c0 = SeqConfigV23(accept_bar=0.65)
    cfg_c3b = SeqConfigV23(accept_bar=0.65, pm_mu=25.0, pm_units=64, pm_half_cycle_steps=10000, pm_gate_thresh=0.16, pm_gate_width=0.14)
    cfg_c5 = SeqConfigV23(**_sa_fhn_kwargs())
    a3 = {
        "T3_C0_40tu_scaffold": eval_t3_arm(seed, cfg_c0, iti_mode="analytic", cclock=False, clr_fr=True),
        "T3_C3b_unforced_200tu": eval_t3_arm(seed, cfg_c3b, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=0.0),
        "T3_C5_sa_fhn_liveITI_200tu": eval_t3_arm(seed, cfg_c5, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0),
        "T4_C0_40tu_scaffold": eval_t4_arm(seed, cfg_c0, iti_mode="analytic", cclock=False, clr_fr=True, measure_long_horizon=False),
        "T4_C3b_unforced_200tu": eval_t4_arm(seed, cfg_c3b, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=0.0, measure_long_horizon=False),
        "T4_C5_sa_fhn_liveITI_200tu": eval_t4_arm(seed, cfg_c5, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0, measure_long_horizon=True),
    }

    # Family A4: Removal of ALL external -8 clamps stress test (honest boundary & falsifier)
    cfg_a4a = SeqConfigV23(**_sa_fhn_kwargs(freeroll_suppressed=False))
    cfg_a4b = SeqConfigV23(**_sa_fhn_kwargs(precue_gap_suppressed=False, rerace_gap_suppressed=False, freeroll_suppressed=False, allow_rerace_match_retry=True))
    cfg_a4c = SeqConfigV23(**_sa_fhn_kwargs(precue_gap_suppressed=False, rerace_gap_suppressed=False, freeroll_suppressed=False, allow_rerace_match_retry=False))
    a4 = {
        "A4a_noITI_noFR_T2": eval_t2_arm(seed, cfg_a4a, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0, measure_ep_homeo_err=True),
        "A4a_noITI_noFR_T3": eval_t3_arm(seed, cfg_a4a, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0),
        "A4a_noITI_noFR_T4": eval_t4_arm(seed, cfg_a4a, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0),
        "A4b_zero_ext8_with_retry_T2": eval_t2_arm(seed, cfg_a4b, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0, measure_ep_homeo_err=True),
        "A4c_zero_ext8_no_retry_T2": eval_t2_arm(seed, cfg_a4c, iti_mode="cont_unforced", cclock=True, clr_fr=False, iti_seq_scale=26.0, measure_ep_homeo_err=True),
    }

    rt = round(time.time() - ts, 3)
    print(
        f"  [seed {seed}] done in {rt:.1f}s | "
        f"A1 J12 C0/C2b/C2c={a1['C0_40tu_scaffold']['joint_exact_12tu']:.2f}/"
        f"{a1['C2b_200tu_d399_unscaled']['joint_exact_12tu']:.2f}/"
        f"{a1['C2c_200tu_vperp_mu25']['joint_exact_12tu']:.2f} | "
        f"A2 DA C3b/C4/C5={a2['C3b_unforced_200tu']['cross_ep_D_to_A_norm']:.3f}/"
        f"{a2['C4_d399_trough_200tu']['cross_ep_D_to_A_norm']:.3f}/"
        f"{a2['C5_sa_fhn_liveITI_200tu']['cross_ep_D_to_A_norm']:.3f} | "
        f"A3 T3={a3['T3_C5_sa_fhn_liveITI_200tu']['joint_exact_both']:.2f} T4={a3['T4_C5_sa_fhn_liveITI_200tu']['joint_ge_2rev_rate']:.2f} | "
        f"A4 J12 a/b/c={a4['A4a_noITI_noFR_T2']['joint_exact_12tu']:.2f}/"
        f"{a4['A4b_zero_ext8_with_retry_T2']['joint_exact_12tu']:.2f}/"
        f"{a4['A4c_zero_ext8_no_retry_T2']['joint_exact_12tu']:.2f} "
        f"(retries={a4['A4a_noITI_noFR_T2']['rerace_match_retry_count']}/{a4['A4b_zero_ext8_with_retry_T2']['rerace_match_retry_count']})",
        flush=True,
    )
    return {
        "seed": seed,
        "seed_runtime_seconds": rt,
        "a1_clock": a1,
        "a2_iti": a2,
        "a3_gen": a3,
        "a4_clamps": a4,
    }


# =================================================================================================
# AGGREGATION & PRE-DECLARED HOLM FAMILIES A1-A4 (22 TESTS)
# =================================================================================================
def _summarize_t2_arm(rows: list[dict], block: str, arm: str) -> dict:
    sub = [r[block][arm] for r in rows]
    dist_sub = [x for x in sub if x["distinct_homes"]]
    metrics = (
        "e2e_C_max_diff_vs_zero", "max_gate_during_encode_ep", "max_refrac_inh_during_ep",
        "max_refrac_inh_during_roll", "ep_grad_rel_err_active_vs_frozen", "ep_grad_max_abs_err_active_vs_frozen",
        "mean_iti_lit_frac", "mean_quench_tu", "fwd_mean", "rev_mean", "cross_ep_D_to_A_norm",
        "joint_exact_7_5tu", "joint_exact_12tu", "joint_exact_post_gate_7_5tu",
        "reg_exact_12tu", "reg_prefix4_12tu", "mouth_exact_12tu",
        "max_cue_gate", "mean_first_gate_open_tu", "sd_first_gate_open_tu", "mean_gate_crossings",
        "rerace_match_retry_count", "carved_new_count",
    )
    out = {
        "n_distinct_homes": len(dist_sub),
        "phase_teleports_train_total": sum(x["phase_teleports_train"] for x in sub),
        "phase_teleports_total": sum(x["phase_teleports_total"] for x in sub),
        "max_e2e_C_diff_vs_zero": max(x["e2e_C_max_diff_vs_zero"] for x in sub),
        "max_hermiticity_error": max(x["hermiticity_error"] for x in sub),
        "max_refrac_inh_during_ep_max": max(x["max_refrac_inh_during_ep"] for x in sub),
        "max_ep_grad_rel_err": max(x["ep_grad_rel_err_active_vs_frozen"] for x in sub),
        "gated_peak_unit_amp_max": max(x["gated_peak_unit_amp"] for x in sub),
        "rail_hits_hidden_total": sum(x["rail_hits_hidden"] for x in sub),
        "ext_clamp_steps_iti_mean": round(float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_iti"] for x in sub])), 2),
        "ext_clamp_steps_precue_mean": round(float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_precue"] for x in sub])), 2),
        "ext_clamp_steps_rerace_mean": round(float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_rerace"] for x in sub])), 2),
        "ext_clamp_steps_freeroll_mean": round(float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_freeroll"] for x in sub])), 2),
        "ext_filing_suppress_steps_mean": round(float(np.mean([x["clamp_stats_total"]["ext_filing_suppress_steps"] for x in sub])), 2),
        **{m: seed_stats([x[m] for x in sub]) for m in metrics},
    }
    return out


def _summarize_t3_arm(rows: list[dict], block: str, arm: str) -> dict:
    sub = [r[block][arm] for r in rows]
    metrics = (
        "e2e_C_max_diff_vs_zero", "max_gate_during_encode_ep", "max_refrac_inh_during_ep",
        "mean_iti_lit_frac", "cross_ep_leak_norm", "joint_exact_both", "reg_exact_both",
        "mouth_exact_both", "hub_exit_correct_rate", "mean_hub_dwell_tu",
        "rerace_match_retry_count", "carved_new_count",
    )
    return {
        "n_distinct_homes": sum(1 for x in sub if x["distinct_homes"]),
        "phase_teleports_total": sum(x["phase_teleports_total"] for x in sub),
        "max_e2e_C_diff_vs_zero": max(x["e2e_C_max_diff_vs_zero"] for x in sub),
        "gated_peak_unit_amp_max": max(x["gated_peak_unit_amp"] for x in sub),
        "rail_hits_hidden_total": sum(x["rail_hits_hidden"] for x in sub),
        "ext_clamp_steps_iti_mean": round(float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_iti"] for x in sub])), 2),
        "ext_clamp_steps_freeroll_mean": round(float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_freeroll"] for x in sub])), 2),
        **{m: seed_stats([x[m] for x in sub]) for m in metrics},
    }


def _summarize_t4_arm(rows: list[dict], block: str, arm: str) -> dict:
    sub = [r[block][arm] for r in rows]
    metrics = (
        "e2e_C_max_diff_vs_zero", "max_gate_during_encode_ep", "max_refrac_inh_during_ep",
        "mean_iti_lit_frac", "joint_ge_2rev_rate", "reg_ge_2rev_rate", "mouth_ge_2rev_rate",
        "mean_reg_fwd_hops", "mean_mouth_fwd_hops", "t4_long_40tu_last_lit_tu", "t4_long_40tu_n_states",
        "rerace_match_retry_count", "carved_new_count",
    )
    return {
        "n_distinct_homes": sum(1 for x in sub if x["distinct_homes"]),
        "phase_teleports_total": sum(x["phase_teleports_total"] for x in sub),
        "max_e2e_C_diff_vs_zero": max(x["e2e_C_max_diff_vs_zero"] for x in sub),
        "gated_peak_unit_amp_max": max(x["gated_peak_unit_amp"] for x in sub),
        "rail_hits_hidden_total": sum(x["rail_hits_hidden"] for x in sub),
        "ext_clamp_steps_iti_mean": round(float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_iti"] for x in sub])), 2),
        "ext_clamp_steps_freeroll_mean": round(float(np.mean([x["clamp_stats_total"]["ext_clamp_steps_freeroll"] for x in sub])), 2),
        **{m: seed_stats([x[m] for x in sub]) for m in metrics},
    }


def aggregate_suite(suite_name: str, per_seed_records: list[dict], runtime_seconds: float) -> dict:
    rows = sorted(per_seed_records, key=lambda r: r["seed"])
    seeds = [r["seed"] for r in rows]

    a1_arms = ["C0_40tu_scaffold", "C2b_200tu_d399_unscaled", "C2b_200tu_scaled_N64", "C2c_200tu_vperp_mu25", "C2d_200tu_vperp_mu9_N178"]
    a2_arms = ["C3b_unforced_200tu", "C4_d399_trough_200tu", "C5_sa_fhn_200tu", "C5_sa_fhn_liveITI_200tu", "C5_sa_fhn_260tu_invariance"]
    a3_t3_arms = ["T3_C0_40tu_scaffold", "T3_C3b_unforced_200tu", "T3_C5_sa_fhn_liveITI_200tu"]
    a3_t4_arms = ["T4_C0_40tu_scaffold", "T4_C3b_unforced_200tu", "T4_C5_sa_fhn_liveITI_200tu"]

    a1_sum = {arm: _summarize_t2_arm(rows, "a1_clock", arm) for arm in a1_arms}
    a2_sum = {arm: _summarize_t2_arm(rows, "a2_iti", arm) for arm in a2_arms}
    a3_sum = {
        **{arm: _summarize_t3_arm(rows, "a3_gen", arm) for arm in a3_t3_arms},
        **{arm: _summarize_t4_arm(rows, "a3_gen", arm) for arm in a3_t4_arms},
    }
    a4_sum = {
        "A4a_noITI_noFR_T2": _summarize_t2_arm(rows, "a4_clamps", "A4a_noITI_noFR_T2"),
        "A4a_noITI_noFR_T3": _summarize_t3_arm(rows, "a4_clamps", "A4a_noITI_noFR_T3"),
        "A4a_noITI_noFR_T4": _summarize_t4_arm(rows, "a4_clamps", "A4a_noITI_noFR_T4"),
        "A4b_zero_ext8_with_retry_T2": _summarize_t2_arm(rows, "a4_clamps", "A4b_zero_ext8_with_retry_T2"),
        "A4c_zero_ext8_no_retry_T2": _summarize_t2_arm(rows, "a4_clamps", "A4c_zero_ext8_no_retry_T2"),
    }

    # Pre-declared 22 paired tests across 4 Holm families (A1, A2, A3, A4)
    paired = {}

    # Family A1: C2b continuous-clock diagnosis & v_perp = r * omega recovery (6 tests)
    paired["A1_clock::T2_J12::C2c_vperp_vs_C2b_unscaled"] = paired_seed_test(
        [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_12tu"] for r in rows],
        [r["a1_clock"]["C2b_200tu_d399_unscaled"]["joint_exact_12tu"] for r in rows],
    )
    paired["A1_clock::T2_Jpg7_5::C2c_vperp_vs_C2b_unscaled"] = paired_seed_test(
        [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_post_gate_7_5tu"] for r in rows],
        [r["a1_clock"]["C2b_200tu_d399_unscaled"]["joint_exact_post_gate_7_5tu"] for r in rows],
    )
    paired["A1_clock::T2_J7_5::C2c_vperp_vs_C2b_scaled_N64"] = paired_seed_test(
        [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_7_5tu"] for r in rows],
        [r["a1_clock"]["C2b_200tu_scaled_N64"]["joint_exact_7_5tu"] for r in rows],
    )
    paired["A1_clock::T2_J12::C2c_vperp_vs_C0"] = paired_seed_test(
        [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_12tu"] for r in rows],
        [r["a1_clock"]["C0_40tu_scaffold"]["joint_exact_12tu"] for r in rows],
    )
    paired["A1_clock::T2_Jpg7_5::C2c_vperp_vs_C0"] = paired_seed_test(
        [r["a1_clock"]["C2c_200tu_vperp_mu25"]["joint_exact_post_gate_7_5tu"] for r in rows],
        [r["a1_clock"]["C0_40tu_scaffold"]["joint_exact_post_gate_7_5tu"] for r in rows],
    )
    paired["A1_clock::T2_J12::C2d_mu9N178_vs_C2b_unscaled"] = paired_seed_test(
        [r["a1_clock"]["C2d_200tu_vperp_mu9_N178"]["joint_exact_12tu"] for r in rows],
        [r["a1_clock"]["C2b_200tu_d399_unscaled"]["joint_exact_12tu"] for r in rows],
    )

    # Family A2: Intrinsic sensory-arousal FHN UP/DOWN ITI clearing vs C3b & C4 (6 tests)
    paired["A2_iti::D_to_A::C5_sa_fhn_vs_C3b_unforced"] = paired_seed_test(
        [r["a2_iti"]["C5_sa_fhn_200tu"]["cross_ep_D_to_A_norm"] for r in rows],
        [r["a2_iti"]["C3b_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in rows],
    )
    paired["A2_iti::iti_lit_frac::C5_sa_fhn_vs_C3b_unforced"] = paired_seed_test(
        [r["a2_iti"]["C5_sa_fhn_200tu"]["mean_iti_lit_frac"] for r in rows],
        [r["a2_iti"]["C3b_unforced_200tu"]["mean_iti_lit_frac"] for r in rows],
    )
    paired["A2_iti::T2_J12::C5_sa_fhn_vs_C3b_unforced"] = paired_seed_test(
        [r["a2_iti"]["C5_sa_fhn_200tu"]["joint_exact_12tu"] for r in rows],
        [r["a2_iti"]["C3b_unforced_200tu"]["joint_exact_12tu"] for r in rows],
    )
    paired["A2_iti::T2_Jpg7_5::C5_sa_fhn_vs_C3b_unforced"] = paired_seed_test(
        [r["a2_iti"]["C5_sa_fhn_200tu"]["joint_exact_post_gate_7_5tu"] for r in rows],
        [r["a2_iti"]["C3b_unforced_200tu"]["joint_exact_post_gate_7_5tu"] for r in rows],
    )
    paired["A2_iti::T2_J12::C5_sa_fhn_vs_C4_trough"] = paired_seed_test(
        [r["a2_iti"]["C5_sa_fhn_200tu"]["joint_exact_12tu"] for r in rows],
        [r["a2_iti"]["C4_d399_trough_200tu"]["joint_exact_12tu"] for r in rows],
    )
    paired["A2_iti::D_to_A::C5_liveITI_vs_C3b_unforced"] = paired_seed_test(
        [r["a2_iti"]["C5_sa_fhn_liveITI_200tu"]["cross_ep_D_to_A_norm"] for r in rows],
        [r["a2_iti"]["C3b_unforced_200tu"]["cross_ep_D_to_A_norm"] for r in rows],
    )

    # Family A3: Generalization to T3 branching & T4 cyclic (5 tests)
    paired["A3_gen::T3_xEp_leak::C5_liveITI_vs_C3b_unforced"] = paired_seed_test(
        [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["cross_ep_leak_norm"] for r in rows],
        [r["a3_gen"]["T3_C3b_unforced_200tu"]["cross_ep_leak_norm"] for r in rows],
    )
    paired["A3_gen::T3_joint::C5_liveITI_vs_C3b_unforced"] = paired_seed_test(
        [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["joint_exact_both"] for r in rows],
        [r["a3_gen"]["T3_C3b_unforced_200tu"]["joint_exact_both"] for r in rows],
    )
    paired["A3_gen::T3_joint::C5_liveITI_vs_C0"] = paired_seed_test(
        [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["joint_exact_both"] for r in rows],
        [r["a3_gen"]["T3_C0_40tu_scaffold"]["joint_exact_both"] for r in rows],
    )
    paired["A3_gen::T3_hub_dwell::C5_liveITI_vs_C0"] = paired_seed_test(
        [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["mean_hub_dwell_tu"] for r in rows],
        [r["a3_gen"]["T3_C0_40tu_scaffold"]["mean_hub_dwell_tu"] for r in rows],
    )
    paired["A3_gen::T4_2rev::C5_liveITI_vs_C0"] = paired_seed_test(
        [r["a3_gen"]["T4_C5_sa_fhn_liveITI_200tu"]["joint_ge_2rev_rate"] for r in rows],
        [r["a3_gen"]["T4_C0_40tu_scaffold"]["joint_ge_2rev_rate"] for r in rows],
    )

    # Family A4: Removal of ALL external -8 clamps stress test & failure boundary (5 tests)
    paired["A4_clamps::T2_J12::A4a_noITI_noFR_vs_C5"] = paired_seed_test(
        [r["a4_clamps"]["A4a_noITI_noFR_T2"]["joint_exact_12tu"] for r in rows],
        [r["a2_iti"]["C5_sa_fhn_liveITI_200tu"]["joint_exact_12tu"] for r in rows],
    )
    paired["A4_clamps::T3_joint::A4a_noITI_noFR_vs_C5"] = paired_seed_test(
        [r["a4_clamps"]["A4a_noITI_noFR_T3"]["joint_exact_both"] for r in rows],
        [r["a3_gen"]["T3_C5_sa_fhn_liveITI_200tu"]["joint_exact_both"] for r in rows],
    )
    paired["A4_clamps::T4_2rev::A4a_noITI_noFR_vs_C5"] = paired_seed_test(
        [r["a4_clamps"]["A4a_noITI_noFR_T4"]["joint_ge_2rev_rate"] for r in rows],
        [r["a3_gen"]["T4_C5_sa_fhn_liveITI_200tu"]["joint_ge_2rev_rate"] for r in rows],
    )
    paired["A4_clamps::T2_retries::A4b_zero8_vs_A4a_noITI_noFR"] = paired_seed_test(
        [float(r["a4_clamps"]["A4b_zero_ext8_with_retry_T2"]["rerace_match_retry_count"]) for r in rows],
        [float(r["a4_clamps"]["A4a_noITI_noFR_T2"]["rerace_match_retry_count"]) for r in rows],
    )
    paired["A4_clamps::T2_J12::A4c_no_retry_vs_A4a_noITI_noFR"] = paired_seed_test(
        [r["a4_clamps"]["A4c_zero_ext8_no_retry_T2"]["joint_exact_12tu"] for r in rows],
        [r["a4_clamps"]["A4a_noITI_noFR_T2"]["joint_exact_12tu"] for r in rows],
    )

    families = {}
    for fam_prefix in ("A1_clock", "A2_iti", "A3_gen", "A4_clamps"):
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
        "a1_clock_summary": a1_sum,
        "a2_iti_summary": a2_sum,
        "a3_gen_summary": a3_sum,
        "a4_clamps_summary": a4_sum,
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
        if "lm_core" in s or "wseq_autonomous_clock" in s:
            if p.exists() and p.is_file():
                loaded[name] = {"path": s, "sha256": sha256_file(p)}
    lm_files = [v["path"] for k, v in loaded.items() if k == "lm_core" or k.startswith("lm_core.")]
    all_from_integrate2 = all(p.startswith("/Users/parzival/workspace/foundation-lean-integrate2/") for p in lm_files)
    return {
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "scipy_version": scipy.__version__,
        "numba_version": numba.__version__,
        "all_loaded_lm_core_from_integrate2": all_from_integrate2,
        "loaded_modules": loaded,
    }


def check_repo_git_status() -> dict:
    repo = "/Users/parzival/workspace/foundation-lean-integrate2"
    res = {}
    if Path(repo).exists():
        head = subprocess.run(["git", "-C", repo, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        st_org = subprocess.run(["git", "-C", repo, "status", "--short", "--", "experiments/lm_core/organism"], capture_output=True, text=True).stdout.strip()
        res["foundation_lean_integrate2"] = {
            "path": repo,
            "head": head,
            "git_status_organism": st_org,
        }
    return res


def verify_prereg_lock(code_hashes: dict[str, str]) -> tuple[dict, str]:
    lock_path = OUT_DIR / "PREREG_LOCK.json"
    if not lock_path.exists():
        raise RuntimeError("STRICT PREREGISTRATION VIOLATION: PREREG_LOCK.json does not exist!")
    lock = json.loads(lock_path.read_text())
    for fname, cur_h in code_hashes.items():
        locked_h = lock.get("frozen_code_sha256", {}).get(fname)
        if locked_h != cur_h:
            raise RuntimeError(
                f"STRICT PREREGISTRATION VIOLATION: {fname} SHA-256 mismatch!\n"
                f"  PREREG_LOCK.json: {locked_h}\n"
                f"  Current file:     {cur_h}"
            )
    return lock, sha256_file(lock_path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", choices=["dev", "fresh"], required=True)
    parser.add_argument("--shard", type=str, default=None, help="Optional shard k/N (e.g. 0/2)")
    parser.add_argument("--merge-shards", type=int, default=None, help="Merge N shard files into final suite JSON")
    parser.add_argument("--determinism-seed", type=int, default=None, help="Run single seed determinism verification")
    parser.add_argument("--out-file", type=str, default=None, help="Optional output filename for determinism run")
    args = parser.parse_args()

    cfg_ref = SeqConfigV23()
    assert cfg_ref.bell_hold is False, "bell_hold MUST be False everywhere in v2.3!"

    org_path = OUT_DIR / "seq_organism_v2_3.py"
    run_path = OUT_DIR / "run_v2_3.py"
    code_hashes = {
        "seq_organism_v2_3.py": sha256_file(org_path),
        "run_v2_3.py": sha256_file(run_path),
    }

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
            "version": "d405_wseq_autonomous_clock_v2_3",
            "suite": args.suite,
            "python_optimize_flag": int(sys.flags.optimize),
            "code_sha256": code_hashes,
            "prereg_lock_sha256": lock_sha,
            "started_at_utc": started_utc,
            "finished_at_utc": finished_utc,
            "runtime_seconds": round(time.time() - t0, 3),
            "seed_record": rec,
        }, indent=2))
        print(f"DETERMINISM SEED {args.determinism_seed} -> {out_p}", flush=True)
        return

    all_seeds = DEV_SEEDS if args.suite == "dev" else FRESH_SEEDS

    if args.merge_shards is not None:
        n_shards = args.merge_shards
        records = []
        tot_rt = 0.0
        started_list, finished_list = [], []
        for k in range(n_shards):
            sp = OUT_DIR / f"results_{args.suite}_shard_{k}_of_{n_shards}.json"
            data = json.loads(sp.read_text())
            if args.suite == "fresh":
                assert data.get("prereg_lock_sha256") == lock_sha, f"Shard {k} lock sha mismatch!"
            records.extend(data["per_seed_records"])
            tot_rt += data["shard_runtime_seconds"]
            started_list.append(data["started_at_utc"])
            finished_list.append(data["finished_at_utc"])
        seen = sorted(r["seed"] for r in records)
        assert seen == all_seeds, f"Shard seed mismatch: got {seen}, expected {all_seeds}"
        agg = aggregate_suite(f"{args.suite}_{all_seeds[0]}_{all_seeds[-1]}", records, tot_rt)
        out = {
            "version": "d405_wseq_autonomous_clock_v2_3",
            "suite": args.suite,
            "code_sha256": code_hashes,
            "prereg_lock_sha256": lock_sha,
            "started_at_utc": min(started_list),
            "finished_at_utc": max(finished_list),
            "mouth_coherence_thresh": MOUTH_COH_THRESH,
            "amp_max_rail": AMP_MAX,
            "config_default": cfg_ref.__dict__,
            "runtime_import_trace": collect_runtime_import_trace(),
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
        started_utc = utc_now_iso()
        t0 = time.time()
        print(f"Running {args.suite} shard {k_idx}/{n_shards}: seeds={run_seeds}", flush=True)
        records = [run_seed_all(s) for s in run_seeds]
        rt = round(time.time() - t0, 3)
        finished_utc = utc_now_iso()
        sp = OUT_DIR / f"results_{args.suite}_shard_{k_idx}_of_{n_shards}.json"
        sp.write_text(json.dumps({
            "version": "d405_wseq_autonomous_clock_v2_3",
            "suite": args.suite,
            "shard": args.shard,
            "code_sha256": code_hashes,
            "prereg_lock_sha256": lock_sha,
            "started_at_utc": started_utc,
            "finished_at_utc": finished_utc,
            "shard_runtime_seconds": rt,
            "per_seed_records": records,
        }, indent=2))
        print(f"Shard {args.shard} done in {rt:.1f}s -> {sp}", flush=True)
        return

    started_utc = utc_now_iso()
    t0 = time.time()
    print(f"Running {args.suite} full suite: seeds={all_seeds}", flush=True)
    records = [run_seed_all(s) for s in all_seeds]
    rt = round(time.time() - t0, 3)
    finished_utc = utc_now_iso()
    agg = aggregate_suite(f"{args.suite}_{all_seeds[0]}_{all_seeds[-1]}", records, rt)
    out = {
        "version": "d405_wseq_autonomous_clock_v2_3",
        "suite": args.suite,
        "code_sha256": code_hashes,
        "prereg_lock_sha256": lock_sha,
        "started_at_utc": started_utc,
        "finished_at_utc": finished_utc,
        "mouth_coherence_thresh": MOUTH_COH_THRESH,
        "amp_max_rail": AMP_MAX,
        "config_default": cfg_ref.__dict__,
        "runtime_import_trace": collect_runtime_import_trace(),
        "readonly_repo_git_status": check_repo_git_status(),
        "results": agg,
    }
    out_path = OUT_DIR / f"results_{args.suite}.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"DONE {args.suite} in {rt:.1f}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
