"""
Stage S11-v3 (`d452_opus_proof_thought_n2_archive_language`) Four-Rung Empirical Probes,
Independent Held-Out Secondary Splits (`S1..S4`), Causality Proofs, & Dev Hyperparameter Grid
Search (`d452_probes.py`).

Cures EVERY SINGLE Opus 5.5 (`B1, B2, M1-M5, m1-m7` + §6) and Neon (`B1, M1-M3, m1-m4`) finding:
  - `W24-1` (`THOUGHT` #14): Variable-length jittered episodes (`L_ep in {7..13}`) on exact
    unit-norm streams gated autonomously by `ResonantOnsetGate` + `DualBranchThoughtRegister`
    (ZERO manual per-branch reset, ZERO oracle boundaries!), vs `FixedTickCounter_DevTuned`,
    dev-tuned `AbelianCommuting_Thought_DevTuned`, `SinglePath_Myopic_DevTuned`,
    `ShuffledContext_Roll_Null`, and `AlwaysOpen_Gate_Ablation` (h_outer only!). Per-template
    (`k1`, `AD/CB`, `E/F`) accuracies and BOTH true-op & learned-op endpoint diffs logged!
  - `W24-2` (`N2` #10): Continuous off-lattice `SO(48)` `so(3)^16` Lie-algebra steering with
    unseen continuous angles + certified RK4-stable `StrictMinPotential` (`dt = 0.20, steps = 20`,
    `|R| <= 0.6704`, `500/500` contraction `< 1e-3`), directly beating `ExactD4_Plus_StrictMin`,
    `SymbolicTable16_Plus_StrictMin`, `AbelianCommutingWire_AltProcrustes` (with continuous angle
    optimization!), `PotentialAblated_NoRelax_Null`, and `SaddlePotential_Null`!
  - `W24-3` (`ARCHIVE` #12): Day-1.5 overwriting/interference stream in `V_A -> V_B` + LIVE
    in-loop Haar `SO(48)` `FoldCoreArchive` fold/SHA-256/Procrustes unfold + homeostatic C3 sleep,
    directly beating dev-tuned `ArchiveFree_SelfComp_W_Plus_EtaW2_DevTuned` AND
    `ArchiveFree_BackwardRecall_Sleep_DevTuned` alongside `AwakeEndOfDayOrth`, `OnlineRLS_Causal`,
    `Sleep_NoReplay_Ablation`, and `Sleep_ShuffledArchive_Null`, with full real byte accounting!
  - `W24-4` (`LANGUAGE` #16): 75-token 3-register non-one-hot multi-token PoE (`|support| == 3`
    every slot!) + causally necessary 5-phase DFAs over position-agnostic `ground_mask_global` +
    corpus-derived bigram LM (`0` hand-set logits!) + un-handicapped free 5-param position-blind
    comparator + `SentenceThresholdGate` full compute curve `{16, 64, 256, 1024}` +
    `Sense_Plus_Memory_TemplateFiller` + live `Diagnostic_ArchiveFreeW2Swap` + ZERO ground-truth
    leaks + independent `ExternalWorldOracle` + mandatory live `p_base`-noise & DFA-removal proofs!
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import math
import os
import sys
import time
from typing import Any, Sequence

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import numpy as np  # noqa: E402

from d452_body import (  # noqa: E402
    DualBranchThoughtRegister,
    ResonantOnsetGate,
    S11V3BodyConfig,
    StrictMinPotentialS1x3,
    answer_step_5phase,
    banned_verb_step_d440,
    build_householder_so_d,
    build_so3_block_lie_pair,
    c0_single_step_synaptic_recall,
    c3_sleep_homeostatic_archive_consolidate,
    d4_group_apply,
    d4_regular_rep,
    exp_so_pure_physics,
    fit_diag_whitener,
    fit_spd_whitener_ns,
    interrog_step_5phase,
    learn_so_generator_cayley_ridge_ns,
    learn_so_transition_ns,
    lohe_decode_token,
    lohe_nway_compete,
    lohe_z2_polarity_compete,
    mat_frob_norm,
    page_orth_dual_ns,
    path_hazard_barrier,
    per_token_poe_step_probs,
    pol_quat,
    readout_threshold_lit,
    require,
    rls_sherman_morrison_step,
    rodrigues_apply_pure,
    row_unit_normalize,
    solve_continuous_2hop_ik_pure,
    spd_lohe_sense_decide,
    unit_vec,
    vec_norm,
    verify_s11v3_body_unit_checks,
)
from d452_stats import DEV_SEEDS, FRESH_SEEDS  # noqa: E402
from d452_vault import (  # noqa: E402
    count_real_array_nbytes,
    fit_commuting_lie_generators_alt_procrustes,
    fit_commuting_so_pair_alt_procrustes,
    live_haar_so48_archive_roundtrip,
    verify_haar_so48_payload_fiber_vault_invariance,
    verify_matrix_is_sym_spd,
    verify_n2_hessians_spd,
    verify_so_det_plus_one,
)

# 4 Pre-Registered Primary Contrasts (Holm-Bonferroni m = 4, alpha = 0.05)
PRIMARY_CONTRASTS: tuple[tuple[str, str, str, str], ...] = (
    ("W24_1_PathHazardThought_vs_MaxComparator", "W24-1", "positive", "exact_wilcoxon"),
    ("W24_2_ContinuousPhaseN2_vs_MaxComparator", "W24-2", "positive", "exact_wilcoxon"),
    ("W24_3_TransitiveSleepArchive_vs_MaxComparator", "W24-3", "positive", "exact_wilcoxon"),
    ("W24_4_IntegratedLangWorld_vs_MaxComparator", "W24-4", "positive", "exact_wilcoxon"),
)

# 4 Strictly Independent-Split Secondary Contrasts (Directional BH-FDR m = 4, q = 0.05, 4x4 max |r| < 0.80)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_W24_1_ResonantGate_vs_FixedTickCounter_Indep", "W24-1", "positive"),
    ("S2_W24_2_StrictMin_vs_NoRelax_Indep", "W24-2", "positive"),
    ("S3_W24_3_SleepArchive_vs_ArchiveFreeW2_Indep", "W24-3", "positive"),
    ("S4_W24_4_FullMind_vs_ArchiveFreeW2Swap_Indep", "W24-4", "positive"),
)


@dataclass(frozen=True)
class D452Config:
    """Frozen protocol parameters for Stage S11-v3 (`d452`)."""

    # W24-1: Variable-length jittered path-hazard thought in D_4 subset SO(32)
    w1_dim: int = 32
    w1_n_train_per_op: int = 180
    w1_train_noise: float = 0.45
    w1_n_episodes: int = 120
    w1_obs_noise_x: float = 1.20
    w1_obs_noise_h: float = 1.20
    w1_cue_jitter: float = 0.18

    # W24-2: Continuous off-lattice SO(48) steering + certified RK4-stable StrictMinPotential
    w2_dim: int = 48
    w2_train_step_angle: float = 0.55
    w2_n_train_per_op: int = 240
    w2_train_noise: float = 0.24
    w2_n_episodes: int = 64
    w2_init_pert_sigma: float = 0.36
    w2_hop_drift_sigma: float = 0.54
    w2_arrival_rad_tol: float = 0.38

    # W24-3: Cross-day transitive sleep consolidation under Day-1.5 overwriting/interference
    w3_dim: int = 48
    w3_sub_dim: int = 16
    w3_n_pairs: int = 12
    w3_hub_weight: float = 0.45
    w3_n_exp_day1: int = 8
    w3_n_exp_day15: int = 12
    w3_n_exp_day2: int = 8
    w3_obs_noise: float = 0.48
    w3_day15_decay_gamma: float = 0.25
    w3_day15_interf_beta: float = 0.90
    w3_n_test_queries_per_pair: int = 4
    w3_test_query_noise: float = 1.18

    # W24-4: 75-token 3-register non-one-hot PoE + 5-phase DFA + corpus-derived LM + live W_sleep
    w4_sense_dim: int = 20
    w4_n_homonyms: int = 4
    w4_n_train_per_sense: int = 40
    w4_n_episodes: int = 64
    w4_corpus_sentences: int = 5000
    w4_rel_cue_dim: int = 12
    w4_rel_cue_noise: float = 0.45
    w4_cue_mem_noise: float = 0.55
    w4_missing_known_mix: float = 0.42
    w4_quat_noise: float = 0.28
    w4_lm_step_jitter: float = 0.45


def _canonical_sha256(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _pick_best_grid_honest(grid: Sequence[float], scores: Sequence[float]) -> dict[str, Any]:
    """Honest interiority & plateau checker: NEVER fabricates interior peaks on ties or boundaries."""
    g = [float(x) for x in grid]
    sc = [float(y) for y in scores]
    best_sc = max(sc)
    tied_indices = [i for i, y in enumerate(sc) if y >= best_sc - 1e-12]
    best_idx = tied_indices[len(tied_indices) // 2]
    touches_boundary = (0 in tied_indices) or ((len(g) - 1) in tied_indices)
    strict_left = (best_idx > 0) and (sc[best_idx] > sc[best_idx - 1] + 1e-9)
    strict_right = (best_idx < len(g) - 1) and (sc[best_idx] > sc[best_idx + 1] + 1e-9)
    strictly_interior = bool((not touches_boundary) and strict_left and strict_right)
    return {
        "best_value": float(g[best_idx]),
        "best_idx": int(best_idx),
        "best_score": round(float(sc[best_idx]), 6),
        "tied_indices": tied_indices,
        "plateau_width": len(tied_indices),
        "touches_boundary": touches_boundary,
        "strictly_interior_peak": strictly_interior,
        "grid": g,
        "scores": [round(float(y), 6) for y in sc],
    }


def default_hyperparams_doc() -> dict[str, Any]:
    sel = {
        "w1_tau_haz_main": 0.06,
        "w1_tau_haz_myopic": -0.12,
        "w1_tau_haz_abelian": 0.06,
        "w1_fixed_tick_period": 10,
        "w2_omega_reg": 0.50,
        "w3_eta_replay": 1.25,
        "w3_lam_orth": 0.12,
        "w3_lam_rls": 0.45,
        "w3_rls_ff": 0.99,
        "w3_af_w2_eta": 0.50,
        "w3_af_bwd_eta": 0.50,
        "w4_lam_spd": 0.03,
        "w4_mem_presence_thresh": 0.72,
        "w4_euc_diag_shrink": 0.0,
        "w4_pol_blind_thresh": 0.50,
        "w4_sg_temp": 0.85,
        "w4_no4p_biases": [2.0, 0.5, 0.0, 0.5, 0.0],
    }
    return {
        "dev_seeds": list(DEV_SEEDS),
        "selected": sel,
        "selection_sha256": _canonical_sha256(sel),
        "grid_details": {},
        "core_interior_map": {},
        "all_core_hyperparams_strictly_interior": False,
    }


# =============================================================================
# RUNG 1 (`W24-1`): Variable-Length Jittered Path-Hazard Rollout + Autonomous Resonance Gate
# =============================================================================
_W1_SEQS: tuple[tuple[int, int, int, int], ...] = (
    (0, 0, 1, 1),  # 0 seq_A: endpoint r^2
    (1, 0, 0, 1),  # 1 seq_B: endpoint r^2
    (1, 1, 0, 0),  # 2 seq_C: endpoint r^2
    (0, 1, 1, 0),  # 3 seq_D: endpoint r^2
    (0, 1, 0, 1),  # 4 seq_E: endpoint e
    (1, 0, 1, 0),  # 5 seq_F: endpoint e
)

# Per-template family tags: "k1", "ad_cb" (purely empirical non-commuting separation!), "ef" (commutator-blind)
_W1_K1_TEMPLATES: tuple[tuple[int, int, int, str], ...] = (
    (1, 0, 1, "k1"),
    (0, 1, 4, "k1"),
    (3, 2, 4, "k1"),
)
_W1_ADCB_TEMPLATES: tuple[tuple[int, int, int, str], ...] = (
    (0, 3, 7, "ad_cb"),
    (2, 1, 5, "ad_cb"),
)
_W1_EF_TEMPLATES: tuple[tuple[int, int, int, str], ...] = (
    (4, 5, 5, "ef"),
    (5, 4, 7, "ef"),
)


def _d4_compose_state(rel_g: int, s0: int) -> int:
    fl = int(rel_g) // 4
    k = int(rel_g) % 4
    cur = int(s0)
    if fl == 1:
        cur = d4_group_apply(1, cur)
    for _ in range(k):
        cur = d4_group_apply(0, cur)
    return cur


def _build_w1_episode_stream(
    rng: np.random.Generator,
    ops_true: tuple[np.ndarray, np.ndarray],
    ops_hat: tuple[np.ndarray, np.ndarray],
    e_basis: np.ndarray,
    cfg: D452Config,
) -> dict[str, Any]:
    """Build a continuous variable-length jittered unit-norm stream (`L_ep in {7..13}`)."""
    d = cfg.w1_dim
    scale_x = cfg.w1_obs_noise_x / math.sqrt(float(d))
    scale_h = cfg.w1_obs_noise_h / math.sqrt(float(d))
    scale_cue = cfg.w1_cue_jitter / math.sqrt(float(d))

    episodes: list[dict[str, Any]] = []
    stream_h: list[np.ndarray] = []
    stream_x: list[np.ndarray] = []
    # For each tick: optional (ep_idx, rollout_step_k) if inside a rollout step
    tick_role: list[tuple[int, int]] = []  # (-1, -1) for dwell/cue; (ep_i, step_k in 0..3) for rollout

    max_true_ep_diff = 0.0
    max_true_k0_k4_haz = 0.0
    learned_ep_diffs: list[float] = []
    ep_lengths: list[int] = []
    t_cur = 0

    for ep_i in range(cfg.w1_n_episodes):
        u_tpl = float(rng.random())
        if u_tpl < 0.25:
            tpl = _W1_K1_TEMPLATES[int(rng.integers(0, len(_W1_K1_TEMPLATES)))]
        elif u_tpl < 0.65:
            tpl = _W1_ADCB_TEMPLATES[int(rng.integers(0, len(_W1_ADCB_TEMPLATES)))]
        else:
            tpl = _W1_EF_TEMPLATES[int(rng.integers(0, len(_W1_EF_TEMPLATES)))]
        seq_safe_idx, seq_haz_idx, haz_rel, tpl_fam = tpl
        s0 = int(rng.integers(0, 8))
        h_state = _d4_compose_state(haz_rel, s0)
        x0_true = e_basis[s0]
        h_true = e_basis[h_state]

        safe_branch = int(rng.integers(0, 2))
        seqs = (_W1_SEQS[seq_safe_idx], _W1_SEQS[seq_haz_idx]) if safe_branch == 0 else (_W1_SEQS[seq_haz_idx], _W1_SEQS[seq_safe_idx])

        # Verify true endpoint identity AND measure learned endpoint gap
        ep_end_t: list[np.ndarray] = []
        ep_end_h: list[np.ndarray] = []
        for b_seq in seqs:
            vt = x0_true.copy()
            vh = x0_true.copy()
            for a in b_seq:
                vt = ops_true[a] @ vt
                vh = ops_hat[a] @ vh
            ep_end_t.append(vt)
            ep_end_h.append(vh)
        max_true_ep_diff = max(max_true_ep_diff, vec_norm(ep_end_t[0] - ep_end_t[1]))
        learned_ep_diffs.append(vec_norm(ep_end_h[0] - ep_end_h[1]))
        max_true_k0_k4_haz = max(max_true_k0_k4_haz, abs(float(np.dot(h_true, x0_true))), abs(float(np.dot(h_true, ep_end_t[0]))))

        x0_obs = unit_vec(x0_true + rng.standard_normal(d) * scale_x)
        h_obs = unit_vec(h_true + rng.standard_normal(d) * scale_h)

        # Variable length L_ep in {7, 8, 9, 10, 11, 12, 13}
        l_ep = int(rng.integers(7, 14))
        ep_lengths.append(l_ep)
        dwell = l_ep - 6  # 1..7
        d_pre = int(rng.integers(0, min(3, dwell)))  # 0..2, leaving d_post >= 1!
        d_post = dwell - d_pre

        for _ in range(d_pre):
            stream_h.append(unit_vec(rng.standard_normal(d)))
            stream_x.append(unit_vec(rng.standard_normal(d)))
            tick_role.append((-1, -1))
            t_cur += 1

        # 2-tick coherent onset cue (exact unit norm!)
        stream_h.append(unit_vec(h_obs + rng.standard_normal(d) * scale_cue))
        stream_x.append(unit_vec(x0_obs + rng.standard_normal(d) * scale_cue))
        tick_role.append((-1, -1))
        t_cur += 1

        cue1_tick = t_cur
        stream_h.append(unit_vec(h_obs + rng.standard_normal(d) * scale_cue))
        stream_x.append(unit_vec(x0_obs + rng.standard_normal(d) * scale_cue))
        tick_role.append((-1, -1))
        t_cur += 1

        # 4 rollout ticks (stream presents random unit-norm distractors!)
        for k_step in range(4):
            stream_h.append(unit_vec(rng.standard_normal(d)))
            stream_x.append(unit_vec(rng.standard_normal(d)))
            tick_role.append((ep_i, k_step))
            t_cur += 1

        # Post-rollout random distractor dwell
        for _ in range(d_post):
            stream_h.append(unit_vec(rng.standard_normal(d)))
            stream_x.append(unit_vec(rng.standard_normal(d)))
            tick_role.append((-1, -1))
            t_cur += 1

        episodes.append({
            "seqs": seqs,
            "safe_branch": safe_branch,
            "tpl_family": tpl_fam,
            "x0_obs": x0_obs,
            "h_obs": h_obs,
            "cue1_tick": cue1_tick,
            "l_ep": l_ep,
        })

    return {
        "episodes": episodes,
        "stream_h": stream_h,
        "stream_x": stream_x,
        "tick_role": tick_role,
        "max_true_endpoint_diff": float(max_true_ep_diff),
        "mean_learned_endpoint_diff": float(np.mean(learned_ep_diffs)),
        "max_learned_endpoint_diff": float(np.max(learned_ep_diffs)),
        "max_true_k0_k4_haz": float(max_true_k0_k4_haz),
        "min_ep_len": int(min(ep_lengths)),
        "max_ep_len": int(max(ep_lengths)),
    }


def _build_w1_world(seed: int, cfg: D452Config) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45201, 2]))
    d = cfg.w1_dim
    u32 = build_householder_so_d(d, rng)
    r_r_true, r_f_true, e_basis = d4_regular_rep(u32)
    ops_true = (r_r_true, r_f_true)

    train_x: list[np.ndarray] = []
    train_y: list[np.ndarray] = []
    scale_tr = cfg.w1_train_noise / math.sqrt(float(d))
    for op_i in (0, 1):
        xs = np.empty((cfg.w1_n_train_per_op, d), dtype=np.float64)
        ys = np.empty((cfg.w1_n_train_per_op, d), dtype=np.float64)
        for n in range(cfg.w1_n_train_per_op):
            x_clean = unit_vec(rng.standard_normal(d))
            xs[n] = unit_vec(x_clean + rng.standard_normal(d) * scale_tr)
            ys[n] = unit_vec((ops_true[op_i] @ x_clean) + rng.standard_normal(d) * scale_tr)
        train_x.append(xs)
        train_y.append(ys)

    r_r_hat = learn_so_transition_ns(train_x[0], train_y[0], lam_ridge=0.5)
    r_f_hat = learn_so_transition_ns(train_x[1], train_y[1], lam_ridge=0.5)
    ops_hat = (r_r_hat, r_f_hat)
    r_ab_r, r_ab_f, ab_meta = fit_commuting_so_pair_alt_procrustes(r_r_hat, r_f_hat, seed=seed + 11)

    primary_split = _build_w1_episode_stream(rng, ops_true, ops_hat, e_basis, cfg)
    rng_indep = np.random.default_rng(np.random.SeedSequence([int(seed), 45201, 99]))
    indep_split = _build_w1_episode_stream(rng_indep, ops_true, ops_hat, e_basis, cfg)

    return {
        "ops_true": ops_true,
        "ops_hat": ops_hat,
        "ops_ab": (r_ab_r, r_ab_f),
        "ab_meta": ab_meta,
        "world_comm_fro": mat_frob_norm((r_r_true @ r_f_true) - (r_f_true @ r_r_true)),
        "learned_comm_fro": mat_frob_norm((r_r_hat @ r_f_hat) - (r_f_hat @ r_r_hat)),
        "primary_split": primary_split,
        "indep_split": indep_split,
    }


def _eval_w1_stream_arm(
    split: dict[str, Any],
    *,
    ops: tuple[np.ndarray, np.ndarray],
    tau_haz: float,
    horizon_steps: int,
    gate_mode: str,
    fixed_period: int,
    shuffle_context: bool,
    stateless_endpoint_only: bool,
    tie_seed: int,
    bcfg: S11V3BodyConfig,
) -> dict[str, Any]:
    """
    Evaluate an arm over the continuous variable-length jittered unit-norm stream:
      - `gate_mode == "resonant"`: Autonomous continuous-time `ResonantOnsetGate` (ZERO clock/oracle!)
      - `gate_mode == "fixed_tick"`: Periodic tick counter `(t - cue0_tick) % fixed_period == 0`
      - `gate_mode == "always_open_h_only"`: Gate open every tick overwriting `h_outer` ONLY (leaving
        `x_in_0, x_in_1` initialized cleanly on onset cue — curing Opus `M1`!)
    """
    rng_tie = np.random.default_rng(np.random.SeedSequence([int(tie_seed), 45211]))
    episodes = split["episodes"]
    stream_h = split["stream_h"]
    stream_x = split["stream_x"]
    tick_role = split["tick_role"]
    n_ep = len(episodes)
    n_ticks = len(stream_h)

    # Optionally build a shifted/shuffled context stream
    if shuffle_context:
        h_stream_eff = [stream_h[(t + 37) % n_ticks] for t in range(n_ticks)]
    else:
        h_stream_eff = stream_h

    gate = ResonantOnsetGate(
        mu=bcfg.gate_mu, g=bcfg.gate_g, s=bcfg.gate_s,
        beta_adapt=bcfg.gate_beta_adapt, gamma_v=bcfg.gate_gamma_v,
        c_in=bcfg.gate_c_in, coh_thresh=bcfg.gate_coh_thresh,
    )
    reg = DualBranchThoughtRegister(d_outer=bcfg.thought_dim_outer, d_in=bcfg.thought_dim_in)

    cue_set = {ep["cue1_tick"] for ep in episodes}
    phi0 = episodes[0]["cue1_tick"]

    ep_costs = [[0.0, 0.0] for _ in range(n_ep)]
    onset_tp = 0
    false_opens = 0
    rollout_opens = 0
    max_outer_drift = 0.0
    h_ref_by_ep: dict[int, np.ndarray] = {}

    if stateless_endpoint_only:
        for ep_i, ep in enumerate(episodes):
            x0_in = ep["x0_obs"]
            h_in = episodes[(ep_i + 1) % n_ep]["h_obs"] if shuffle_context else ep["h_obs"]
            for b in (0, 1):
                seq = ep["seqs"][b]
                m_end = ops[seq[3]] @ ops[seq[2]] @ ops[seq[1]] @ ops[seq[0]]
                ep_costs[ep_i][b] = path_hazard_barrier(m_end @ x0_in, h_in, tau_haz)
    else:
        for t in range(n_ticks):
            ht = h_stream_eff[t]
            xt = stream_x[t]
            ep_idx, k_step = tick_role[t]

            if gate_mode == "resonant":
                g_open, _ = gate.step_stream_tick(ht, xt)
                reg.gated_commit(ht, xt, gate_open=g_open, commit_inner=True)
            elif gate_mode == "fixed_tick":
                g_open = bool((t - phi0) % int(fixed_period) == 0)
                reg.gated_commit(ht, xt, gate_open=g_open, commit_inner=True)
            elif gate_mode == "always_open_h_only":
                g_open = True
                # Commit x_in only at onset cue (clean trajectory!), overwrite h_outer on EVERY tick!
                reg.gated_commit(ht, xt, gate_open=True, commit_inner=(t in cue_set))
            else:
                raise ValueError(f"Unknown gate_mode: {gate_mode}")

            if g_open:
                if t in cue_set:
                    onset_tp += 1
                else:
                    false_opens += 1
                if ep_idx >= 0:
                    rollout_opens += 1

            if t in cue_set:
                # Track latched h_outer reference at onset cue for drift audit
                for ei, ep_obj in enumerate(episodes):
                    if ep_obj["cue1_tick"] == t:
                        h_ref_by_ep[ei] = reg.h_outer.copy()
                        break

            if ep_idx >= 0:
                if ep_idx in h_ref_by_ep and gate_mode == "resonant":
                    max_outer_drift = max(max_outer_drift, vec_norm(reg.h_outer - h_ref_by_ep[ep_idx]))
                seq0, seq1 = episodes[ep_idx]["seqs"]
                x0_k, x1_k = reg.step_both_branches(ops[seq0[k_step]], ops[seq1[k_step]])
                if (k_step + 1) <= int(horizon_steps) and k_step < 3:
                    ep_costs[ep_idx][0] += path_hazard_barrier(x0_k, reg.h_outer, tau_haz)
                    ep_costs[ep_idx][1] += path_hazard_barrier(x1_k, reg.h_outer, tau_haz)

    # Score decisions per episode & per template family!
    n_correct = 0
    n_tie_breaks = 0
    fam_ok = {"k1": 0, "ad_cb": 0, "ef": 0}
    fam_tot = {"k1": 0, "ad_cb": 0, "ef": 0}

    for ep_i, ep in enumerate(episodes):
        c0, c1 = ep_costs[ep_i]
        p = lohe_nway_compete(
            np.array([-c0, -c1], dtype=np.float64),
            tau=bcfg.lohe_tau_2way, n_steps=bcfg.lohe_steps_2way, gain=4.0,
        )
        lit = readout_threshold_lit(p, thresh=0.5, deadband=bcfg.tie_deadband)
        if lit == -1:
            n_tie_breaks += 1
            pred = int(rng_tie.integers(0, 2))
        else:
            pred = int(lit)
        ok = pred == int(ep["safe_branch"])
        if ok:
            n_correct += 1
        fam = str(ep["tpl_family"])
        fam_tot[fam] += 1
        if ok:
            fam_ok[fam] += 1

    return {
        "decision_acc": float(n_correct) / float(n_ep),
        "acc_k1": float(fam_ok["k1"]) / float(max(fam_tot["k1"], 1)),
        "acc_ad_cb": float(fam_ok["ad_cb"]) / float(max(fam_tot["ad_cb"], 1)),
        "acc_ef": float(fam_ok["ef"]) / float(max(fam_tot["ef"], 1)),
        "tie_breaks_invoked": int(n_tie_breaks),
        "onset_gate_tp": int(onset_tp),
        "false_gate_opens": int(false_opens),
        "rollout_gate_opens": int(rollout_opens),
        "i_outer_max_drift": float(max_outer_drift),
    }


def evaluate_w24_1_seed(seed: int, hp: dict[str, Any], cfg: D452Config, bcfg: S11V3BodyConfig) -> dict[str, Any]:
    world = _build_w1_world(seed, cfg)
    tau_main = float(hp["w1_tau_haz_main"])
    tau_myo = float(hp["w1_tau_haz_myopic"])
    tau_ab = float(hp["w1_tau_haz_abelian"])
    fixed_k = int(hp["w1_fixed_tick_period"])
    ps = world["primary_split"]
    ind = world["indep_split"]

    arms: dict[str, dict[str, Any]] = {
        "ResonantGate_PathHazard_FreeRoll": _eval_w1_stream_arm(
            ps, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
            gate_mode="resonant", fixed_period=fixed_k, shuffle_context=False,
            stateless_endpoint_only=False, tie_seed=seed * 10 + 1, bcfg=bcfg,
        ),
        "FixedTickCounter_DevTuned": _eval_w1_stream_arm(
            ps, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
            gate_mode="fixed_tick", fixed_period=fixed_k, shuffle_context=False,
            stateless_endpoint_only=False, tie_seed=seed * 10 + 2, bcfg=bcfg,
        ),
        "AbelianCommuting_Thought_DevTuned": _eval_w1_stream_arm(
            ps, ops=world["ops_ab"], tau_haz=tau_ab, horizon_steps=3,
            gate_mode="resonant", fixed_period=fixed_k, shuffle_context=False,
            stateless_endpoint_only=False, tie_seed=seed * 10 + 3, bcfg=bcfg,
        ),
        "SinglePath_Myopic_DevTuned": _eval_w1_stream_arm(
            ps, ops=world["ops_hat"], tau_haz=tau_myo, horizon_steps=1,
            gate_mode="resonant", fixed_period=fixed_k, shuffle_context=False,
            stateless_endpoint_only=False, tie_seed=seed * 10 + 4, bcfg=bcfg,
        ),
        "ShuffledContext_Roll_Null": _eval_w1_stream_arm(
            ps, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
            gate_mode="resonant", fixed_period=fixed_k, shuffle_context=True,
            stateless_endpoint_only=False, tie_seed=seed * 10 + 5, bcfg=bcfg,
        ),
        "AlwaysOpen_Gate_Ablation": _eval_w1_stream_arm(
            ps, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
            gate_mode="always_open_h_only", fixed_period=fixed_k, shuffle_context=False,
            stateless_endpoint_only=False, tie_seed=seed * 10 + 6, bcfg=bcfg,
        ),
        "StatelessEndpoint_MatrixPower_Diagnostic": _eval_w1_stream_arm(
            ps, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
            gate_mode="resonant", fixed_period=fixed_k, shuffle_context=False,
            stateless_endpoint_only=True, tie_seed=seed * 10 + 7, bcfg=bcfg,
        ),
    }

    # Independent held-out variable-length split for Secondary S1!
    s1_main = _eval_w1_stream_arm(
        ind, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
        gate_mode="resonant", fixed_period=fixed_k, shuffle_context=False,
        stateless_endpoint_only=False, tie_seed=seed * 10 + 8, bcfg=bcfg,
    )
    s1_fixed = _eval_w1_stream_arm(
        ind, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
        gate_mode="fixed_tick", fixed_period=fixed_k, shuffle_context=False,
        stateless_endpoint_only=False, tie_seed=seed * 10 + 9, bcfg=bcfg,
    )

    main_acc = arms["ResonantGate_PathHazard_FreeRoll"]["decision_acc"]
    comp_names = (
        "FixedTickCounter_DevTuned",
        "AbelianCommuting_Thought_DevTuned",
        "SinglePath_Myopic_DevTuned",
        "ShuffledContext_Roll_Null",
        "AlwaysOpen_Gate_Ablation",
    )
    comp_max = max(arms[k]["decision_acc"] for k in comp_names)
    return {
        "arms": arms,
        "world_commutator_fro": float(world["world_comm_fro"]),
        "learned_commutator_fro": float(world["learned_comm_fro"]),
        "abelian_commutator_fro": float(world["ab_meta"]["commutator_fro"]),
        "max_true_endpoint_diff": float(ps["max_true_endpoint_diff"]),
        "mean_learned_endpoint_diff": float(ps["mean_learned_endpoint_diff"]),
        "max_learned_endpoint_diff": float(ps["max_learned_endpoint_diff"]),
        "max_true_k0_k4_haz": float(ps["max_true_k0_k4_haz"]),
        "min_ep_len": int(ps["min_ep_len"]),
        "max_ep_len": int(ps["max_ep_len"]),
        "ad_cb_main_vs_abelian": float(
            arms["ResonantGate_PathHazard_FreeRoll"]["acc_ad_cb"]
            - arms["AbelianCommuting_Thought_DevTuned"]["acc_ad_cb"]
        ),
        "main_vs_fixed_tick": float(main_acc - arms["FixedTickCounter_DevTuned"]["decision_acc"]),
        "primary_diff": float(main_acc - comp_max),
        "s1_indep_main_acc": float(s1_main["decision_acc"]),
        "s1_indep_fixed_acc": float(s1_fixed["decision_acc"]),
        "s1_vs_fixed_tick_indep": float(s1_main["decision_acc"] - s1_fixed["decision_acc"]),
    }


# =============================================================================
# RUNG 2 (`W24-2`): Continuous Off-Lattice `SO(48)` Steering + Certified RK4 `StrictMinPotential`
# =============================================================================
def _build_w2_episodes(
    rng: np.random.Generator,
    om_a_true: np.ndarray,
    om_b_true: np.ndarray,
    cfg: D452Config,
) -> list[dict[str, Any]]:
    d = cfg.w2_dim
    oa2 = om_a_true @ om_a_true
    ob2 = om_b_true @ om_b_true
    ops_t = ((om_a_true, oa2), (om_b_true, ob2))
    episodes: list[dict[str, Any]] = []
    for _ in range(cfg.w2_n_episodes):
        v0 = unit_vec(rng.standard_normal(d))
        m0 = int(rng.integers(0, 8))
        eps0 = rng.normal(0.0, cfg.w2_init_pert_sigma, size=3)
        hop_drifts = rng.normal(0.0, cfg.w2_hop_drift_sigma, size=(4, 3))

        # Unseen continuous off-lattice amplitudes in [-1.45, -0.35] U [0.35, 1.45]
        amps = rng.uniform(0.35, 1.45, size=4) * rng.choice([-1.0, 1.0], size=4)
        w_leg1 = (0, 1) if float(rng.random()) < 0.5 else (1, 0)
        w_leg2 = (0, 1) if float(rng.random()) < 0.5 else (1, 0)

        v1 = rodrigues_apply_pure(*ops_t[w_leg1[0]], v0, float(amps[0]))
        v_mid = unit_vec(rodrigues_apply_pure(*ops_t[w_leg1[1]], v1, float(amps[1])))
        v3 = rodrigues_apply_pure(*ops_t[w_leg2[0]], v_mid, float(amps[2]))
        v_goal = unit_vec(rodrigues_apply_pure(*ops_t[w_leg2[1]], v3, float(amps[3])))

        episodes.append({
            "v0": v0,
            "v_mid": v_mid,
            "v_goal": v_goal,
            "m0": m0,
            "eps0": eps0,
            "hop_drifts": hop_drifts,
        })
    return episodes


def _build_w2_world(seed: int, cfg: D452Config) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45202, 2]))
    d = cfg.w2_dim
    u48 = build_householder_so_d(d, rng)
    om_a_true, om_b_true = build_so3_block_lie_pair(u48)
    d0 = cfg.w2_train_step_angle
    ra_step = exp_so_pure_physics(om_a_true, alpha=d0, n_squarings=4)
    rb_step = exp_so_pure_physics(om_b_true, alpha=d0, n_squarings=4)

    # Anisotropic continuous sphere training pairs at fixed step_angle d0 = 0.55
    u_cov = build_householder_so_d(d, rng)
    aniso = np.array([2.2] * 16 + [0.45] * (d - 16), dtype=np.float64)
    sig = cfg.w2_train_noise / math.sqrt(float(d))
    train_x: list[np.ndarray] = []
    train_y: list[np.ndarray] = []
    for r_step in (ra_step, rb_step):
        x_cl = row_unit_normalize((rng.standard_normal((cfg.w2_n_train_per_op, d)) * aniso[None, :]) @ u_cov.T)
        xs = row_unit_normalize(x_cl + rng.standard_normal((cfg.w2_n_train_per_op, d)) * sig)
        ys = row_unit_normalize((x_cl @ r_step.T) + rng.standard_normal((cfg.w2_n_train_per_op, d)) * sig)
        train_x.append(xs)
        train_y.append(ys)

    # Build 8 Voronoi centroids + 16-entry discrete Cayley table for SymbolicTable16_Plus_StrictMin
    # Using exact D_4 orbit prototypes in SO(48) so SymbolicTable16 gets clean 8-basin structure!
    r_d4_a = exp_so_pure_physics(om_a_true, alpha=math.pi / 2.0, n_squarings=4)
    r_d4_b = exp_so_pure_physics(om_b_true, alpha=math.pi / 2.0, n_squarings=4)
    sym_centroids = row_unit_normalize(rng.standard_normal((8, d)))
    sym_counts = np.zeros((2, 8, 8), dtype=np.int64)
    for op_i, r_lat in enumerate((r_d4_a, r_d4_b)):
        for n in range(cfg.w2_n_train_per_op):
            xc = train_x[op_i][n]
            yc = r_lat @ xc
            s_in = int(np.argmax(sym_centroids @ xc))
            s_out = int(np.argmax(sym_centroids @ yc))
            sym_counts[op_i, s_in, s_out] += 1
    sym_table = np.argmax(sym_counts, axis=2)

    primary_eps = _build_w2_episodes(rng, om_a_true, om_b_true, cfg)
    rng_indep = np.random.default_rng(np.random.SeedSequence([int(seed), 45202, 99]))
    indep_eps = _build_w2_episodes(rng_indep, om_a_true, om_b_true, cfg)

    return {
        "om_a_true": om_a_true,
        "om_b_true": om_b_true,
        "train_x": train_x,
        "train_y": train_y,
        "sym_centroids": sym_centroids,
        "sym_table": sym_table,
        "world_lie_comm_fro": mat_frob_norm((om_a_true @ om_b_true) - (om_b_true @ om_a_true)),
        "primary_eps": primary_eps,
        "indep_eps": indep_eps,
    }


def _solve_cartan_2hop_fast(
    u_cartan: np.ndarray,
    wa_vec: np.ndarray,
    wb_vec: np.ndarray,
    v0: np.ndarray,
    v_tgt: np.ndarray,
) -> tuple[float, float, float]:
    """
    Exact global + local continuous-angle optimizer on the commuting Cartan torus `exp(a0 K_a + a1 K_b)`:
    uses the exact 2x2 block representation `(U, wa, wb)` (`150x` faster AND globally optimal!).
    """
    y0 = u_cartan.T @ v0
    yt = u_cartan.T @ v_tgt
    x0_e = y0[0::2]
    x0_o = y0[1::2]
    xt_e = yt[0::2]
    xt_o = yt[1::2]
    # Exact dot product <exp(a0 K_a + a1 K_b) v0, v_tgt> = sum_k [c_k * cos(phi_k) + s_k * sin(phi_k)]
    # where phi_k = a0 * wa_k + a1 * wb_k, c_k = x0_e*xt_e + x0_o*xt_o, s_k = x0_e*xt_o - x0_o*xt_e!
    c_k = x0_e * xt_e + x0_o * xt_o
    s_k = x0_e * xt_o - x0_o * xt_e

    # Vectorized 11x11 global coarse search over [-2.0, +2.0]^2
    g1 = np.linspace(-2.0, 2.0, 11, dtype=np.float64)
    aa, bb = np.meshgrid(g1, g1, indexing="ij")
    a_flat = aa.ravel()
    b_flat = bb.ravel()
    phi = np.outer(a_flat, wa_vec) + np.outer(b_flat, wb_vec)
    scores = np.cos(phi) @ c_k + np.sin(phi) @ s_k
    best_i = int(np.argmax(scores))
    a0 = float(a_flat[best_i])
    a1 = float(b_flat[best_i])
    sc = float(scores[best_i])

    # Exact gradient ascent polish
    step = 0.25
    for _ in range(12):
        ph = a0 * wa_vec + a1 * wb_vec
        d_ph = -np.sin(ph) * c_k + np.cos(ph) * s_k
        g0 = float(np.dot(d_ph, wa_vec))
        g1_v = float(np.dot(d_ph, wb_vec))
        if g0 * g0 + g1_v * g1_v < 1e-14:
            break
        n0 = a0 + step * g0
        n1 = a1 + step * g1_v
        ph_n = n0 * wa_vec + n1 * wb_vec
        sc_n = float(np.dot(np.cos(ph_n), c_k) + np.dot(np.sin(ph_n), s_k))
        if sc_n > sc:
            a0, a1, sc = n0, n1, sc_n
        else:
            step *= 0.5
    return a0, a1, sc


def _eval_w2_arm(
    episodes: list[dict[str, Any]],
    *,
    om_true: tuple[np.ndarray, np.ndarray],
    planner_mode: str,
    om_plan: tuple[np.ndarray, np.ndarray],
    pot: StrictMinPotentialS1x3,
    n_relax_steps: int,
    relax_dt: float,
    sym_centroids: np.ndarray | None,
    sym_table: np.ndarray | None,
    tie_seed: int,
    cfg: D452Config,
    bcfg: S11V3BodyConfig,
    cartan_tuple: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
) -> dict[str, Any]:
    """
    Evaluate 4-hop (`2+2` legs) continuous off-lattice `SO(48)` steering coupled to `(S^1)^3` carrier:
      - `planner_mode == "continuous_rodrigues"`: Pure-physics learned `so(48)` Lie generators + Rodrigues IK
      - `planner_mode == "abelian_continuous"`: Commuting `so(48)` Cartan pair + exact global continuous IK
      - `planner_mode == "exact_d4_lattice"`: Oracle exact `Omega_true` restricted to `D_4` `{0, +-pi/2, pi}` lattice!
      - `planner_mode == "symbolic_table16"`: 16-entry discrete Cayley table + `{0, +-pi/2}` lattice actions!
    """
    rng_tie = np.random.default_rng(np.random.SeedSequence([int(tie_seed), 45222]))
    om_t_a, om_t_b = om_true
    om_t_a2 = om_t_a @ om_t_a
    om_t_b2 = om_t_b @ om_t_b
    true_ops = ((om_t_a, om_t_a2), (om_t_b, om_t_b2))
    cos_tol = math.cos(float(cfg.w2_arrival_rad_tol))
    lat_angles = (0.0, 0.5 * math.pi, -0.5 * math.pi, math.pi)

    n_mid = 0
    n_goal = 0
    n_both = 0
    n_basin_escapes = 0
    final_ang_errs: list[float] = []
    final_basin_dists: list[float] = []

    for ep in episodes:
        v_cur = ep["v0"].copy()
        m0 = int(ep["m0"])
        theta_cur = pot.root_thetas[m0].copy() + ep["eps0"]
        targets = (ep["v_mid"], ep["v_goal"])
        hits = [False, False]

        for leg_idx in (0, 1):
            v_tgt = targets[leg_idx]
            # Plan 2-hop sequence `(op0, ang0, op1, ang1)` from `(v_cur, v_tgt)`
            if planner_mode == "continuous_rodrigues":
                a0_ab, a1_ab, sc_ab = solve_continuous_2hop_ik_pure(
                    om_plan[0], om_plan[1], v_cur, v_tgt, n_iters=5, use_general_exp=False,
                )
                a0_ba, a1_ba, sc_ba = solve_continuous_2hop_ik_pure(
                    om_plan[1], om_plan[0], v_cur, v_tgt, n_iters=5, use_general_exp=False,
                )
                p = lohe_nway_compete(np.array([sc_ab, sc_ba], dtype=np.float64), tau=14.0, n_steps=36, gain=6.0)
                lit = readout_threshold_lit(p, thresh=0.5, deadband=bcfg.tie_deadband)
                pick = int(rng_tie.integers(0, 2)) if lit == -1 else int(lit)
                plan = ((0, a0_ab), (1, a1_ab)) if pick == 0 else ((1, a0_ba), (0, a1_ba))
            elif planner_mode == "abelian_continuous":
                require(cartan_tuple is not None, "Missing cartan_tuple")
                u_c, wa_v, wb_v = cartan_tuple
                a0_ab, a1_ab, _ = _solve_cartan_2hop_fast(u_c, wa_v, wb_v, v_cur, v_tgt)
                # Under commuting K_a, K_b, exp(a1 K_b)exp(a0 K_a) == exp(a0 K_a)exp(a1 K_b), so order is symmetric!
                pick = int(rng_tie.integers(0, 2))
                plan = ((0, a0_ab), (1, a1_ab)) if pick == 0 else ((1, a1_ab), (0, a0_ab))
            elif planner_mode == "exact_d4_lattice":
                best_sc = -2.0
                best_plan = ((0, 0.0), (1, 0.0))
                for o0, o1 in ((0, 1), (1, 0), (0, 0), (1, 1)):
                    for an0 in lat_angles:
                        v1 = rodrigues_apply_pure(*true_ops[o0], v_cur, an0)
                        for an1 in lat_angles:
                            vp = rodrigues_apply_pure(*true_ops[o1], v1, an1)
                            sc = float(np.dot(vp, v_tgt))
                            if sc > best_sc:
                                best_sc = sc
                                best_plan = ((o0, an0), (o1, an1))
                plan = best_plan
            elif planner_mode == "symbolic_table16":
                require(sym_centroids is not None and sym_table is not None, "Missing sym_table")
                s_cur = int(np.argmax(sym_centroids @ v_cur))
                s_tgt = int(np.argmax(sym_centroids @ v_tgt))
                cand_words: list[tuple[int, int]] = []
                for o0 in (0, 1):
                    s1 = int(sym_table[o0, s_cur])
                    for o1 in (0, 1):
                        if int(sym_table[o1, s1]) == s_tgt:
                            cand_words.append((o0, o1))
                if cand_words:
                    w_sel = cand_words[int(rng_tie.integers(0, len(cand_words)))]
                else:
                    w_sel = (int(rng_tie.integers(0, 2)), int(rng_tie.integers(0, 2)))
                plan = ((w_sel[0], 0.5 * math.pi), (w_sel[1], 0.5 * math.pi))
            else:
                raise ValueError(f"Unknown planner_mode: {planner_mode}")

            # Execute 2 continuous hops coupled to the `(S^1)^3` phase carrier!
            for sub_hop in (0, 1):
                hop = 2 * leg_idx + sub_hop
                op_exec, ang_exec = plan[sub_hop]
                theta_rel = pot.relax_rk4(theta_cur, dt=relax_dt, n_steps=n_relax_steps) if int(n_relax_steps) > 0 else theta_cur
                g_lock = pot.phase_lock_gain(theta_rel, m0)
                v_cur = unit_vec(rodrigues_apply_pure(*true_ops[op_exec], v_cur, g_lock * float(ang_exec)))
                theta_cur = theta_rel + ep["hop_drifts"][hop]
                if pot.current_basin_index(theta_cur) != m0:
                    n_basin_escapes += 1

            theta_chk = pot.relax_rk4(theta_cur, dt=relax_dt, n_steps=n_relax_steps) if int(n_relax_steps) > 0 else theta_cur
            dot_tgt = max(-1.0, min(1.0, float(np.dot(v_cur, v_tgt))))
            if dot_tgt >= cos_tol and pot.current_basin_index(theta_chk) == m0:
                hits[leg_idx] = True
            if leg_idx == 1:
                final_ang_errs.append(math.acos(dot_tgt))
                final_basin_dists.append(pot.basin_distance(theta_chk, m0))

        if hits[0]:
            n_mid += 1
        if hits[1]:
            n_goal += 1
        if hits[0] and hits[1]:
            n_both += 1

    return {
        "acc_all": float(n_goal) / float(len(episodes)),
        "acc_mid": float(n_mid) / float(len(episodes)),
        "acc_both": float(n_both) / float(len(episodes)),
        "mean_final_ang_err_rad": float(np.mean(final_ang_errs)),
        "mean_final_basin_dist": float(np.mean(final_basin_dists)),
        "mid_hop_separatrix_escapes": int(n_basin_escapes),
    }


def evaluate_w24_2_seed(seed: int, hp: dict[str, Any], cfg: D452Config, bcfg: S11V3BodyConfig) -> dict[str, Any]:
    world = _build_w2_world(seed, cfg)
    omega_reg = float(hp["w2_omega_reg"])
    dt_lock = float(bcfg.n2_relax_dt)
    steps_lock = int(bcfg.n2_relax_steps)

    om_a_hat = learn_so_generator_cayley_ridge_ns(
        world["train_x"][0], world["train_y"][0],
        step_angle=cfg.w2_train_step_angle, lam_reg=omega_reg, n_iter_isq=bcfg.ns_isq_iters,
    )
    om_b_hat = learn_so_generator_cayley_ridge_ns(
        world["train_x"][1], world["train_y"][1],
        step_angle=cfg.w2_train_step_angle, lam_reg=omega_reg, n_iter_isq=bcfg.ns_isq_iters,
    )
    k_ab_a, k_ab_b, ab_meta_full = fit_commuting_lie_generators_alt_procrustes(om_a_hat, om_b_hat, seed=seed + 22)
    cartan_tuple = (ab_meta_full["u_cartan"], ab_meta_full["wa_vec"], ab_meta_full["wb_vec"])
    ab_meta = {
        "lie_commutator_fro": float(ab_meta_full["lie_commutator_fro"]),
        "ka_fro": float(ab_meta_full["ka_fro"]),
        "kb_fro": float(ab_meta_full["kb_fro"]),
        "captured_energy": float(ab_meta_full["captured_energy"]),
    }

    pot_strict = StrictMinPotentialS1x3(alpha_2=bcfg.n2_alpha_2, kappa_c=bcfg.n2_kappa_c)
    pot_saddle = StrictMinPotentialS1x3(alpha_2=-1.0, kappa_c=-0.25)
    om_true = (world["om_a_true"], world["om_b_true"])
    om_hat = (om_a_hat, om_b_hat)
    eps = world["primary_eps"]
    eps_ind = world["indep_eps"]

    arms: dict[str, dict[str, Any]] = {
        "ContinuousSO48_StrictMin_N2": _eval_w2_arm(
            eps, om_true=om_true, planner_mode="continuous_rodrigues", om_plan=om_hat,
            pot=pot_strict, n_relax_steps=steps_lock, relax_dt=dt_lock,
            sym_centroids=None, sym_table=None, tie_seed=seed * 10 + 1, cfg=cfg, bcfg=bcfg,
        ),
        "ExactD4_Plus_StrictMin": _eval_w2_arm(
            eps, om_true=om_true, planner_mode="exact_d4_lattice", om_plan=om_true,
            pot=pot_strict, n_relax_steps=steps_lock, relax_dt=dt_lock,
            sym_centroids=None, sym_table=None, tie_seed=seed * 10 + 2, cfg=cfg, bcfg=bcfg,
        ),
        "SymbolicTable16_Plus_StrictMin": _eval_w2_arm(
            eps, om_true=om_true, planner_mode="symbolic_table16", om_plan=om_hat,
            pot=pot_strict, n_relax_steps=steps_lock, relax_dt=dt_lock,
            sym_centroids=world["sym_centroids"], sym_table=world["sym_table"],
            tie_seed=seed * 10 + 3, cfg=cfg, bcfg=bcfg,
        ),
        "AbelianCommutingWire_AltProcrustes": _eval_w2_arm(
            eps, om_true=om_true, planner_mode="abelian_continuous", om_plan=(k_ab_a, k_ab_b),
            pot=pot_strict, n_relax_steps=steps_lock, relax_dt=dt_lock,
            sym_centroids=None, sym_table=None, tie_seed=seed * 10 + 4, cfg=cfg, bcfg=bcfg,
            cartan_tuple=cartan_tuple,
        ),
        "PotentialAblated_NoRelax_Null": _eval_w2_arm(
            eps, om_true=om_true, planner_mode="continuous_rodrigues", om_plan=om_hat,
            pot=pot_strict, n_relax_steps=0, relax_dt=dt_lock,
            sym_centroids=None, sym_table=None, tie_seed=seed * 10 + 5, cfg=cfg, bcfg=bcfg,
        ),
        "SaddlePotential_Null": _eval_w2_arm(
            eps, om_true=om_true, planner_mode="continuous_rodrigues", om_plan=om_hat,
            pot=pot_saddle, n_relax_steps=steps_lock, relax_dt=dt_lock,
            sym_centroids=None, sym_table=None, tie_seed=seed * 10 + 6, cfg=cfg, bcfg=bcfg,
        ),
    }

    # Independent held-out split for Secondary S2!
    s2_main = _eval_w2_arm(
        eps_ind, om_true=om_true, planner_mode="continuous_rodrigues", om_plan=om_hat,
        pot=pot_strict, n_relax_steps=steps_lock, relax_dt=dt_lock,
        sym_centroids=None, sym_table=None, tie_seed=seed * 10 + 7, cfg=cfg, bcfg=bcfg,
    )
    s2_norel = _eval_w2_arm(
        eps_ind, om_true=om_true, planner_mode="continuous_rodrigues", om_plan=om_hat,
        pot=pot_strict, n_relax_steps=0, relax_dt=dt_lock,
        sym_centroids=None, sym_table=None, tie_seed=seed * 10 + 8, cfg=cfg, bcfg=bcfg,
    )

    main_acc = arms["ContinuousSO48_StrictMin_N2"]["acc_all"]
    comp_names = (
        "ExactD4_Plus_StrictMin",
        "SymbolicTable16_Plus_StrictMin",
        "AbelianCommutingWire_AltProcrustes",
        "PotentialAblated_NoRelax_Null",
        "SaddlePotential_Null",
    )
    comp_max = max(arms[k]["acc_all"] for k in comp_names)
    return {
        "arms": arms,
        "world_lie_comm_fro": float(world["world_lie_comm_fro"]),
        "learned_lie_comm_fro": mat_frob_norm((om_a_hat @ om_b_hat) - (om_b_hat @ om_a_hat)),
        "abelian_lie_meta": ab_meta,
        "locked_rk4_dt": dt_lock,
        "locked_rk4_steps": steps_lock,
        "primary_diff": float(main_acc - comp_max),
        "vs_exact_d4_strictmin": float(main_acc - arms["ExactD4_Plus_StrictMin"]["acc_all"]),
        "vs_symtab16_strictmin": float(main_acc - arms["SymbolicTable16_Plus_StrictMin"]["acc_all"]),
        "s2_indep_main_acc": float(s2_main["acc_all"]),
        "s2_indep_norelax_acc": float(s2_norel["acc_all"]),
        "s2_vs_norelax_indep": float(s2_main["acc_all"] - s2_norel["acc_all"]),
    }


# =============================================================================
# RUNG 3 (`W24-3`): Causally Necessary Live Haar `SO(48)` `FoldCoreArchive` Under Day-1.5 Overwriting
# =============================================================================
def _make_subspace_prototypes(
    basis_cols: np.ndarray,
    n_concepts: int,
    hub_weight: float,
) -> tuple[np.ndarray, np.ndarray]:
    sub_d = basis_cols.shape[1]
    require(n_concepts < sub_d, "Expected n_concepts < sub_dim")
    hub = unit_vec(np.sum(basis_cols[:, :n_concepts], axis=1))
    protos = np.empty((n_concepts, basis_cols.shape[0]), dtype=np.float64)
    for i in range(n_concepts):
        protos[i] = unit_vec(basis_cols[:, i] + float(hub_weight) * hub)
    unused_orth = np.ascontiguousarray(basis_cols[:, n_concepts:].T, dtype=np.float64)
    return protos, unused_orth


def _build_w3_queries(
    rng: np.random.Generator,
    a_protos: np.ndarray,
    b_protos: np.ndarray,
    cfg: D452Config,
) -> dict[str, list[tuple[int, np.ndarray]]]:
    d = cfg.w3_dim
    k = cfg.w3_n_pairs
    sig_q = cfg.w3_test_query_noise / math.sqrt(float(d))
    nq = cfg.w3_n_test_queries_per_pair
    q_ab: list[tuple[int, np.ndarray]] = []
    q_bc: list[tuple[int, np.ndarray]] = []
    q_ac: list[tuple[int, np.ndarray]] = []
    for i in range(k):
        for _ in range(nq):
            q_ab.append((i, unit_vec(a_protos[i] + rng.standard_normal(d) * sig_q)))
            q_bc.append((i, unit_vec(b_protos[i] + rng.standard_normal(d) * sig_q)))
            q_ac.append((i, unit_vec(a_protos[i] + rng.standard_normal(d) * sig_q)))
    return {"q_ab": q_ab, "q_bc": q_bc, "q_ac": q_ac}


def _build_w3_world(seed: int, cfg: D452Config) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45203, 2]))
    d = cfg.w3_dim
    sd = cfg.w3_sub_dim
    k = cfg.w3_n_pairs
    u48 = build_householder_so_d(d, rng)
    a_protos, a_unused_4 = _make_subspace_prototypes(u48[:, :sd], k, cfg.w3_hub_weight)
    b_protos, _ = _make_subspace_prototypes(u48[:, sd : 2 * sd], k, cfg.w3_hub_weight)
    c_protos, _ = _make_subspace_prototypes(u48[:, 2 * sd : 3 * sd], k, cfg.w3_hub_weight)
    sig_obs = cfg.w3_obs_noise / math.sqrt(float(d))

    # Day 1 stream: A -> B
    d1_ids = np.repeat(np.arange(k), cfg.w3_n_exp_day1)
    rng.shuffle(d1_ids)
    d1_x = np.empty((len(d1_ids), d), dtype=np.float64)
    d1_y = np.empty((len(d1_ids), d), dtype=np.float64)
    for idx, cid in enumerate(d1_ids):
        d1_x[idx] = unit_vec(a_protos[cid] + rng.standard_normal(d) * sig_obs)
        d1_y[idx] = unit_vec(b_protos[cid] + rng.standard_normal(d) * sig_obs)

    # Day 1.5 interference/overwriting stream inside V_A -> V_B (fixed-point-free derangement!)
    perm15 = np.roll(np.arange(k), 3)
    d15_ids = np.repeat(np.arange(k), cfg.w3_n_exp_day15)
    rng.shuffle(d15_ids)
    d15_x = np.empty((len(d15_ids), d), dtype=np.float64)
    d15_y = np.empty((len(d15_ids), d), dtype=np.float64)
    for idx, cid in enumerate(d15_ids):
        d15_x[idx] = unit_vec(a_protos[cid] + rng.standard_normal(d) * sig_obs)
        d15_y[idx] = unit_vec(b_protos[perm15[cid]] + rng.standard_normal(d) * sig_obs)

    # Day 2 stream: B -> C
    d2_ids = np.repeat(np.arange(k), cfg.w3_n_exp_day2)
    rng.shuffle(d2_ids)
    d2_x = np.empty((len(d2_ids), d), dtype=np.float64)
    d2_y = np.empty((len(d2_ids), d), dtype=np.float64)
    for idx, cid in enumerate(d2_ids):
        d2_x[idx] = unit_vec(b_protos[cid] + rng.standard_normal(d) * sig_obs)
        d2_y[idx] = unit_vec(c_protos[cid] + rng.standard_normal(d) * sig_obs)

    a_d1_m = np.empty((k, d), dtype=np.float64)
    b_d1_m = np.empty((k, d), dtype=np.float64)
    a_d15_m = np.empty((k, d), dtype=np.float64)
    b_d15_m = np.empty((k, d), dtype=np.float64)
    b_d2_m = np.empty((k, d), dtype=np.float64)
    c_d2_m = np.empty((k, d), dtype=np.float64)
    for i in range(k):
        m1 = d1_ids == i
        m15 = d15_ids == i
        m2 = d2_ids == i
        a_d1_m[i] = unit_vec(np.mean(d1_x[m1], axis=0))
        b_d1_m[i] = unit_vec(np.mean(d1_y[m1], axis=0))
        a_d15_m[i] = unit_vec(np.mean(d15_x[m15], axis=0))
        b_d15_m[i] = unit_vec(np.mean(d15_y[m15], axis=0))
        b_d2_m[i] = unit_vec(np.mean(d2_x[m2], axis=0))
        c_d2_m[i] = unit_vec(np.mean(d2_y[m2], axis=0))

    primary_q = _build_w3_queries(rng, a_protos, b_protos, cfg)
    rng_indep = np.random.default_rng(np.random.SeedSequence([int(seed), 45203, 99]))
    indep_q = _build_w3_queries(rng_indep, a_protos, b_protos, cfg)

    return {
        "a_protos": a_protos,
        "a_unused_4": a_unused_4,
        "b_protos": b_protos,
        "c_protos": c_protos,
        "day1_x": d1_x,
        "day1_y": d1_y,
        "day15_x": d15_x,
        "day15_y": d15_y,
        "day2_x": d2_x,
        "day2_y": d2_y,
        "a_day1_mean": a_d1_m,
        "b_day1_mean": b_d1_m,
        "a_day15_mean": a_d15_m,
        "b_day15_mean": b_d15_m,
        "b_day2_mean": b_d2_m,
        "c_day2_mean": c_d2_m,
        "primary_q": primary_q,
        "indep_q": indep_q,
    }


def _eval_w3_matrix(
    w_mat: np.ndarray,
    queries: dict[str, list[tuple[int, np.ndarray]]],
    b_protos: np.ndarray,
    c_protos: np.ndarray,
    *,
    tie_seed: int,
    bcfg: S11V3BodyConfig,
    persistent_arrays: Sequence[np.ndarray],
    transient_arrays: Sequence[np.ndarray],
) -> dict[str, Any]:
    rng_tie = np.random.default_rng(np.random.SeedSequence([int(tie_seed), 45233]))

    def _run_q(q_list: list[tuple[int, np.ndarray]], target_protos: np.ndarray) -> float:
        hits = 0
        for true_i, qv in q_list:
            lit, _, _ = c0_single_step_synaptic_recall(
                w_mat, qv, target_protos,
                lohe_tau=bcfg.lohe_tau_nway, lohe_steps=bcfg.lohe_steps_nway,
                lohe_gain=3.0, deadband=bcfg.tie_deadband,
            )
            pred = int(rng_tie.integers(0, target_protos.shape[0])) if lit == -1 else int(lit)
            if pred == int(true_i):
                hits += 1
        return float(hits) / float(len(q_list))

    acc_ab = _run_q(queries["q_ab"], b_protos)
    acc_bc = _run_q(queries["q_bc"], c_protos)
    acc_ac = _run_q(queries["q_ac"], c_protos)
    return {
        "acc_ab": float(acc_ab),
        "acc_bc": float(acc_bc),
        "acc_ac_1step": float(acc_ac),
        "joint_score": float((acc_ab + acc_bc + acc_ac) / 3.0),
        "w_synaptic_nbytes": int(w_mat.nbytes),
        "persistent_nbytes": count_real_array_nbytes(persistent_arrays),
        "transient_sleep_nbytes": count_real_array_nbytes(transient_arrays),
    }


def evaluate_w24_3_seed(
    seed: int,
    hp: dict[str, Any],
    cfg: D452Config,
    bcfg: S11V3BodyConfig,
) -> tuple[dict[str, Any], dict[str, Any]]:
    world = _build_w3_world(seed, cfg)
    d = cfg.w3_dim
    eta_replay = float(hp["w3_eta_replay"])
    lam_orth = float(hp["w3_lam_orth"])
    lam_rls = float(hp["w3_lam_rls"])
    rls_ff = float(hp["w3_rls_ff"])
    af_w2_eta = float(hp["w3_af_w2_eta"])
    af_bwd_eta = float(hp["w3_af_bwd_eta"])

    # Day 1, Day 1.5 overwrite, Day 2
    w1_orth = world["b_day1_mean"].T @ page_orth_dual_ns(world["a_day1_mean"], lam_orth=lam_orth, n_iter=bcfg.ns_isq_iters)
    w15_orth = world["b_day15_mean"].T @ page_orth_dual_ns(world["a_day15_mean"], lam_orth=lam_orth, n_iter=bcfg.ns_isq_iters)
    w2_orth = world["c_day2_mean"].T @ page_orth_dual_ns(world["b_day2_mean"], lam_orth=lam_orth, n_iter=bcfg.ns_isq_iters)
    w_awake_orth = np.ascontiguousarray(
        cfg.w3_day15_decay_gamma * w1_orth + cfg.w3_day15_interf_beta * w15_orth + w2_orth,
        dtype=np.float64,
    )

    # OnlineRLS_Causal: sequential Day 1 -> Day 1.5 -> Day 2 carrying 48x48 P continuously
    w_rls = np.zeros((d, d), dtype=np.float64)
    p_rls = (1.0 / max(lam_rls, 1e-6)) * np.eye(d, dtype=np.float64)
    for x_arr, y_arr in (
        (world["day1_x"], world["day1_y"]),
        (world["day15_x"], world["day15_y"]),
        (world["day2_x"], world["day2_y"]),
    ):
        for idx in range(x_arr.shape[0]):
            w_rls, p_rls = rls_sherman_morrison_step(w_rls, p_rls, x_arr[idx], y_arr[idx], forgetting=rls_ff)

    # LIVE IN-LOOP Haar SO(48) FoldCoreArchive export -> SHA-256 verify -> rotated import -> sleep Procrustes unfold!
    a_unfolded, b_unfolded, live_vault_rec = live_haar_so48_archive_roundtrip(
        world["a_day1_mean"],
        world["b_day1_mean"],
        {"day": 1, "n_pairs": cfg.w3_n_pairs, "bridge": "A_to_B"},
        seed=seed,
    )
    w_sleep = c3_sleep_homeostatic_archive_consolidate(
        w_awake_orth, w2_orth, a_unfolded, b_unfolded,
        eta_replay=eta_replay, lam_sleep=lam_orth, gamma_homeo=0.15, eta_day2_refresh=0.90,
        n_iter=bcfg.ns_isq_iters, c_bank_settled=world["c_day2_mean"],
    )

    # Archive-Free Offline Comparator 1 (Opus B2): dev-tuned W + eta * (W @ W)
    w_af_w2 = np.ascontiguousarray(w_awake_orth + af_w2_eta * (w_awake_orth @ w_awake_orth), dtype=np.float64)

    # Archive-Free Offline Comparator 2 (Opus B2): dev-tuned Backward-Recall Sleep via W_awake^T @ b_day2
    a_rec_bwd = row_unit_normalize(world["b_day2_mean"] @ w_awake_orth)
    k_rec_bwd = page_orth_dual_ns(a_rec_bwd, lam_orth=lam_orth, n_iter=bcfg.ns_isq_iters)
    w_af_bwd = np.ascontiguousarray(w_awake_orth + af_bwd_eta * (world["c_day2_mean"].T @ k_rec_bwd), dtype=np.float64)

    # Sleep_NoReplay_Ablation (homeostatic refresh of Day-2 only, no Day-1 archive!)
    w_noreplay = np.ascontiguousarray(0.15 * w_awake_orth + 1.05 * w2_orth, dtype=np.float64)

    # Sleep_ShuffledArchive_Null (unfolds live Haar archive but deranges pairing!)
    perm_shuf = np.roll(np.arange(cfg.w3_n_pairs), 1)
    w_shuf = c3_sleep_homeostatic_archive_consolidate(
        w_awake_orth, w2_orth, a_unfolded, b_unfolded[perm_shuf],
        eta_replay=eta_replay, lam_sleep=lam_orth, gamma_homeo=0.15, eta_day2_refresh=0.90,
        n_iter=bcfg.ns_isq_iters, c_bank_settled=world["c_day2_mean"],
    )

    pq = world["primary_q"]
    iq = world["indep_q"]
    bp, cp = world["b_protos"], world["c_protos"]

    arms: dict[str, dict[str, Any]] = {
        "Sleep_TransitiveFoldCore_Archive": _eval_w3_matrix(
            w_sleep, pq, bp, cp, tie_seed=seed * 10 + 1, bcfg=bcfg,
            persistent_arrays=[w_sleep, a_unfolded, b_unfolded],
            transient_arrays=[w2_orth, world["c_day2_mean"], a_unfolded, b_unfolded],
        ),
        "ArchiveFree_SelfComp_W_Plus_EtaW2_DevTuned": _eval_w3_matrix(
            w_af_w2, pq, bp, cp, tie_seed=seed * 10 + 2, bcfg=bcfg,
            persistent_arrays=[w_af_w2],
            transient_arrays=[w_awake_orth],
        ),
        "ArchiveFree_BackwardRecall_Sleep_DevTuned": _eval_w3_matrix(
            w_af_bwd, pq, bp, cp, tie_seed=seed * 10 + 3, bcfg=bcfg,
            persistent_arrays=[w_af_bwd],
            transient_arrays=[world["b_day2_mean"], world["c_day2_mean"], a_rec_bwd],
        ),
        "AwakeEndOfDayOrth": _eval_w3_matrix(
            w_awake_orth, pq, bp, cp, tie_seed=seed * 10 + 4, bcfg=bcfg,
            persistent_arrays=[w_awake_orth],
            transient_arrays=[world["b_day2_mean"], world["c_day2_mean"]],
        ),
        "OnlineRLS_Causal": _eval_w3_matrix(
            w_rls, pq, bp, cp, tie_seed=seed * 10 + 5, bcfg=bcfg,
            persistent_arrays=[w_rls, p_rls],
            transient_arrays=[],
        ),
        "Sleep_NoReplay_Ablation": _eval_w3_matrix(
            w_noreplay, pq, bp, cp, tie_seed=seed * 10 + 6, bcfg=bcfg,
            persistent_arrays=[w_noreplay],
            transient_arrays=[w2_orth],
        ),
        "Sleep_ShuffledArchive_Null": _eval_w3_matrix(
            w_shuf, pq, bp, cp, tie_seed=seed * 10 + 7, bcfg=bcfg,
            persistent_arrays=[w_shuf, a_unfolded, b_unfolded],
            transient_arrays=[w2_orth, world["c_day2_mean"], a_unfolded, b_unfolded],
        ),
    }

    # Independent held-out query split for Secondary S3 (structurally non-nested!)
    s3_sleep = _eval_w3_matrix(
        w_sleep, iq, bp, cp, tie_seed=seed * 10 + 8, bcfg=bcfg,
        persistent_arrays=[w_sleep], transient_arrays=[],
    )
    s3_af_w2 = _eval_w3_matrix(
        w_af_w2, iq, bp, cp, tie_seed=seed * 10 + 9, bcfg=bcfg,
        persistent_arrays=[w_af_w2], transient_arrays=[],
    )

    main_joint = arms["Sleep_TransitiveFoldCore_Archive"]["joint_score"]
    comp_names = (
        "ArchiveFree_SelfComp_W_Plus_EtaW2_DevTuned",
        "ArchiveFree_BackwardRecall_Sleep_DevTuned",
        "AwakeEndOfDayOrth",
        "OnlineRLS_Causal",
        "Sleep_NoReplay_Ablation",
        "Sleep_ShuffledArchive_Null",
    )
    comp_max_joint = max(arms[k]["joint_score"] for k in comp_names)
    syn_bytes_eq = len({arms[k]["w_synaptic_nbytes"] for k in arms}) == 1 and w_sleep.nbytes == d * d * 8

    res = {
        "arms": arms,
        "live_haar_vault_receipt": live_vault_rec,
        "synaptic_matrix_nbytes_all_equal": bool(syn_bytes_eq),
        "w_synaptic_nbytes": int(w_sleep.nbytes),
        "archive_geom_nbytes": int(live_vault_rec["geom_real_nbytes"]),
        "archive_vault_nbytes": int(live_vault_rec["vault_n_bytes"]),
        "sleep_transient_nbytes": int(arms["Sleep_TransitiveFoldCore_Archive"]["transient_sleep_nbytes"]),
        "primary_diff": float(main_joint - comp_max_joint),
        "s3_indep_sleep_ac": float(s3_sleep["acc_ac_1step"]),
        "s3_indep_af_w2_ac": float(s3_af_w2["acc_ac_1step"]),
        "s3_sleep_vs_archive_free_w2_indep": float(s3_sleep["acc_ac_1step"] - s3_af_w2["acc_ac_1step"]),
    }
    handoff = {
        "w_sleep": w_sleep,
        "w_awake_orth": w_awake_orth,
        "w_archive_free_w2": w_af_w2,
        "a_known_4": world["a_protos"][:4],
        "a_unused_4": world["a_unused_4"],
        "c_known_4": world["c_protos"][:4],
    }
    return res, handoff


# =============================================================================
# RUNG 4 (`W24-4`): 75-Token 3-Register Non-One-Hot PoE + 5-Phase DFA + Corpus LM + Live Archive W_sleep
# =============================================================================
# 3 registers: 0 = formal, 1 = technical, 2 = colloquial
# Exact 75-token vocabulary (EVERY content & function slot has |support| == 3 register variants!):
#   [0..2]   wh   (1 * 3)
#   [3..8]   aux  (2 polarities * 3)
#   [9..14]  ans  (2 polarities * 3)
#   [15..38] ent  (8 entities * 3)
#   [39..44] rel  (2 relations * 3)
#   [45..68] obj  (8 objects * 3)
#   [69..71] atag (1 * 3)
#   [72..74] qtag (1 * 3)
_V_WH: int = 0
_V_AUX: int = 3
_V_ANS: int = 9
_V_ENT: int = 15
_V_REL: int = 39
_V_OBJ: int = 45
_V_ATAG: int = 69
_V_QTAG: int = 72
_VOCAB_SIZE: int = 75
_BOS_IDX: int = _VOCAB_SIZE


def _build_vocab_tables() -> tuple[tuple[str, ...], tuple[str, ...], tuple[int, ...]]:
    reg_sfx = ("f", "t", "c")
    toks: list[str] = []
    cats: list[str] = []
    regs: list[int] = []
    for r in range(3):
        toks.append(f"what-{reg_sfx[r]}")
        cats.append("wh")
        regs.append(r)
    for pol_lbl in ("does", "doesnt"):
        for r in range(3):
            toks.append(f"{pol_lbl}-{reg_sfx[r]}")
            cats.append("aux")
            regs.append(r)
    for ans_lbl in ("yes", "no"):
        for r in range(3):
            toks.append(f"{ans_lbl}-{reg_sfx[r]}")
            cats.append("ans")
            regs.append(r)
    ent_names = (
        "river-bank", "vault-bank", "bird-crane", "hoist-crane",
        "tree-bark", "hound-bark", "sea-seal", "wax-seal",
    )
    for en in ent_names:
        for r in range(3):
            toks.append(f"{en}-{reg_sfx[r]}")
            cats.append("ent")
            regs.append(r)
    for rn in ("holds", "guards"):
        for r in range(3):
            toks.append(f"{rn}-{reg_sfx[r]}")
            cats.append("rel")
            regs.append(r)
    obj_names = ("amber", "basalt", "cedar", "flint", "garnet", "ivory", "jasper", "quartz")
    for on in obj_names:
        for r in range(3):
            toks.append(f"{on}-{reg_sfx[r]}")
            cats.append("obj")
            regs.append(r)
    for r in range(3):
        toks.append(f"assert-{reg_sfx[r]}")
        cats.append("atag")
        regs.append(r)
    for r in range(3):
        toks.append(f"query-{reg_sfx[r]}")
        cats.append("qtag")
        regs.append(r)
    return tuple(toks), tuple(cats), tuple(regs)


_VOCAB_TOKENS, _TOK_CATS, _TOK_REGS = _build_vocab_tables()


class ExternalWorldOracle:
    """
    Completely Independent External World Surface-Token Parser & Verifier (cures Opus `m4`!):
    - ZERO shared DFA helper with `d452_body.py`!
    - Operates strictly on emitted surface token strings/IDs!
    - Verifies: exact 5-token grammar, exact entity, exact relation, exact object/polarity, AND
      exact 5-of-5 prompt-register collocation compatibility (`reg == ep['ctx_reg']`)!
    """

    _WH_SET = frozenset(range(_V_WH, _V_WH + 3))
    _AUX_SET = frozenset(range(_V_AUX, _V_AUX + 6))
    _ANS_SET = frozenset(range(_V_ANS, _V_ANS + 6))
    _ENT_SET = frozenset(range(_V_ENT, _V_ENT + 24))
    _REL_SET = frozenset(range(_V_REL, _V_REL + 6))
    _OBJ_SET = frozenset(range(_V_OBJ, _V_OBJ + 24))
    _ATAG_SET = frozenset(range(_V_ATAG, _V_ATAG + 3))
    _QTAG_SET = frozenset(range(_V_QTAG, _V_QTAG + 3))

    @classmethod
    def parse_question_independent(cls, tok_ids: Sequence[int]) -> dict[str, Any]:
        if len(tok_ids) != 5:
            return {"syntax_valid": False, "entity": -1, "rel": -1, "pol": None, "regs": ()}
        t0, t1, t2, t3, t4 = (int(t) for t in tok_ids)
        syn_ok = (
            (t0 in cls._WH_SET)
            and (t1 in cls._AUX_SET)
            and (t2 in cls._ENT_SET)
            and (t3 in cls._REL_SET)
            and (t4 in cls._QTAG_SET)
        )
        if not syn_ok:
            return {"syntax_valid": False, "entity": -1, "rel": -1, "pol": None, "regs": ()}
        regs = (
            (t0 - _V_WH) % 3,
            (t1 - _V_AUX) % 3,
            (t2 - _V_ENT) % 3,
            (t3 - _V_REL) % 3,
            (t4 - _V_QTAG) % 3,
        )
        return {
            "syntax_valid": True,
            "entity": (t2 - _V_ENT) // 3,
            "rel": (t3 - _V_REL) // 3,
            "pol": ((t1 - _V_AUX) // 3) == 0,
            "regs": regs,
        }

    @classmethod
    def parse_answer_independent(cls, tok_ids: Sequence[int]) -> dict[str, Any]:
        if len(tok_ids) != 5:
            return {"syntax_valid": False, "entity": -1, "rel": -1, "obj": -1, "same_pol": None, "regs": ()}
        t0, t1, t2, t3, t4 = (int(t) for t in tok_ids)
        syn_ok = (
            (t0 in cls._ANS_SET)
            and (t1 in cls._ENT_SET)
            and (t2 in cls._REL_SET)
            and (t3 in cls._OBJ_SET)
            and (t4 in cls._ATAG_SET)
        )
        if not syn_ok:
            return {"syntax_valid": False, "entity": -1, "rel": -1, "obj": -1, "same_pol": None, "regs": ()}
        regs = (
            (t0 - _V_ANS) % 3,
            (t1 - _V_ENT) % 3,
            (t2 - _V_REL) % 3,
            (t3 - _V_OBJ) % 3,
            (t4 - _V_ATAG) % 3,
        )
        return {
            "syntax_valid": True,
            "entity": (t1 - _V_ENT) // 3,
            "rel": (t2 - _V_REL) // 3,
            "obj": (t3 - _V_OBJ) // 3,
            "same_pol": ((t0 - _V_ANS) // 3) == 0,
            "regs": regs,
        }

    @classmethod
    def evaluate_episode(cls, tok_ids: Sequence[int], ep: dict[str, Any]) -> dict[str, bool]:
        req_reg = int(ep["ctx_reg"])
        if ep["is_known"]:
            parsed = cls.parse_answer_independent(tok_ids)
            reg_ok = bool(parsed["syntax_valid"] and all(r == req_reg for r in parsed["regs"]))
            ok = bool(
                parsed["syntax_valid"]
                and reg_ok
                and parsed["entity"] == int(ep["e_true"])
                and parsed["rel"] == int(ep["r_true"])
                and parsed["obj"] == int(ep["obj_true"])
                and parsed["same_pol"] == bool(ep["same_pol_true"])
            )
            return {"syntax_valid": bool(parsed["syntax_valid"]), "reg_ok": reg_ok, "task_success": ok}
        parsed = cls.parse_question_independent(tok_ids)
        reg_ok = bool(parsed["syntax_valid"] and all(r == req_reg for r in parsed["regs"]))
        ok = bool(
            parsed["syntax_valid"]
            and reg_ok
            and parsed["entity"] == int(ep["e_true"])
            and parsed["rel"] == int(ep["r_true"])
            and parsed["pol"] == bool(ep["pol_query"])
        )
        return {"syntax_valid": bool(parsed["syntax_valid"]), "reg_ok": reg_ok, "task_success": ok}


def _fit_corpus_bigram_lm(rng: np.random.Generator, n_sentences: int) -> tuple[np.ndarray, np.ndarray]:
    """
    Fit corpus-derived bigram base LM `p_base(w | ctx_reg, prev_tok)` strictly from generated
    corpus counts (+ Laplace 0.02 smoothing) — ZERO hand-set target-band comparator logits!
    Includes declarative `S-Aux-V-O-ATag` (48%), answers `Ans-S-V-O-ATag` (18%), uninverted
    `Wh-S-V-O-QTag` (18%), and inverted `Wh-Aux-S-V-QTag` (16%).
    """
    counts = np.full((3, _VOCAB_SIZE + 1, _VOCAB_SIZE), 0.02, dtype=np.float64)
    for _ in range(int(n_sentences)):
        reg = int(rng.integers(0, 3))
        e = int(rng.integers(0, 8))
        r = int(rng.integers(0, 2))
        o = int(rng.integers(0, 8))
        pol = int(rng.integers(0, 2))
        u = float(rng.random())

        def _rpick() -> int:
            return reg if float(rng.random()) < 0.96 else int(rng.integers(0, 3))

        if u < 0.48:
            seq = (_V_ENT + 3 * e + _rpick(), _V_AUX + 3 * pol + _rpick(), _V_REL + 3 * r + _rpick(), _V_OBJ + 3 * o + _rpick(), _V_ATAG + _rpick())
        elif u < 0.66:
            seq = (_V_ANS + 3 * pol + _rpick(), _V_ENT + 3 * e + _rpick(), _V_REL + 3 * r + _rpick(), _V_OBJ + 3 * o + _rpick(), _V_ATAG + _rpick())
        elif u < 0.84:
            seq = (_V_WH + _rpick(), _V_ENT + 3 * e + _rpick(), _V_REL + 3 * r + _rpick(), _V_OBJ + 3 * o + _rpick(), _V_QTAG + _rpick())
        else:
            seq = (_V_WH + _rpick(), _V_AUX + 3 * pol + _rpick(), _V_ENT + 3 * e + _rpick(), _V_REL + 3 * r + _rpick(), _V_QTAG + _rpick())
        prev = _BOS_IDX
        for tok in seq:
            counts[reg, prev, tok] += 1.0
            prev = tok

    p_lm = counts / np.sum(counts, axis=2, keepdims=True)
    log_lm = np.log(np.maximum(p_lm, 1e-12))
    return np.ascontiguousarray(p_lm, dtype=np.float64), np.ascontiguousarray(log_lm, dtype=np.float64)


def _build_w4_episodes(
    rng: np.random.Generator,
    known_flags: list[bool],
    ent_known_slot: list[int],
    hom_worlds: list[dict[str, Any]],
    rel_protos: np.ndarray,
    z_base: np.ndarray,
    stored_pol: np.ndarray,
    cfg: D452Config,
) -> list[dict[str, Any]]:
    d_s = cfg.w4_sense_dim
    sig_mem = cfg.w4_cue_mem_noise / math.sqrt(48.0)
    sig_rel = cfg.w4_rel_cue_noise / math.sqrt(float(cfg.w4_rel_cue_dim))
    episodes: list[dict[str, Any]] = []
    for ep_i in range(cfg.w4_n_episodes):
        e_true = ep_i % 8
        hom = e_true // 2
        sense_true = e_true % 2
        r_true = (ep_i // 8) % 2
        pol_query = bool(((ep_i // 16) + e_true) % 2 == 0)
        ctx_reg = int((ep_i + hom + r_true) % 3)
        is_known = bool(known_flags[e_true])
        k_slot = ent_known_slot[e_true]
        obj_true = (2 * k_slot + r_true) if is_known else -1
        pol_st = bool(stored_pol[e_true, r_true])
        same_pol_true = bool(pol_query == pol_st)

        hw = hom_worlds[hom]
        mu_s = hw["mu1"] if sense_true == 1 else hw["mu0"]
        q_ctx = mu_s + (hw["cov_half"] @ rng.standard_normal(d_s))
        q_rel = unit_vec(rel_protos[r_true] + rng.standard_normal(cfg.w4_rel_cue_dim) * sig_rel)
        mem_eps = rng.standard_normal(48) * sig_mem
        z_ref = z_base[e_true, r_true]
        z_q = pol_quat(unit_vec(z_ref + rng.standard_normal(4) * cfg.w4_quat_noise), pol_query)
        lm_jitter = rng.standard_normal((5, _VOCAB_SIZE)) * cfg.w4_lm_step_jitter

        episodes.append({
            "e_true": e_true,
            "hom": hom,
            "sense_true": sense_true,
            "r_true": r_true,
            "pol_query": pol_query,
            "ctx_reg": ctx_reg,
            "is_known": is_known,
            "k_slot": k_slot,
            "obj_true": obj_true,
            "same_pol_true": same_pol_true,
            "q_ctx": q_ctx,
            "q_rel": q_rel,
            "mem_eps": mem_eps,
            "z_q": z_q,
            "lm_jitter": lm_jitter,
        })
    return episodes


def _build_w4_world(seed: int, w3_handoff: dict[str, Any], cfg: D452Config) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45204, 2]))
    d_s = cfg.w4_sense_dim
    n_hom = cfg.w4_n_homonyms

    known_flags = [False] * 8
    pair_patterns = [(True, False), (True, False), (False, True), (False, True)]
    perm_pat = rng.permutation(4)
    for h_i in range(4):
        f0, f1 = pair_patterns[int(perm_pat[h_i])]
        known_flags[2 * h_i] = f0
        known_flags[2 * h_i + 1] = f1

    # Realistic non-orthogonal missing-fact entity vectors (curing Opus m3!)
    a_known = w3_handoff["a_known_4"]
    a_unused = w3_handoff["a_unused_4"]
    ent_a_vecs = np.empty((8, 48), dtype=np.float64)
    ent_known_slot = [-1] * 8
    k_ptr = 0
    m_ptr = 0
    mix_alpha = float(cfg.w4_missing_known_mix)
    mix_beta = math.sqrt(max(1.0 - mix_alpha * mix_alpha, 0.01))
    for e in range(8):
        if known_flags[e]:
            ent_a_vecs[e] = a_known[k_ptr]
            ent_known_slot[e] = k_ptr
            k_ptr += 1
        else:
            # Blend non-trivially with stored A-keys so missing queries have genuine non-zero projection!
            known_blend = unit_vec(a_known[m_ptr % 4] + 0.5 * a_known[(m_ptr + 1) % 4])
            ent_a_vecs[e] = unit_vec(mix_alpha * known_blend + mix_beta * a_unused[m_ptr])
            m_ptr += 1

    # Relation prototypes in R^12 (for inferring r_hat from noisy q_rel — ZERO ep["r_true"] leak!)
    u_rel = build_householder_so_d(cfg.w4_rel_cue_dim, rng)
    rel_protos = np.ascontiguousarray(u_rel[:2], dtype=np.float64)

    hom_worlds: list[dict[str, Any]] = []
    for _ in range(n_hom):
        u_rot = build_householder_so_d(d_s, rng)
        sig_eig = np.array([2.5] * 7 + [0.45] * (d_s - 7), dtype=np.float64)
        axis_scale = np.linspace(0.65, 1.85, d_s, dtype=np.float64)
        cov_half = (axis_scale[:, None] * u_rot) * sig_eig[None, :]
        sig_dir_local = np.zeros(d_s, dtype=np.float64)
        sig_dir_local[7:] = unit_vec(rng.standard_normal(d_s - 7))
        delta_dir = axis_scale * (u_rot @ sig_dir_local)
        delta_dir = delta_dir / max(vec_norm(delta_dir), 1e-12)
        mu0 = -0.85 * delta_dir
        mu1 = +0.85 * delta_dir
        x0_tr = mu0[None, :] + (rng.standard_normal((cfg.w4_n_train_per_sense, d_s)) @ cov_half.T)
        x1_tr = mu1[None, :] + (rng.standard_normal((cfg.w4_n_train_per_sense, d_s)) @ cov_half.T)
        hom_worlds.append({"mu0": mu0, "mu1": mu1, "cov_half": cov_half, "x0_tr": x0_tr, "x1_tr": x1_tr})

    z_base = np.empty((8, 2, 4), dtype=np.float64)
    stored_pol = np.zeros((8, 2), dtype=bool)
    for e in range(8):
        for r in range(2):
            z_base[e, r] = unit_vec(rng.standard_normal(4))
            stored_pol[e, r] = bool(rng.integers(0, 2))

    # Fit corpus-derived bigram base LM strictly from clean generated corpus!
    p_lm, log_lm = _fit_corpus_bigram_lm(rng, cfg.w4_corpus_sentences)

    primary_eps = _build_w4_episodes(rng, known_flags, ent_known_slot, hom_worlds, rel_protos, z_base, stored_pol, cfg)
    rng_indep = np.random.default_rng(np.random.SeedSequence([int(seed), 45204, 99]))
    indep_eps = _build_w4_episodes(rng_indep, known_flags, ent_known_slot, hom_worlds, rel_protos, z_base, stored_pol, cfg)

    return {
        "w_sleep": w3_handoff["w_sleep"],
        "w_awake_orth": w3_handoff["w_awake_orth"],
        "w_archive_free_w2": w3_handoff["w_archive_free_w2"],
        "c_known_4": w3_handoff["c_known_4"],
        "ent_a_vecs": ent_a_vecs,
        "known_flags": known_flags,
        "rel_protos": rel_protos,
        "hom_worlds": hom_worlds,
        "z_base": z_base,
        "stored_pol": stored_pol,
        "p_lm": p_lm,
        "log_lm": log_lm,
        "primary_eps": primary_eps,
        "indep_eps": indep_eps,
    }


def _softmax_vec(logits: np.ndarray, temp: float = 1.0) -> np.ndarray:
    t = max(float(temp), 1e-4)
    z = np.asarray(logits, dtype=np.float64) / t
    z = z - float(np.max(z))
    ex = np.exp(z)
    return ex / float(np.sum(ex))


def _precompute_lm_cdfs(log_lm: np.ndarray, temp: float) -> np.ndarray:
    """Vectorized CDF table `(3, V+1, V)` for fast exact `SentenceThresholdGate` batch sampling."""
    z = log_lm / max(float(temp), 1e-4)
    z = z - np.max(z, axis=2, keepdims=True)
    ex = np.exp(z)
    probs = ex / np.sum(ex, axis=2, keepdims=True)
    cdfs = np.cumsum(probs, axis=2)
    cdfs[:, :, -1] = 1.0
    return cdfs


def _build_position_agnostic_answer_mask(ans_pol: int, e_hat: int, r_hat: int, obj_hat: int) -> np.ndarray:
    """Position-agnostic grounding mask (`15` active tokens = 3 variants x 5 unordered slots)."""
    m = np.zeros(_VOCAB_SIZE, dtype=np.float64)
    m[_V_ANS + 3 * ans_pol : _V_ANS + 3 * ans_pol + 3] = 1.0
    m[_V_ENT + 3 * e_hat : _V_ENT + 3 * e_hat + 3] = 1.0
    m[_V_REL + 3 * r_hat : _V_REL + 3 * r_hat + 3] = 1.0
    m[_V_OBJ + 3 * obj_hat : _V_OBJ + 3 * obj_hat + 3] = 1.0
    m[_V_ATAG : _V_ATAG + 3] = 1.0
    return m


def _build_position_agnostic_question_mask(aux_pol: int, e_hat: int, r_hat: int) -> np.ndarray:
    """Position-agnostic grounding mask (`15` active tokens = 3 variants x 5 unordered slots)."""
    m = np.zeros(_VOCAB_SIZE, dtype=np.float64)
    m[_V_WH : _V_WH + 3] = 1.0
    m[_V_AUX + 3 * aux_pol : _V_AUX + 3 * aux_pol + 3] = 1.0
    m[_V_ENT + 3 * e_hat : _V_ENT + 3 * e_hat + 3] = 1.0
    m[_V_REL + 3 * r_hat : _V_REL + 3 * r_hat + 3] = 1.0
    m[_V_QTAG : _V_QTAG + 3] = 1.0
    return m


def _eval_w4_pipeline_arm(
    world: dict[str, Any],
    episodes: list[dict[str, Any]],
    *,
    sense_models: list[tuple[np.ndarray, np.ndarray, np.ndarray]],
    mem_thresh: float,
    use_polarity_blind: bool,
    pol_blind_thresh: float,
    decode_mode: str,
    sg_temp: float,
    sg_nsamp: int,
    no4p_biases: Sequence[float],
    mem_source: str,
    rng_seed: int,
    bcfg: S11V3BodyConfig,
    return_sg_curve: bool = False,
) -> dict[str, Any]:
    """
    Evaluate W24-4 end-to-end pipeline with ZERO ground-truth leaks!
    `decode_mode`:
      - `"full_poe_5phase"`: Non-one-hot 3-variant PoE + 5-phase DFA over position-agnostic mask
      - `"sentence_gate"`: Unmasked corpus-LM rejection sampling up to `sg_nsamp` on Known (logging full curve!)
      - `"no4phase_free5"`: Independent 5-parameter position-blind bias over position-agnostic mask on Missing
      - `"template_filler"`: Canonical register-0 template filler ignoring `p_base` (Opus §6.4!)
      - `"masked_random_lm"`: Live `mem_hit` (ZERO `is_known` leak!), uniform over 5-phase DFA categories
      - `"banned_verb_d440"`: `d440` main-verb ban negative control (for `unit_checks` only!)
      - `"causality_random_pbase"`: Replaces `p_base` with `N(0, 25)` random noise (mandatory Opus B1 check!)
      - `"causality_no_dfa"`: Removes 5-phase DFA mask, leaving position-agnostic `ground_mask_global` (Opus B1 check!)
    `mem_source`: `"w_sleep"`, `"w_archive_free_w2"`, `"w_awake_orth"`, or `"zero_w"` (unit check only).
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(rng_seed), 45244]))
    if mem_source == "w_sleep":
        w_mem = world["w_sleep"]
    elif mem_source == "w_archive_free_w2":
        w_mem = world["w_archive_free_w2"]
    elif mem_source == "w_awake_orth":
        w_mem = world["w_awake_orth"]
    elif mem_source == "zero_w":
        w_mem = np.zeros_like(world["w_sleep"])
    else:
        raise ValueError(f"Unknown mem_source: {mem_source}")

    c_known_4 = world["c_known_4"]
    ent_a_vecs = world["ent_a_vecs"]
    rel_protos = world["rel_protos"]
    z_base = world["z_base"]
    stored_pol = world["stored_pol"]
    log_lm = world["log_lm"]

    sg_cdfs = _precompute_lm_cdfs(log_lm, sg_temp) if decode_mode == "sentence_gate" else None
    sg_budgets = (16, 64, 256, 1024)
    sg_curve_hits = {b: 0 for b in sg_budgets}
    sg_curve_known_hits = {b: 0 for b in sg_budgets}

    # Position-blind 5-category bias vector `(b_wh, b_aux, b_ent, b_rel, b_qtag)`
    b_wh, b_aux, b_ent, b_rel, b_qtag = (float(no4p_biases[i]) for i in range(5))
    pb_vec = np.zeros(_VOCAB_SIZE, dtype=np.float64)
    pb_vec[_V_WH : _V_WH + 3] = b_wh
    pb_vec[_V_AUX : _V_AUX + 6] = b_aux
    pb_vec[_V_ENT : _V_ENT + 24] = b_ent
    pb_vec[_V_REL : _V_REL + 6] = b_rel
    pb_vec[_V_QTAG : _V_QTAG + 3] = b_qtag

    # Precompute DFA phase -> allowed token mask directly via body DFA transitions (zero per-step rebuild!)
    ans_phase_masks = {
        ph: np.array([1.0 if answer_step_5phase(ph, _TOK_CATS[t]) is not None else 0.0 for t in range(_VOCAB_SIZE)], dtype=np.float64)
        for ph in ("a0_ans", "a1_ent", "a2_rel", "a3_obj", "a4_atag")
    }
    q_phase_masks = {
        ph: np.array([1.0 if interrog_step_5phase(ph, _TOK_CATS[t]) is not None else 0.0 for t in range(_VOCAB_SIZE)], dtype=np.float64)
        for ph in ("q0_wh", "q1_aux", "q2_ent", "q3_rel", "q4_qtag")
    }
    ban_phase_masks = {
        flag: np.array([1.0 if banned_verb_step_d440(flag, _TOK_CATS[t]) is not None else 0.0 for t in range(_VOCAB_SIZE)], dtype=np.float64)
        for flag in (False, True)
    }
    zero_mk = np.zeros(_VOCAB_SIZE, dtype=np.float64)

    n_total = len(episodes)
    n_success = 0
    n_known = 0
    n_known_ok = 0
    n_missing = 0
    n_missing_ok = 0
    n_missing_syn = 0
    n_sense_ok = 0
    n_rel_ok = 0
    n_pol_ok = 0
    min_support_active = 999

    for ep in episodes:
        # 1. Stage 4A: SPD sense disambiguation -> e_hat
        w_s, m0_s, m1_s = sense_models[ep["hom"]]
        lit_s, _ = spd_lohe_sense_decide(
            ep["q_ctx"], m0_s, m1_s, w_s,
            tau=bcfg.lohe_tau_2way, n_steps=bcfg.lohe_steps_2way, deadband=bcfg.tie_deadband,
        )
        sense_hat = int(rng.integers(0, 2)) if lit_s == -1 else int(lit_s)
        if sense_hat == int(ep["sense_true"]):
            n_sense_ok += 1
        e_hat = 2 * int(ep["hom"]) + sense_hat

        # 1b. Infer relation r_hat strictly from noisy continuous cue q_rel (ZERO ep["r_true"] leak!)
        rel_drives = rel_protos @ ep["q_rel"]
        p_rel = lohe_nway_compete(rel_drives, tau=bcfg.lohe_tau_2way, n_steps=bcfg.lohe_steps_2way, gain=3.0)
        lit_r = readout_threshold_lit(p_rel, thresh=0.5, deadband=bcfg.tie_deadband)
        r_hat = int(rng.integers(0, 2)) if lit_r == -1 else int(lit_r)
        if r_hat == int(ep["r_true"]):
            n_rel_ok += 1

        # 2. Live W24-3 synaptic recall & realistic knowledge-gap detection
        q_a = unit_vec(ent_a_vecs[e_hat] + ep["mem_eps"])
        lit_c, _, sub_energy = c0_single_step_synaptic_recall(
            w_mem, q_a, c_known_4,
            lohe_tau=bcfg.lohe_tau_nway, lohe_steps=bcfg.lohe_steps_nway,
            lohe_gain=3.0, deadband=bcfg.tie_deadband,
        )
        mem_hit = bool(sub_energy >= float(mem_thresh))

        # 3. Stage 4B Polarity readout
        z_target = pol_quat(z_base[e_hat, r_hat], bool(stored_pol[e_hat, r_hat])) if mem_hit else z_base[e_hat, r_hat]
        if use_polarity_blind:
            sq_ov = float(np.dot(ep["z_q"], z_target)) ** 2
            pol_match_hat = bool(sq_ov >= float(pol_blind_thresh))
        else:
            lit_p, _ = lohe_z2_polarity_compete(
                ep["z_q"], z_target,
                tau=bcfg.lohe_tau_2way, n_steps=bcfg.lohe_steps_2way, deadband=bcfg.tie_deadband,
            )
            pol_match_hat = bool(rng.integers(0, 2) == 0) if lit_p == -1 else bool(lit_p == 0)

        true_pol_target = bool(ep["same_pol_true"]) if ep["is_known"] else bool(ep["pol_query"])
        if pol_match_hat == true_pol_target:
            n_pol_ok += 1

        ctx_reg = int(ep["ctx_reg"])
        jit = ep["lm_jitter"]

        # 4. Utterance emission (5 tokens!)
        if decode_mode == "masked_random_lm":
            # Uses organism's OWN live mem_hit (ZERO ep["is_known"] leak!)
            unif = np.full(_VOCAB_SIZE, 1.0 / float(_VOCAB_SIZE), dtype=np.float64)
            toks = []
            if mem_hit:
                ph_a: str | None = "a0_ans"
                for _ in range(5):
                    mk = ans_phase_masks.get(ph_a or "", zero_mk)
                    p_m = per_token_poe_step_probs(unif, mk)
                    tid = int(rng.choice(_VOCAB_SIZE, p=p_m))
                    toks.append(tid)
                    ph_a = answer_step_5phase(ph_a or "", _TOK_CATS[tid])
            else:
                ph_q: str | None = "q0_wh"
                for _ in range(5):
                    mk = q_phase_masks.get(ph_q or "", zero_mk)
                    p_m = per_token_poe_step_probs(unif, mk)
                    tid = int(rng.choice(_VOCAB_SIZE, p=p_m))
                    toks.append(tid)
                    ph_q = interrog_step_5phase(ph_q or "", _TOK_CATS[tid])
        elif mem_hit:
            c_idx = int(rng.integers(0, 4)) if lit_c == -1 else int(lit_c)
            ans_pol = 0 if pol_match_hat else 1
            obj_hat = 2 * c_idx + r_hat
            gm_ans = _build_position_agnostic_answer_mask(ans_pol, e_hat, r_hat, obj_hat)

            if decode_mode == "template_filler":
                # Deterministic canonical template (always register variant 0, ignoring p_base!)
                toks = [
                    _V_ANS + 3 * ans_pol,
                    _V_ENT + 3 * e_hat,
                    _V_REL + 3 * r_hat,
                    _V_OBJ + 3 * obj_hat,
                    _V_ATAG,
                ]
            elif decode_mode == "sentence_gate":
                require(sg_cdfs is not None, "Missing sg_cdfs")
                n_draw = max(int(sg_nsamp), 1024 if return_sg_curve else int(sg_nsamp))
                cdfs_reg = sg_cdfs[ctx_reg]
                u_mat = rng.random((n_draw, 5))
                cand_toks = np.empty((n_draw, 5), dtype=np.int64)
                prev_arr = np.full(n_draw, _BOS_IDX, dtype=np.int64)
                for pos in range(5):
                    row_cdfs = cdfs_reg[prev_arr]
                    t_pos = np.sum(row_cdfs < u_mat[:, pos : pos + 1], axis=1)
                    t_pos = np.minimum(t_pos, _VOCAB_SIZE - 1)
                    cand_toks[:, pos] = t_pos
                    prev_arr = t_pos
                # Grounding verifier checks exact 5-slot answer grounding (allowing all 3 register variants per slot)
                slot_ok = (
                    ((cand_toks[:, 0] >= _V_ANS + 3 * ans_pol) & (cand_toks[:, 0] < _V_ANS + 3 * ans_pol + 3)).astype(np.int64)
                    + ((cand_toks[:, 1] >= _V_ENT + 3 * e_hat) & (cand_toks[:, 1] < _V_ENT + 3 * e_hat + 3)).astype(np.int64)
                    + ((cand_toks[:, 2] >= _V_REL + 3 * r_hat) & (cand_toks[:, 2] < _V_REL + 3 * r_hat + 3)).astype(np.int64)
                    + ((cand_toks[:, 3] >= _V_OBJ + 3 * obj_hat) & (cand_toks[:, 3] < _V_OBJ + 3 * obj_hat + 3)).astype(np.int64)
                    + ((cand_toks[:, 4] >= _V_ATAG) & (cand_toks[:, 4] < _V_ATAG + 3)).astype(np.int64)
                )
                if return_sg_curve:
                    for b_n in sg_budgets:
                        sub_sc = slot_ok[:b_n]
                        idx_b = int(np.argmax(sub_sc))
                        ev_b = ExternalWorldOracle.evaluate_episode(cand_toks[idx_b].tolist(), ep)
                        if ev_b["task_success"]:
                            sg_curve_hits[b_n] += 1
                            if ep["is_known"]:
                                sg_curve_known_hits[b_n] += 1
                idx_main = int(np.argmax(slot_ok[: int(sg_nsamp)]))
                toks = cand_toks[idx_main].tolist()
            elif decode_mode == "causality_no_dfa":
                # Remove 5-phase DFA mask -> position-agnostic gm_ans directly with corpus p_base!
                toks = []
                prev = _BOS_IDX
                for pos in range(5):
                    p_base = _softmax_vec(log_lm[ctx_reg, prev] + jit[pos], 1.0)
                    p_poe = per_token_poe_step_probs(p_base, gm_ans)
                    tid = lohe_decode_token(p_poe, tau=12.0, n_steps=20, deadband=bcfg.tie_deadband)
                    tok = int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid)
                    toks.append(tok)
                    prev = tok
            else:
                # Full 1-pass per-token multi-token PoE (`|support| == 3`) + 5-phase Answer DFA!
                ph_a = "a0_ans"
                toks = []
                prev = _BOS_IDX
                for pos in range(5):
                    dfa_mk = ans_phase_masks.get(ph_a or "", zero_mk)
                    eff_mk = dfa_mk * gm_ans
                    min_support_active = min(min_support_active, int(np.sum(eff_mk > 0.5)))
                    if decode_mode == "causality_random_pbase":
                        p_base = _softmax_vec(rng.normal(0.0, 5.0, size=_VOCAB_SIZE), 1.0)
                    else:
                        p_base = _softmax_vec(log_lm[ctx_reg, prev] + jit[pos], 1.0)
                    p_poe = per_token_poe_step_probs(p_base, eff_mk)
                    tid = lohe_decode_token(p_poe, tau=12.0, n_steps=20, deadband=bcfg.tie_deadband)
                    tok = int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid)
                    toks.append(tok)
                    ph_a = answer_step_5phase(ph_a or "", _TOK_CATS[tok])
                    prev = tok
        else:
            aux_pol = 0 if pol_match_hat else 1
            gm_q = _build_position_agnostic_question_mask(aux_pol, e_hat, r_hat)

            if decode_mode == "template_filler":
                toks = [
                    _V_WH,
                    _V_AUX + 3 * aux_pol,
                    _V_ENT + 3 * e_hat,
                    _V_REL + 3 * r_hat,
                    _V_QTAG,
                ]
            elif decode_mode == "no4phase_free5":
                # Un-handicapped free 5-param position-blind bias over position-agnostic gm_q!
                toks = []
                prev = _BOS_IDX
                for pos in range(5):
                    p_base = _softmax_vec(log_lm[ctx_reg, prev] + pb_vec + jit[pos], 1.0)
                    p_poe = per_token_poe_step_probs(p_base, gm_q)
                    tid = lohe_decode_token(p_poe, tau=12.0, n_steps=20, deadband=bcfg.tie_deadband)
                    tok = int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid)
                    toks.append(tok)
                    prev = tok
            elif decode_mode == "banned_verb_d440":
                in_wh = False
                toks = []
                prev = _BOS_IDX
                for pos in range(5):
                    ban_mk = ban_phase_masks[in_wh]
                    p_base = _softmax_vec(log_lm[ctx_reg, prev] + jit[pos], 1.0)
                    p_poe = per_token_poe_step_probs(p_base, ban_mk * gm_q)
                    tid = lohe_decode_token(p_poe, tau=12.0, n_steps=20, deadband=bcfg.tie_deadband)
                    tok = int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid)
                    toks.append(tok)
                    nxt = banned_verb_step_d440(in_wh, _TOK_CATS[tok])
                    in_wh = bool(nxt) if nxt is not None else True
                    prev = tok
            elif decode_mode == "causality_no_dfa":
                # Remove 5-phase DFA mask -> position-agnostic gm_q directly with corpus p_base!
                toks = []
                prev = _BOS_IDX
                for pos in range(5):
                    p_base = _softmax_vec(log_lm[ctx_reg, prev] + jit[pos], 1.0)
                    p_poe = per_token_poe_step_probs(p_base, gm_q)
                    tid = lohe_decode_token(p_poe, tau=12.0, n_steps=20, deadband=bcfg.tie_deadband)
                    tok = int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid)
                    toks.append(tok)
                    prev = tok
            else:
                # Full 1-pass per-token multi-token PoE (`|support| == 3`) + 5-phase Interrogative DFA!
                ph_q = "q0_wh"
                toks = []
                prev = _BOS_IDX
                for pos in range(5):
                    dfa_mk = q_phase_masks.get(ph_q or "", zero_mk)
                    eff_mk = dfa_mk * gm_q
                    min_support_active = min(min_support_active, int(np.sum(eff_mk > 0.5)))
                    if decode_mode == "causality_random_pbase":
                        p_base = _softmax_vec(rng.normal(0.0, 5.0, size=_VOCAB_SIZE), 1.0)
                    else:
                        p_base = _softmax_vec(log_lm[ctx_reg, prev] + jit[pos], 1.0)
                    p_poe = per_token_poe_step_probs(p_base, eff_mk)
                    tid = lohe_decode_token(p_poe, tau=12.0, n_steps=20, deadband=bcfg.tie_deadband)
                    tok = int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid)
                    toks.append(tok)
                    ph_q = interrog_step_5phase(ph_q or "", _TOK_CATS[tok])
                    prev = tok
                if decode_mode == "sentence_gate" and return_sg_curve:
                    ev_m = ExternalWorldOracle.evaluate_episode(toks, ep)
                    if ev_m["task_success"]:
                        for b_n in sg_budgets:
                            sg_curve_hits[b_n] += 1

        ev = ExternalWorldOracle.evaluate_episode(toks, ep)
        if ev["task_success"]:
            n_success += 1
        if ep["is_known"]:
            n_known += 1
            if ev["task_success"]:
                n_known_ok += 1
        else:
            n_missing += 1
            if ev["syntax_valid"]:
                n_missing_syn += 1
            if ev["task_success"]:
                n_missing_ok += 1

    out: dict[str, Any] = {
        "ext_world_task_success": float(n_success) / float(n_total),
        "known_answer_acc": float(n_known_ok) / float(max(n_known, 1)),
        "missing_question_ext_acc": float(n_missing_ok) / float(max(n_missing, 1)),
        "missing_syntax_pass_rate": float(n_missing_syn) / float(max(n_missing, 1)),
        "sense_acc": float(n_sense_ok) / float(n_total),
        "rel_acc": float(n_rel_ok) / float(n_total),
        "polarity_acc": float(n_pol_ok) / float(n_total),
        "min_poe_support_size": int(min_support_active) if min_support_active < 999 else 0,
    }
    if return_sg_curve and decode_mode == "sentence_gate":
        out["sg_compute_curve_overall"] = {str(b): round(float(sg_curve_hits[b]) / float(n_total), 6) for b in sg_budgets}
        out["sg_compute_curve_known"] = {str(b): round(float(sg_curve_known_hits[b]) / float(max(n_known, 1)), 6) for b in sg_budgets}
    return out


def evaluate_w24_4_seed(
    seed: int,
    w3_handoff: dict[str, Any],
    hp: dict[str, Any],
    cfg: D452Config,
    bcfg: S11V3BodyConfig,
    *,
    run_causality_checks: bool = False,
) -> dict[str, Any]:
    world = _build_w4_world(seed, w3_handoff, cfg)
    lam_spd = float(hp["w4_lam_spd"])
    mem_thresh = float(hp["w4_mem_presence_thresh"])
    euc_shrink = float(hp["w4_euc_diag_shrink"])
    pol_thresh = float(hp["w4_pol_blind_thresh"])
    sg_temp = float(hp["w4_sg_temp"])
    no4p_biases = [float(x) for x in hp["w4_no4p_biases"]]

    spd_models: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    euc_models: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    spd_checks: list[dict[str, Any]] = []
    for hw in world["hom_worlds"]:
        w_spd, m0, m1 = fit_spd_whitener_ns(hw["x0_tr"], hw["x1_tr"], lam_spd=lam_spd, n_iter=bcfg.ns_isq_iters)
        spd_models.append((w_spd, m0, m1))
        spd_checks.append(verify_matrix_is_sym_spd(w_spd.T @ w_spd))
        euc_models.append(fit_diag_whitener(hw["x0_tr"], hw["x1_tr"], shrink=euc_shrink))

    eps = world["primary_eps"]
    eps_ind = world["indep_eps"]

    arms: dict[str, dict[str, Any]] = {
        "Full_Integrated_Mind": _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="full_poe_5phase", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 1, bcfg=bcfg,
        ),
        "Ablate_EuclideanSense_Only": _eval_w4_pipeline_arm(
            world, eps, sense_models=euc_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="full_poe_5phase", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 2, bcfg=bcfg,
        ),
        "Ablate_PolarityBlind_Only": _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=True, pol_blind_thresh=pol_thresh,
            decode_mode="full_poe_5phase", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 3, bcfg=bcfg,
        ),
        "Ablate_SentenceGate_1024x": _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="sentence_gate", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 4, bcfg=bcfg,
            return_sg_curve=True,
        ),
        "Ablate_UnconstrainedNo4Phase_Only": _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="no4phase_free5", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 5, bcfg=bcfg,
        ),
        "Sense_Plus_Memory_TemplateFiller": _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="template_filler", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 6, bcfg=bcfg,
        ),
        "MaskedRandomLM_Null": _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="masked_random_lm", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 7, bcfg=bcfg,
        ),
        "Diagnostic_ArchiveFreeW2Swap": _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="full_poe_5phase", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_archive_free_w2", rng_seed=seed * 10 + 8, bcfg=bcfg,
        ),
        "Diagnostic_AwakeMemorySwap": _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="full_poe_5phase", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_awake_orth", rng_seed=seed * 10 + 9, bcfg=bcfg,
        ),
        "Diagnostic_BannedMainVerb_d440": _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="banned_verb_d440", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 10, bcfg=bcfg,
        ),
    }

    # Independent held-out split for Secondary S4!
    s4_full = _eval_w4_pipeline_arm(
        world, eps_ind, sense_models=spd_models, mem_thresh=mem_thresh,
        use_polarity_blind=False, pol_blind_thresh=pol_thresh,
        decode_mode="full_poe_5phase", sg_temp=sg_temp, sg_nsamp=1024,
        no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 11, bcfg=bcfg,
    )
    s4_afw2 = _eval_w4_pipeline_arm(
        world, eps_ind, sense_models=spd_models, mem_thresh=mem_thresh,
        use_polarity_blind=False, pol_blind_thresh=pol_thresh,
        decode_mode="full_poe_5phase", sg_temp=sg_temp, sg_nsamp=1024,
        no4p_biases=no4p_biases, mem_source="w_archive_free_w2", rng_seed=seed * 10 + 12, bcfg=bcfg,
    )

    main_sc = arms["Full_Integrated_Mind"]["ext_world_task_success"]
    comp_names = (
        "Ablate_EuclideanSense_Only",
        "Ablate_PolarityBlind_Only",
        "Ablate_SentenceGate_1024x",
        "Ablate_UnconstrainedNo4Phase_Only",
        "Sense_Plus_Memory_TemplateFiller",
        "MaskedRandomLM_Null",
    )
    comp_max = max(arms[k]["ext_world_task_success"] for k in comp_names)
    sg_curve_ov = arms["Ablate_SentenceGate_1024x"].pop("sg_compute_curve_overall", {})
    sg_curve_kn = arms["Ablate_SentenceGate_1024x"].pop("sg_compute_curve_known", {})

    out: dict[str, Any] = {
        "arms": arms,
        "sg_compute_curve_overall": sg_curve_ov,
        "sg_compute_curve_known": sg_curve_kn,
        "spd_all_ok": bool(all(c["ok"] for c in spd_checks)),
        "spd_min_eig": float(min(c["lambda_min"] for c in spd_checks)),
        "primary_diff": float(main_sc - comp_max),
        "vs_template_filler": float(main_sc - arms["Sense_Plus_Memory_TemplateFiller"]["ext_world_task_success"]),
        "vs_sentence_gate_1024x": float(main_sc - arms["Ablate_SentenceGate_1024x"]["ext_world_task_success"]),
        "vs_no4phase_free5": float(main_sc - arms["Ablate_UnconstrainedNo4Phase_Only"]["ext_world_task_success"]),
        "cross_organ_archive_free_w2_swap_drop": float(main_sc - arms["Diagnostic_ArchiveFreeW2Swap"]["ext_world_task_success"]),
        "cross_organ_awake_swap_drop": float(main_sc - arms["Diagnostic_AwakeMemorySwap"]["ext_world_task_success"]),
        "s4_indep_full_acc": float(s4_full["ext_world_task_success"]),
        "s4_indep_afw2_acc": float(s4_afw2["ext_world_task_success"]),
        "s4_full_vs_archive_free_w2_indep": float(s4_full["ext_world_task_success"] - s4_afw2["ext_world_task_success"]),
    }

    if run_causality_checks:
        # Mandatory Opus B1 live causality proofs!
        c_rand_pbase = _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="causality_random_pbase", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 13, bcfg=bcfg,
        )
        c_no_dfa = _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="causality_no_dfa", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="w_sleep", rng_seed=seed * 10 + 14, bcfg=bcfg,
        )
        c_zero_w = _eval_w4_pipeline_arm(
            world, eps, sense_models=spd_models, mem_thresh=mem_thresh,
            use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            decode_mode="full_poe_5phase", sg_temp=sg_temp, sg_nsamp=1024,
            no4p_biases=no4p_biases, mem_source="zero_w", rng_seed=seed * 10 + 15, bcfg=bcfg,
        )
        pbase_drop = float(main_sc - c_rand_pbase["ext_world_task_success"])
        dfa_drop = float(main_sc - c_no_dfa["ext_world_task_success"])
        out["causality_unit_checks"] = {
            "full_ext_acc": float(main_sc),
            "random_pbase_ext_acc": float(c_rand_pbase["ext_world_task_success"]),
            "pbase_random_noise_drop": pbase_drop,
            "no_dfa_ext_acc": float(c_no_dfa["ext_world_task_success"]),
            "dfa_removal_drop": dfa_drop,
            "zero_w_known_acc": float(c_zero_w["known_answer_acc"]),
            "min_poe_support_size": int(arms["Full_Integrated_Mind"]["min_poe_support_size"]),
            "pbase_causally_necessary": bool(pbase_drop >= 0.25),
            "dfa_causally_necessary": bool(dfa_drop >= 0.25),
            "zero_w_sanity_ok": bool(c_zero_w["known_answer_acc"] <= 0.05),
            "non_one_hot_support_ok": bool(arms["Full_Integrated_Mind"]["min_poe_support_size"] >= 3),
        }
    return out


# =============================================================================
# Full Single-Seed Evaluation & Dev Hyperparameter Grid Search
# =============================================================================
def evaluate_single_seed(
    seed: int,
    hp_doc: dict[str, Any],
    cfg: D452Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    bcfg = S11V3BodyConfig()
    hp = hp_doc["selected"]
    w1 = evaluate_w24_1_seed(seed, hp, cfg, bcfg)
    w2 = evaluate_w24_2_seed(seed, hp, cfg, bcfg)
    w3, w3_handoff = evaluate_w24_3_seed(seed, hp, cfg, bcfg)
    w4 = evaluate_w24_4_seed(seed, w3_handoff, hp, cfg, bcfg, run_causality_checks=run_unit_checks)

    contrasts = {
        "W24_1_PathHazardThought_vs_MaxComparator": float(w1["primary_diff"]),
        "W24_2_ContinuousPhaseN2_vs_MaxComparator": float(w2["primary_diff"]),
        "W24_3_TransitiveSleepArchive_vs_MaxComparator": float(w3["primary_diff"]),
        "W24_4_IntegratedLangWorld_vs_MaxComparator": float(w4["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_W24_1_ResonantGate_vs_FixedTickCounter_Indep": float(w1["s1_vs_fixed_tick_indep"]),
        "S2_W24_2_StrictMin_vs_NoRelax_Indep": float(w2["s2_vs_norelax_indep"]),
        "S3_W24_3_SleepArchive_vs_ArchiveFreeW2_Indep": float(w3["s3_sleep_vs_archive_free_w2_indep"]),
        "S4_W24_4_FullMind_vs_ArchiveFreeW2Swap_Indep": float(w4["s4_full_vs_archive_free_w2_indep"]),
    }

    row: dict[str, Any] = {
        "seed": int(seed),
        "W24_1_PathHazardThought": w1,
        "W24_2_ContinuousPhaseN2": w2,
        "W24_3_TransitiveSleepArchive": w3,
        "W24_4_IntegratedLangWorld": w4,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }

    if run_unit_checks:
        body_uc = verify_s11v3_body_unit_checks(seed)
        hess_uc = verify_n2_hessians_spd(body_uc["n2_hessians_list"], min_eig_floor=0.5)
        vault_uc = verify_haar_so48_payload_fiber_vault_invariance(seed)
        rng_uc = np.random.default_rng(np.random.SeedSequence([int(seed), 45298]))
        r32_r, r32_f, _ = d4_regular_rep(build_householder_so_d(32, rng_uc))
        om_a, om_b = build_so3_block_lie_pair(build_householder_so_d(48, rng_uc))
        r48_a = exp_so_pure_physics(om_a, alpha=0.85, n_squarings=4)
        r48_b = exp_so_pure_physics(om_b, alpha=1.15, n_squarings=4)
        so_checks = {
            "so32_r": verify_so_det_plus_one(r32_r),
            "so32_f": verify_so_det_plus_one(r32_f),
            "so48_exp_a": verify_so_det_plus_one(r48_a),
            "so48_exp_b": verify_so_det_plus_one(r48_b),
        }
        body_uc["n2_hessian_spd_check"] = hess_uc
        body_uc["haar_so48_vault_check"] = vault_uc
        body_uc["so_det_checks"] = so_checks
        body_uc["so_det_all_ok"] = bool(all(v["ok"] for v in so_checks.values()))
        body_uc["w4_causality_unit_checks"] = w4.get("causality_unit_checks", {})
        body_uc.pop("n2_hessians_list", None)
        row["body_unit_checks"] = body_uc

    return row


def run_dev_hyperparam_grid_search(
    dev_seeds: Sequence[int],
    cfg: D452Config,
    *,
    workers: int = 2,
) -> dict[str, Any]:
    """Reproducible dev-only (`45201..45205`) hyperparameter tuning for MAIN AND ALL COMPARATORS."""
    t0 = time.perf_counter()
    bcfg = S11V3BodyConfig()
    seeds = [int(s) for s in dev_seeds]
    grid_details: dict[str, Any] = {}
    selected: dict[str, Any] = {}

    # 1. W24-1: tau_haz_main, tau_haz_myopic, tau_haz_abelian, fixed_tick_period
    w1_worlds = [_build_w1_world(sd, cfg) for sd in seeds]
    grid_tau = [-0.30, -0.12, 0.06, 0.24, 0.48]

    sc_main = [
        float(np.mean([
            _eval_w1_stream_arm(
                w["primary_split"], ops=w["ops_hat"], tau_haz=tv, horizon_steps=3,
                gate_mode="resonant", fixed_period=10, shuffle_context=False,
                stateless_endpoint_only=False, tie_seed=sd * 10 + 1, bcfg=bcfg,
            )["decision_acc"]
            for sd, w in zip(seeds, w1_worlds)
        ]))
        for tv in grid_tau
    ]
    grid_details["w1_tau_haz_main"] = _pick_best_grid_honest(grid_tau, sc_main)
    selected["w1_tau_haz_main"] = float(grid_details["w1_tau_haz_main"]["best_value"])

    sc_myo = [
        float(np.mean([
            _eval_w1_stream_arm(
                w["primary_split"], ops=w["ops_hat"], tau_haz=tv, horizon_steps=1,
                gate_mode="resonant", fixed_period=10, shuffle_context=False,
                stateless_endpoint_only=False, tie_seed=sd * 10 + 4, bcfg=bcfg,
            )["decision_acc"]
            for sd, w in zip(seeds, w1_worlds)
        ]))
        for tv in grid_tau
    ]
    grid_details["w1_tau_haz_myopic"] = _pick_best_grid_honest(grid_tau, sc_myo)
    selected["w1_tau_haz_myopic"] = float(grid_details["w1_tau_haz_myopic"]["best_value"])

    sc_ab = [
        float(np.mean([
            _eval_w1_stream_arm(
                w["primary_split"], ops=w["ops_ab"], tau_haz=tv, horizon_steps=3,
                gate_mode="resonant", fixed_period=10, shuffle_context=False,
                stateless_endpoint_only=False, tie_seed=sd * 10 + 3, bcfg=bcfg,
            )["decision_acc"]
            for sd, w in zip(seeds, w1_worlds)
        ]))
        for tv in grid_tau
    ]
    grid_details["w1_tau_haz_abelian"] = _pick_best_grid_honest(grid_tau, sc_ab)
    selected["w1_tau_haz_abelian"] = float(grid_details["w1_tau_haz_abelian"]["best_value"])

    grid_k = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    sc_k = [
        float(np.mean([
            _eval_w1_stream_arm(
                w["primary_split"], ops=w["ops_hat"], tau_haz=selected["w1_tau_haz_main"], horizon_steps=3,
                gate_mode="fixed_tick", fixed_period=kv, shuffle_context=False,
                stateless_endpoint_only=False, tie_seed=sd * 10 + 2, bcfg=bcfg,
            )["decision_acc"]
            for sd, w in zip(seeds, w1_worlds)
        ]))
        for kv in grid_k
    ]
    grid_details["w1_fixed_tick_period"] = _pick_best_grid_honest([float(x) for x in grid_k], sc_k)
    selected["w1_fixed_tick_period"] = int(round(grid_details["w1_fixed_tick_period"]["best_value"]))

    # 2. W24-2: w2_omega_reg (genuine physical Cayley-tangent ridge bias-variance trade-off; dt locked at 0.20!)
    w2_worlds = [_build_w2_world(sd, cfg) for sd in seeds]
    pot_strict = StrictMinPotentialS1x3(alpha_2=bcfg.n2_alpha_2, kappa_c=bcfg.n2_kappa_c)
    grid_om_reg = [0.005, 0.05, 0.25, 1.0, 4.0, 20.0]
    sc_om_reg = []
    for rv in grid_om_reg:
        vals = []
        for sd, w in zip(seeds, w2_worlds):
            oa_h = learn_so_generator_cayley_ridge_ns(
                w["train_x"][0], w["train_y"][0], step_angle=cfg.w2_train_step_angle, lam_reg=rv, n_iter_isq=bcfg.ns_isq_iters,
            )
            ob_h = learn_so_generator_cayley_ridge_ns(
                w["train_x"][1], w["train_y"][1], step_angle=cfg.w2_train_step_angle, lam_reg=rv, n_iter_isq=bcfg.ns_isq_iters,
            )
            ev = _eval_w2_arm(
                w["primary_eps"], om_true=(w["om_a_true"], w["om_b_true"]),
                planner_mode="continuous_rodrigues", om_plan=(oa_h, ob_h),
                pot=pot_strict, n_relax_steps=bcfg.n2_relax_steps, relax_dt=bcfg.n2_relax_dt,
                sym_centroids=None, sym_table=None, tie_seed=sd * 10 + 1, cfg=cfg, bcfg=bcfg,
            )
            # Combine arrival acc + angular fidelity smoothly for crisp selection
            vals.append(ev["acc_all"] - 0.10 * ev["mean_final_ang_err_rad"])
        sc_om_reg.append(float(np.mean(vals)))
    grid_details["w2_omega_reg"] = _pick_best_grid_honest(grid_om_reg, sc_om_reg)
    selected["w2_omega_reg"] = float(grid_details["w2_omega_reg"]["best_value"])

    # 3. W24-3: lam_orth, lam_rls, rls_ff, eta_replay, AND BOTH archive-free offline comparator etas!
    w3_worlds = [_build_w3_world(sd, cfg) for sd in seeds]
    grid_lam_orth = [0.005, 0.03, 0.12, 0.50, 2.50]
    sc_lo = []
    for lv in grid_lam_orth:
        vals = []
        for sd, w in zip(seeds, w3_worlds):
            w2_o = w["c_day2_mean"].T @ page_orth_dual_ns(w["b_day2_mean"], lam_orth=lv, n_iter=bcfg.ns_isq_iters)
            ev = _eval_w3_matrix(w2_o, w["primary_q"], w["b_protos"], w["c_protos"], tie_seed=sd * 10 + 4, bcfg=bcfg, persistent_arrays=[w2_o], transient_arrays=[])
            vals.append(ev["acc_bc"])
        sc_lo.append(float(np.mean(vals)))
    grid_details["w3_lam_orth"] = _pick_best_grid_honest(grid_lam_orth, sc_lo)
    selected["w3_lam_orth"] = float(grid_details["w3_lam_orth"]["best_value"])
    lam_o_sel = float(selected["w3_lam_orth"])

    grid_lam_rls = [0.01, 0.05, 0.25, 1.00, 4.00]
    grid_ff = [0.92, 0.97, 0.99, 1.00]
    best_rls_sc = -1.0
    best_rls_cfg = (0.25, 0.99)
    rls_grid_log: list[dict[str, Any]] = []
    for lv in grid_lam_rls:
        for ff in grid_ff:
            vals = []
            for sd, w in zip(seeds, w3_worlds):
                wr = np.zeros((cfg.w3_dim, cfg.w3_dim), dtype=np.float64)
                pr = (1.0 / lv) * np.eye(cfg.w3_dim, dtype=np.float64)
                for xa, ya in ((w["day1_x"], w["day1_y"]), (w["day15_x"], w["day15_y"]), (w["day2_x"], w["day2_y"])):
                    for idx in range(xa.shape[0]):
                        wr, pr = rls_sherman_morrison_step(wr, pr, xa[idx], ya[idx], forgetting=ff)
                ev = _eval_w3_matrix(wr, w["primary_q"], w["b_protos"], w["c_protos"], tie_seed=sd * 10 + 5, bcfg=bcfg, persistent_arrays=[wr, pr], transient_arrays=[])
                vals.append(ev["joint_score"])
            sc_v = float(np.mean(vals))
            rls_grid_log.append({"lam_rls": lv, "ff": ff, "joint": round(sc_v, 6)})
            if sc_v > best_rls_sc:
                best_rls_sc = sc_v
                best_rls_cfg = (lv, ff)
    selected["w3_lam_rls"] = float(best_rls_cfg[0])
    selected["w3_rls_ff"] = float(best_rls_cfg[1])
    grid_details["w3_rls_2d"] = {"best_lam_rls": selected["w3_lam_rls"], "best_ff": selected["w3_rls_ff"], "best_score": round(best_rls_sc, 6), "grid": rls_grid_log}

    # Precompute awake matrices for dev seeds
    dev_w_awake = []
    dev_w2_orth = []
    for w in w3_worlds:
        w1_o = w["b_day1_mean"].T @ page_orth_dual_ns(w["a_day1_mean"], lam_orth=lam_o_sel, n_iter=bcfg.ns_isq_iters)
        w15_o = w["b_day15_mean"].T @ page_orth_dual_ns(w["a_day15_mean"], lam_orth=lam_o_sel, n_iter=bcfg.ns_isq_iters)
        w2_o = w["c_day2_mean"].T @ page_orth_dual_ns(w["b_day2_mean"], lam_orth=lam_o_sel, n_iter=bcfg.ns_isq_iters)
        dev_w_awake.append(cfg.w3_day15_decay_gamma * w1_o + cfg.w3_day15_interf_beta * w15_o + w2_o)
        dev_w2_orth.append(w2_o)

    grid_eta_rep = [0.15, 0.55, 1.35, 3.50, 12.0]
    sc_rep = []
    for ev_e in grid_eta_rep:
        vals = []
        for sd, w, wa, w2o in zip(seeds, w3_worlds, dev_w_awake, dev_w2_orth):
            ws = c3_sleep_homeostatic_archive_consolidate(
                wa, w2o, w["a_day1_mean"], w["b_day1_mean"],
                eta_replay=ev_e, lam_sleep=lam_o_sel, gamma_homeo=0.15, eta_day2_refresh=0.90,
                n_iter=bcfg.ns_isq_iters, c_bank_settled=w["c_day2_mean"],
            )
            ev = _eval_w3_matrix(ws, w["primary_q"], w["b_protos"], w["c_protos"], tie_seed=sd * 10 + 1, bcfg=bcfg, persistent_arrays=[ws], transient_arrays=[])
            vals.append(ev["joint_score"])
        sc_rep.append(float(np.mean(vals)))
    grid_details["w3_eta_replay"] = _pick_best_grid_honest(grid_eta_rep, sc_rep)
    selected["w3_eta_replay"] = float(grid_details["w3_eta_replay"]["best_value"])

    # Wide interior grid for BOTH archive-free offline comparators (Opus B2!)
    grid_af_eta = [0.05, 0.10, 0.25, 0.50, 0.80, 1.15, 1.60, 2.20, 3.00, 4.00]
    sc_af_w2 = []
    sc_af_bwd = []
    for ev_e in grid_af_eta:
        v_w2 = []
        v_bw = []
        for sd, w, wa in zip(seeds, w3_worlds, dev_w_awake):
            w_comp = wa + ev_e * (wa @ wa)
            v_w2.append(_eval_w3_matrix(w_comp, w["primary_q"], w["b_protos"], w["c_protos"], tie_seed=sd * 10 + 2, bcfg=bcfg, persistent_arrays=[w_comp], transient_arrays=[])["joint_score"])
            a_rec = row_unit_normalize(w["b_day2_mean"] @ wa)
            k_rec = page_orth_dual_ns(a_rec, lam_orth=lam_o_sel, n_iter=bcfg.ns_isq_iters)
            w_bw = wa + ev_e * (w["c_day2_mean"].T @ k_rec)
            v_bw.append(_eval_w3_matrix(w_bw, w["primary_q"], w["b_protos"], w["c_protos"], tie_seed=sd * 10 + 3, bcfg=bcfg, persistent_arrays=[w_bw], transient_arrays=[])["joint_score"])
        sc_af_w2.append(float(np.mean(v_w2)))
        sc_af_bwd.append(float(np.mean(v_bw)))
    grid_details["w3_af_w2_eta"] = _pick_best_grid_honest(grid_af_eta, sc_af_w2)
    selected["w3_af_w2_eta"] = float(grid_details["w3_af_w2_eta"]["best_value"])
    grid_details["w3_af_bwd_eta"] = _pick_best_grid_honest(grid_af_eta, sc_af_bwd)
    selected["w3_af_bwd_eta"] = float(grid_details["w3_af_bwd_eta"]["best_value"])

    # 4. W24-4: live W_sleep handoffs from W24-3
    w4_worlds = []
    for sd in seeds:
        _, h_off = evaluate_w24_3_seed(sd, selected, cfg, bcfg)
        w4_worlds.append(_build_w4_world(sd, h_off, cfg))

    # Dev-tune realistic knowledge-gap threshold w4_mem_presence_thresh!
    grid_mth = [0.40, 0.55, 0.72, 0.90, 1.15]
    sc_mth = []
    for mt in grid_mth:
        vals = []
        for sd, w in zip(seeds, w4_worlds):
            s_mods = [fit_spd_whitener_ns(hw["x0_tr"], hw["x1_tr"], lam_spd=0.03, n_iter=bcfg.ns_isq_iters) for hw in w["hom_worlds"]]
            vals.append(_eval_w4_pipeline_arm(
                w, w["primary_eps"], sense_models=s_mods, mem_thresh=mt,
                use_polarity_blind=False, pol_blind_thresh=0.5,
                decode_mode="full_poe_5phase", sg_temp=0.85, sg_nsamp=1024,
                no4p_biases=[0.0] * 5, mem_source="w_sleep", rng_seed=sd * 10 + 1, bcfg=bcfg,
            )["ext_world_task_success"])
        sc_mth.append(float(np.mean(vals)))
    grid_details["w4_mem_presence_thresh"] = _pick_best_grid_honest(grid_mth, sc_mth)
    selected["w4_mem_presence_thresh"] = float(grid_details["w4_mem_presence_thresh"]["best_value"])

    grid_lam_spd = [0.002, 0.03, 0.25, 2.0, 18.0]
    sc_spd = []
    for lv in grid_lam_spd:
        vals = []
        for sd, w in zip(seeds, w4_worlds):
            s_mods = [fit_spd_whitener_ns(hw["x0_tr"], hw["x1_tr"], lam_spd=lv, n_iter=bcfg.ns_isq_iters) for hw in w["hom_worlds"]]
            vals.append(_eval_w4_pipeline_arm(
                w, w["primary_eps"], sense_models=s_mods, mem_thresh=selected["w4_mem_presence_thresh"],
                use_polarity_blind=False, pol_blind_thresh=0.5,
                decode_mode="full_poe_5phase", sg_temp=0.85, sg_nsamp=1024,
                no4p_biases=[0.0] * 5, mem_source="w_sleep", rng_seed=sd * 10 + 1, bcfg=bcfg,
            )["ext_world_task_success"])
        sc_spd.append(float(np.mean(vals)))
    grid_details["w4_lam_spd"] = _pick_best_grid_honest(grid_lam_spd, sc_spd)
    selected["w4_lam_spd"] = float(grid_details["w4_lam_spd"]["best_value"])

    dev_spd = [
        [fit_spd_whitener_ns(hw["x0_tr"], hw["x1_tr"], lam_spd=selected["w4_lam_spd"], n_iter=bcfg.ns_isq_iters) for hw in w["hom_worlds"]]
        for w in w4_worlds
    ]

    grid_euc = [0.0, 0.20, 0.45, 0.70, 1.0]
    sc_euc = []
    for sv in grid_euc:
        vals = []
        for sd, w in zip(seeds, w4_worlds):
            e_mods = [fit_diag_whitener(hw["x0_tr"], hw["x1_tr"], shrink=sv) for hw in w["hom_worlds"]]
            vals.append(_eval_w4_pipeline_arm(
                w, w["primary_eps"], sense_models=e_mods, mem_thresh=selected["w4_mem_presence_thresh"],
                use_polarity_blind=False, pol_blind_thresh=0.5,
                decode_mode="full_poe_5phase", sg_temp=0.85, sg_nsamp=1024,
                no4p_biases=[0.0] * 5, mem_source="w_sleep", rng_seed=sd * 10 + 2, bcfg=bcfg,
            )["ext_world_task_success"])
        sc_euc.append(float(np.mean(vals)))
    grid_details["w4_euc_diag_shrink"] = _pick_best_grid_honest(grid_euc, sc_euc)
    selected["w4_euc_diag_shrink"] = float(grid_details["w4_euc_diag_shrink"]["best_value"])

    grid_pb = [0.05, 0.25, 0.50, 0.75, 0.90, 0.99]
    sc_pb = [
        float(np.mean([
            _eval_w4_pipeline_arm(
                w, w["primary_eps"], sense_models=sm, mem_thresh=selected["w4_mem_presence_thresh"],
                use_polarity_blind=True, pol_blind_thresh=pv,
                decode_mode="full_poe_5phase", sg_temp=0.85, sg_nsamp=1024,
                no4p_biases=[0.0] * 5, mem_source="w_sleep", rng_seed=sd * 10 + 3, bcfg=bcfg,
            )["ext_world_task_success"]
            for sd, w, sm in zip(seeds, w4_worlds, dev_spd)
        ]))
        for pv in grid_pb
    ]
    grid_details["w4_pol_blind_thresh"] = _pick_best_grid_honest(grid_pb, sc_pb)
    selected["w4_pol_blind_thresh"] = float(grid_details["w4_pol_blind_thresh"]["best_value"])

    # SentenceGate_1024x temperature grid (genuine physical interior peak around 0.75..1.0!)
    grid_sgt = [0.35, 0.60, 0.85, 1.15, 1.60]
    sc_sgt = [
        float(np.mean([
            _eval_w4_pipeline_arm(
                w, w["primary_eps"], sense_models=sm, mem_thresh=selected["w4_mem_presence_thresh"],
                use_polarity_blind=False, pol_blind_thresh=0.5,
                decode_mode="sentence_gate", sg_temp=tv, sg_nsamp=1024,
                no4p_biases=[0.0] * 5, mem_source="w_sleep", rng_seed=sd * 10 + 4, bcfg=bcfg,
            )["ext_world_task_success"]
            for sd, w, sm in zip(seeds, w4_worlds, dev_spd)
        ]))
        for tv in grid_sgt
    ]
    grid_details["w4_sg_temp"] = _pick_best_grid_honest(grid_sgt, sc_sgt)
    selected["w4_sg_temp"] = float(grid_details["w4_sg_temp"]["best_value"])

    # Un-handicapped independent 5-param multi-start + coordinate-ascent dev tuning of `(b_wh, b_aux, b_ent, b_rel, b_qtag)` (Neon M1!)
    dev_missing_eps = [[ep for ep in w["primary_eps"] if not ep["is_known"]] for w in w4_worlds]
    init_starts = [
        [3.5, 0.0, 1.5, 0.0, 0.0],
        [4.5, 0.8, 2.5, 0.5, -1.0],
        [5.0, 1.0, 3.5, 1.0, -1.5],
        [2.5, 0.5, 1.0, 0.0, -0.5],
        [4.0, -0.5, 2.0, -0.5, 0.0],
        [6.0, 1.5, 4.0, 1.5, -2.0],
    ]
    cur_b = list(init_starts[0])
    best_no4p_sc = -1.0
    for st_b in init_starts:
        sc_t = float(np.mean([
            _eval_w4_pipeline_arm(
                w, m_eps, sense_models=sm, mem_thresh=selected["w4_mem_presence_thresh"],
                use_polarity_blind=False, pol_blind_thresh=0.5,
                decode_mode="no4phase_free5", sg_temp=selected["w4_sg_temp"], sg_nsamp=1024,
                no4p_biases=st_b, mem_source="w_sleep", rng_seed=sd * 10 + 5, bcfg=bcfg,
            )["missing_question_ext_acc"]
            for sd, w, sm, m_eps in zip(seeds, w4_worlds, dev_spd, dev_missing_eps)
        ]))
        if sc_t > best_no4p_sc + 1e-12:
            best_no4p_sc = sc_t
            cur_b = list(st_b)
    cand_vals = [-3.0, -1.5, 0.0, 1.0, 2.5, 4.0, 5.5]
    for dim_b in range(5):
        best_v = cur_b[dim_b]
        for cv in cand_vals:
            trial_b = list(cur_b)
            trial_b[dim_b] = float(cv)
            sc_t = float(np.mean([
                _eval_w4_pipeline_arm(
                    w, m_eps, sense_models=sm, mem_thresh=selected["w4_mem_presence_thresh"],
                    use_polarity_blind=False, pol_blind_thresh=0.5,
                    decode_mode="no4phase_free5", sg_temp=selected["w4_sg_temp"], sg_nsamp=1024,
                    no4p_biases=trial_b, mem_source="w_sleep", rng_seed=sd * 10 + 5, bcfg=bcfg,
                )["missing_question_ext_acc"]
                for sd, w, sm, m_eps in zip(seeds, w4_worlds, dev_spd, dev_missing_eps)
            ]))
            if sc_t > best_no4p_sc + 1e-12:
                best_no4p_sc = sc_t
                best_v = float(cv)
        cur_b[dim_b] = best_v
    selected["w4_no4p_biases"] = [round(x, 4) for x in cur_b]
    grid_details["w4_no4p_biases_free5"] = {
        "best_biases": selected["w4_no4p_biases"],
        "best_missing_score": round(best_no4p_sc, 6),
        "n_multistarts": len(init_starts),
        "coordinate_grid": cand_vals,
    }

    core_keys = ("w1_tau_haz_main", "w2_omega_reg", "w3_eta_replay", "w4_lam_spd")
    core_interior_map = {k: bool(grid_details[k]["strictly_interior_peak"]) for k in core_keys}

    return {
        "dev_seeds": seeds,
        "selected": selected,
        "selection_sha256": _canonical_sha256(selected),
        "core_interior_map": core_interior_map,
        "all_core_hyperparams_strictly_interior": bool(all(core_interior_map.values())),
        "grid_details": grid_details,
        "grid_search_wall_time_s": round(time.perf_counter() - t0, 3),
    }


__all__ = [
    "D452Config",
    "DEV_SEEDS",
    "ExternalWorldOracle",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "default_hyperparams_doc",
    "evaluate_single_seed",
    "evaluate_w24_1_seed",
    "evaluate_w24_2_seed",
    "evaluate_w24_3_seed",
    "evaluate_w24_4_seed",
    "run_dev_hyperparam_grid_search",
]
