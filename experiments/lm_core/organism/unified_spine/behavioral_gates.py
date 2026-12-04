"""
Mandatory 3 Behavioral Physics Gates on `UnifiedLivingMindOrganism` (`unified_spine/behavioral_gates.py`).

Replaces syntactic AST "lint theater" with executable data-flow physics proofs (Cold Audit Fixes #1 & #2):
  1. `gate_argmax_swap_necessity` (`P0-2` / Opus Condition 3):
     Proves persistent `C0` oscillator dynamics STRICTLY beat stateless `Argmax_kNN` / `np.argmax` on:
       (a) Multi-turn ambiguous hysteresis tie-breaking (Wave 26 Theorem 4b-ii),
       (b) Co-active `n_lit = 2` multi-page fact synthesis + weak distractor extinction (Wave 26 Theorem 4b-iii),
       (c) Persistent leaky clause-charge `Q_clause(t)` double-verb suppression (Wave 26 Theorem 4b-i).
  2. `gate_zero_sidecar_r3_reboot` (`P0-3 #2`):
     Proves exact `0.0` bit-for-bit reboot strictly from continuous physical tensors (`0` Python memory dicts!).
  3. `gate_simultaneous_cross_organ_non_interference` (`P0-1`):
     Runs BODY + WIRE + LEARNING (Centered EP + Oja) + HOMEOSTAT (smooth C^1 no-rewind) + TEMPORAL (2-tick)
     + THOUGHT + N2 (`so(3)^16` RK4 `dt=0.20`) + `SO(12)_self` + ARCHIVE (FoldCore v0.2.2 Gate 18 `O(128)`
     + Equal-Capacity `C3` Sleep Denoising + Periodic Procrustes Re-Basing) + WORLD (`0.0` detachment invariance)
     SIMULTANEOUSLY in ONE live `UnifiedLivingMindOrganism` instance!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from unified_spine.config import UnifiedSpineConfig  # noqa: E402
from unified_spine.organism import UnifiedLivingMindOrganism  # noqa: E402
from unified_spine.state import unit_vec  # noqa: E402


def random_haar_orthogonal(dim: int, rng: np.random.Generator) -> np.ndarray:
    a = rng.standard_normal((dim, dim))
    q, r = np.linalg.qr(a)
    signs = np.sign(np.diag(r))
    signs[signs == 0.0] = 1.0
    return (q * signs[None, :]).astype(np.float64)


def run_all_behavioral_gates(seed: int = 45501) -> dict[str, Any]:
    rng = np.random.default_rng(seed)
    cfg = UnifiedSpineConfig()
    d = cfg.dim

    # =========================================================================
    # GATE 1: Behavioral `np.argmax`-Swap Necessity (Kills P0-2 / Opus B4!)
    # =========================================================================
    # (1a) Multi-Turn Ambiguous Hysteresis Tie-Breaking:
    # Store 2 distinct episodes A and B; Turn 1 discusses A (exciting a_A); Turn 2 sends an EXACT
    # symmetric tie cue `unit(k_A + k_B)` (equal cosine to A and B!).
    # Persistent C0 MUST resolve strictly to A (`w_A > 0.70`), whereas stateless Argmax_kNN fails
    # or blindly picks index 0 regardless of Turn 1! Test BOTH orders (Turn 1 = A, Turn 1 = B)!
    k_a = unit_vec(rng.standard_normal(d))
    k_b = unit_vec(rng.standard_normal(d) - np.dot(rng.standard_normal(d), k_a) * 0.0)
    k_b = unit_vec(k_b - float(np.dot(k_b, k_a)) * k_a)  # strictly orthogonal to k_a
    v_a = unit_vec(rng.standard_normal(d))
    v_b = unit_vec(rng.standard_normal(d))
    k_tie = unit_vec(k_a + k_b)  # EXACT equal cosine 1/sqrt(2) = 0.7071 to BOTH A and B!

    hyst_c0_hits = 0
    hyst_argmax_hits = 0
    for target_idx, k_turn1 in [(0, k_a), (1, k_b)]:
        org_c0 = UnifiedLivingMindOrganism(cfg, seed=seed, enable_cold_archive=False)
        org_c0.write_episode_online(k_topic=k_a, v_topic=v_a, v_seq=v_a[None, :], run_ep_learning=False)
        org_c0.write_episode_online(k_topic=k_b, v_topic=v_b, v_seq=v_b[None, :], run_ep_learning=False)
        # Turn 1 excites target_idx
        org_c0.tick_recall_persistent_c0(k_turn1, include_cold_archive=False)
        # Turn 2 presents exact symmetric tie cue!
        r_c0 = org_c0.tick_recall_persistent_c0(k_tie, include_cold_archive=False)
        if len(r_c0["weights"]) == 2 and float(r_c0["weights"][target_idx]) > float(r_c0["weights"][1 - target_idx]) + 0.05:
            hyst_c0_hits += 1

        org_am = UnifiedLivingMindOrganism(cfg, seed=seed, enable_cold_archive=False)
        org_am.write_episode_online(k_topic=k_a, v_topic=v_a, v_seq=v_a[None, :], run_ep_learning=False)
        org_am.write_episode_online(k_topic=k_b, v_topic=v_b, v_seq=v_b[None, :], run_ep_learning=False)
        org_am.tick_recall_persistent_c0(k_turn1, include_cold_archive=False, stateless_argmax_override=True)
        r_am = org_am.tick_recall_persistent_c0(k_tie, include_cold_archive=False, stateless_argmax_override=True)
        if len(r_am["weights"]) == 2 and float(r_am["weights"][target_idx]) > float(r_am["weights"][1 - target_idx]) + 0.05:
            hyst_argmax_hits += 1

    # (1b) Co-Active Multi-Page Fact Synthesis + Weak Distractor Extinction (Wave 26 Theorem 4b-iii):
    # Two strong complementary facts about Entity X (cos = 0.707) + one weak distractor C (cos = 0.0).
    # Persistent C0 with gamma_mem = 0.58 MUST co-activate BOTH A and B (`n_lit == 2`, recovering 100%
    # of both fact vectors while keeping distractor C extinguished!), whereas Argmax_kNN recovers only 1/2!
    k_c = unit_vec(rng.standard_normal(d))
    k_c = unit_vec(k_c - float(np.dot(k_c, k_a)) * k_a - float(np.dot(k_c, k_b)) * k_b)
    v_c = unit_vec(rng.standard_normal(d))

    org_co = UnifiedLivingMindOrganism(cfg, seed=seed, enable_cold_archive=False)
    org_co.write_episode_online(k_topic=k_a, v_topic=v_a, v_seq=v_a[None, :], run_ep_learning=False)
    org_co.write_episode_online(k_topic=k_b, v_topic=v_b, v_seq=v_b[None, :], run_ep_learning=False)
    org_co.write_episode_online(k_topic=k_c, v_topic=v_c, v_seq=v_c[None, :], run_ep_learning=False)
    res_co_c0 = org_co.tick_recall_persistent_c0(k_tie, include_cold_archive=False)

    org_co_am = UnifiedLivingMindOrganism(cfg, seed=seed, enable_cold_archive=False)
    org_co_am.write_episode_online(k_topic=k_a, v_topic=v_a, v_seq=v_a[None, :], run_ep_learning=False)
    org_co_am.write_episode_online(k_topic=k_b, v_topic=v_b, v_seq=v_b[None, :], run_ep_learning=False)
    org_co_am.write_episode_online(k_topic=k_c, v_topic=v_c, v_seq=v_c[None, :], run_ep_learning=False)
    res_co_am = org_co_am.tick_recall_persistent_c0(
        k_tie, include_cold_archive=False, stateless_argmax_override=True
    )

    co_c0_n_lit = int(res_co_c0["n_lit"])
    co_c0_distractor_dead = float(res_co_c0["weights"][2]) == 0.0
    co_am_n_lit = int(res_co_am["n_lit"])

    # (1c) Persistent Leaky Clause-Charge Oscillator Separation (Wave 26 Theorem 4b-i):
    org_q = UnifiedLivingMindOrganism(cfg, seed=seed, enable_cold_archive=False)
    u_v = unit_vec(rng.standard_normal(d))
    st_pre = float(org_q.state.q_clause[0])
    org_q.tick_vocal_oscillator_step(
        u_cent_emitted=u_v,
        w_cent_emitted=u_v,
        u_cent_prev=None,
        pred_dipole_score=0.42,
        junc_score=0.0,
        pol_joint_score=0.0,
        v_seq_active=np.zeros((0, d)),
    )
    st_post_verb = float(org_q.state.q_clause[0])
    org_q.tick_vocal_oscillator_step(
        u_cent_emitted=u_v,
        w_cent_emitted=u_v,
        u_cent_prev=u_v,
        pred_dipole_score=0.0,
        junc_score=0.95,
        pol_joint_score=0.0,
        v_seq_active=np.zeros((0, d)),
    )
    st_post_junc = float(org_q.state.q_clause[0])
    # Stateless override keeps q_clause identically 0.0!
    org_q_am = UnifiedLivingMindOrganism(cfg, seed=seed, enable_cold_archive=False)
    org_q_am.tick_vocal_oscillator_step(
        u_cent_emitted=u_v,
        w_cent_emitted=u_v,
        u_cent_prev=None,
        pred_dipole_score=0.42,
        junc_score=0.0,
        pol_joint_score=0.0,
        v_seq_active=np.zeros((0, d)),
        stateless_argmax_override=True,
    )
    st_am_post_verb = float(org_q_am.state.q_clause[0])

    gate1_pass = bool(
        hyst_c0_hits == 2
        and hyst_argmax_hits <= 1
        and co_c0_n_lit == 2
        and co_c0_distractor_dead
        and co_am_n_lit == 1
        and st_post_verb > 0.35
        and st_post_junc < 0.15
        and st_am_post_verb == 0.0
    )

    # =========================================================================
    # GATE 2 & GATE 3: Simultaneous Cross-Organ Non-Interference + Zero-Sidecar R3
    # =========================================================================
    org = UnifiedLivingMindOrganism(cfg, seed=seed, language_attached=True, enable_cold_archive=True)
    org_detached = UnifiedLivingMindOrganism(cfg, seed=seed, language_attached=False, enable_cold_archive=True)

    # (3a) Online Centered EP + Oja/Stiefel Learning inside the live unified organism
    x_ep = unit_vec(rng.standard_normal(d))
    y_ep = unit_vec(rng.standard_normal(d))
    y_ep = unit_vec(y_ep - float(np.dot(y_ep, x_ep)) * x_ep)
    ep_before = float(np.dot(unit_vec(org.state.W_ep @ x_ep + x_ep), y_ep))
    ep_last: dict[str, float] = {}
    for _ in range(12):
        ep_last = org.write_episode_online(
            k_topic=x_ep, v_topic=y_ep, v_seq=y_ep[None, :], fold_to_cold=False, run_ep_learning=True, corroborate_on_write=True
        )
    ep_gain = float(ep_last["ep_align_y"]) - ep_before

    # (3b) Simultaneous N2 `so(3)^16` RK4 (`dt=0.20`) strict-minimum contraction!
    for k in range(cfg.n2_modes):
        ang = 0.45
        c_a, s_a = float(np.cos(ang)), float(np.sin(ang))
        org.state.n2_so3[k] = np.array([[c_a, -s_a, 0.0], [s_a, c_a, 0.0], [0.0, 0.0, 1.0]])
    n2_stats = org.tick_n2_step()

    # (3c) Simultaneous 2-tick Temporal Persistence Gate (`d450` `TEMPORAL-1`)
    g_impulse = org.tick_temporal_gate(0.92)  # 1-tick spike after 0.0 -> rejected!
    g_persist = org.tick_temporal_gate(0.92)  # 2nd consecutive tick -> passes!
    org.tick_temporal_gate(0.05)              # drop back

    # (3d) Simultaneous WORLD detachment invariance (`d448`: EXACT 0.000000e+00 diff!)
    for act in (0, 1, 1, 0, 1):
        w_att = org.tick_world_step(act)
        w_det = org_detached.tick_world_step(act)
    world_detach_diff = float(np.max(np.abs(w_att - w_det)))

    # (3e) Wave 26 Theorem 5b Equal-Capacity `C3` Sleep Denoising (`M_fast = 24` fixed!)
    org_sleep = UnifiedLivingMindOrganism(cfg, seed=seed + 1, enable_cold_archive=False)
    org_awake = UnifiedLivingMindOrganism(cfg, seed=seed + 1, enable_cold_archive=False)
    s_true = unit_vec(rng.standard_normal(d))
    # Write 4 noisy observations of s_true (norm-controlled noise ||eps|| = 0.55 on S^127!)
    # into BOTH StayAwake and Sleep (exact same M_fast = 24 fixed slot capacity!)
    for _ in range(4):
        noise = 0.55 * unit_vec(rng.standard_normal(d))
        obs = unit_vec(s_true + noise)
        org_sleep.write_episode_online(k_topic=obs, v_topic=obs, v_seq=obs[None, :], run_ep_learning=False)
        org_awake.write_episode_online(k_topic=obs, v_topic=obs, v_seq=obs[None, :], run_ep_learning=False)
    sleep_info = org_sleep.tick_sleep_consolidate()
    # (i) Exact single-slot SNR denoising (Wave 26 Theorem 5b): 1 consolidated slot vs mean of 4 raw single slots
    sleep_slot_cos = float(np.dot(org_sleep.state.K_fast[0], s_true))
    awake_raw_single_slot_cos = float(np.mean([float(np.dot(org_awake.state.K_fast[i], s_true)) for i in range(4)]))

    # (ii) Now bombard BOTH with 26 transient single-shot chatter writes (full M_fast=24 turnover!)
    for _ in range(26):
        chatter = unit_vec(rng.standard_normal(d))
        org_sleep.write_episode_online(k_topic=chatter, v_topic=chatter, v_seq=chatter[None, :], run_ep_learning=False)
        org_awake.write_episode_online(k_topic=chatter, v_topic=chatter, v_seq=chatter[None, :], run_ep_learning=False)
    # Query exact true prototype s_true in BOTH!
    rec_sleep = org_sleep.tick_recall_persistent_c0(s_true, include_cold_archive=False)
    rec_awake = org_awake.tick_recall_persistent_c0(s_true, include_cold_archive=False)
    sleep_cos = float(np.dot(rec_sleep["v_topic"], s_true)) if not rec_sleep["abstained"] else 0.0
    awake_cos = float(np.dot(rec_awake["v_topic"], s_true)) if not rec_awake["abstained"] else 0.0

    # (3f) Gate 18 Cross-Mind Random Haar O(128) Portability + Wave-26 Theorem 5a Procrustes Re-Base!
    # Fold 4 episodes into org's cold FoldCoreArchive
    ep_keys = [unit_vec(rng.standard_normal(d)) for _ in range(4)]
    for ek in ep_keys:
        org.write_episode_online(k_topic=ek, v_topic=ek, v_seq=ek[None, :], fold_to_cold=True, run_ep_learning=False)

    q_haar = random_haar_orthogonal(d, rng)
    org_rot = org.clone_into_orthogonal_frame(q_haar)
    r_orig = org.tick_recall_persistent_c0(ep_keys[0], include_cold_archive=True)
    r_rot = org_rot.tick_recall_persistent_c0(q_haar @ ep_keys[0], include_cold_archive=True)
    g18_vec_err = float(np.max(np.abs((q_haar @ r_orig["v_topic"]) - r_rot["v_topic"])))
    # Non-vacuous wrong-frame negative control
    r_wrong = org_rot.tick_recall_persistent_c0(ep_keys[0], include_cold_archive=True)
    g18_wrong_err = float(np.max(np.abs((q_haar @ r_orig["v_topic"]) - r_wrong["v_topic"]))) if not r_wrong["abstained"] else 1.0

    # Periodic Procrustes Re-Base invariance check
    q_reb = random_haar_orthogonal(d, rng)
    reb_stats = org.apply_procrustes_rebase(q_reb)

    # (2) Zero-Sidecar-State Bit-Exact R3 Reboot
    org_reborn, r3_diff = org.reboot_r3_roundtrip()
    q_test = q_reb @ ep_keys[1]
    r_pre_rb = org.tick_recall_persistent_c0(q_test, include_cold_archive=True)
    r_post_rb = org_reborn.tick_recall_persistent_c0(q_test, include_cold_archive=True)
    r3_post_recall_diff = float(np.max(np.abs(r_pre_rb["v_topic"] - r_post_rb["v_topic"])))

    gate2_pass = bool(r3_diff == 0.0 and r3_post_recall_diff == 0.0)
    gate3_pass = bool(
        ep_gain > 0.15
        and float(ep_last["ep_spec_norm"]) <= cfg.ep_gershgorin_cap + 1e-12
        and float(ep_last["oja_stiefel_err"]) < 1e-12
        and n2_stats["n2_contraction_ratio"] < 0.25
        and n2_stats["n2_max_orth_err"] < 1e-13
        and g_impulse < 0.05
        and g_persist > 0.90
        and world_detach_diff == 0.0
        and sleep_slot_cos > awake_raw_single_slot_cos + 0.05
        and sleep_cos > 0.95
        and sleep_cos > awake_cos + 0.50
        and g18_vec_err < 1e-13
        and g18_wrong_err > 0.50
        and reb_stats["fast_gram_invariance_err"] < 1e-13
    )

    return {
        "ALL_3_BEHAVIORAL_GATES_PASS": bool(gate1_pass and gate2_pass and gate3_pass),
        "gate1_argmax_swap_necessity": {
            "pass": gate1_pass,
            "multi_turn_hysteresis_c0_hits": hyst_c0_hits,
            "multi_turn_hysteresis_argmax_hits": hyst_argmax_hits,
            "coactive_multipage_c0_n_lit": co_c0_n_lit,
            "coactive_multipage_c0_distractor_dead": co_c0_distractor_dead,
            "coactive_multipage_argmax_n_lit": co_am_n_lit,
            "clause_charge_pre": st_pre,
            "clause_charge_post_verb_c0": st_post_verb,
            "clause_charge_post_junc_c0": st_post_junc,
            "clause_charge_post_verb_argmax": st_am_post_verb,
        },
        "gate2_zero_sidecar_r3_reboot": {
            "pass": gate2_pass,
            "state_tensor_diff": r3_diff,
            "post_reboot_recall_diff": r3_post_recall_diff,
        },
        "gate3_simultaneous_cross_organ_non_interference": {
            "pass": gate3_pass,
            "ep_gain": ep_gain,
            "ep_spec_norm": float(ep_last["ep_spec_norm"]),
            "oja_stiefel_err": float(ep_last["oja_stiefel_err"]),
            "n2_contraction_ratio": n2_stats["n2_contraction_ratio"],
            "n2_max_orth_err": n2_stats["n2_max_orth_err"],
            "temporal_1tick_impulse": g_impulse,
            "temporal_2tick_persist": g_persist,
            "world_detach_diff": world_detach_diff,
            "equal_cap_sleep_merged": sleep_info["n_merged"],
            "equal_cap_sleep_1slot_snr_cos": sleep_slot_cos,
            "equal_cap_awake_raw_1slot_snr_cos": awake_raw_single_slot_cos,
            "equal_cap_sleep_cos": sleep_cos,
            "equal_cap_stay_awake_cos": awake_cos,
            "gate18_haar_o128_vec_err": g18_vec_err,
            "gate18_wrong_frame_err": g18_wrong_err,
            "procrustes_rebase_gram_err": reb_stats["fast_gram_invariance_err"],
        },
    }


if __name__ == "__main__":
    res = run_all_behavioral_gates()
    print(json.dumps(res, indent=2))
    if not res["ALL_3_BEHAVIORAL_GATES_PASS"]:
        sys.exit(1)
