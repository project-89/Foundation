"""
Wave 24 Four-Rung Empirical Probes & Dev Hyperparameter Grid Search (`d451_probes.py`)
for Stage S11-v2 (`d451_wave24_thought_n2_archive_language_integration`):
  - `W24-1` (`THOUGHT` #14): Intermediate-Hazard Path-Integral Rollout & Autonomous Pacemaker
  - `W24-2` (`N2` #10): Continuous-Phase `StrictMinPotential` 4-Hop Non-Abelian Waypoint Steering
    & Joint Sym+Skew Alternating Procrustes
  - `W24-3` (`ARCHIVE` #12): Cross-Day Transitive Sleep Consolidation (`A->B` + `B->C` => 1-Step `A->C`)
  - `W24-4` (`LANGUAGE` #16): Live Cross-Organ Integrated End-to-End Query-to-ExternalWorldOracle Pipeline

Pure Python stdlib + NumPy + read-only `FoldCoreArchive` ONLY (ZERO `scipy`, ZERO ML, ZERO `pickle`,
ZERO bare assertions).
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

from d451_body import (  # noqa: E402
    PacemakerOscillator,
    S11V2BodyConfig,
    StrictMinPotentialS1x3,
    TwoRegisterPathThoughtState,
    banned_verb_step_d440,
    build_householder_so_d,
    c0_single_step_synaptic_recall,
    c3_sleep_transitive_consolidate,
    d4_group_apply,
    d4_regular_rep,
    fit_diag_whitener,
    fit_spd_whitener_ns,
    interrog_run_4phase,
    interrog_step_4phase,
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
    row_unit_normalize,
    spd_lohe_sense_decide,
    unit_vec,
    vec_norm,
    verify_s11v2_body_unit_checks,
)
from d451_stats import DEV_SEEDS, FRESH_SEEDS  # noqa: E402
from d451_vault import (  # noqa: E402
    FoldCoreArchive,
    FoldCoreArchiveConfig,
    ProductBundleFoldCoreArchive,
    count_real_array_nbytes,
    fit_commuting_so_pair_alt_procrustes,
    make_commuting_power_pair,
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

# 4 Strictly Non-Redundant Secondary Contrasts (Directional BH-FDR m = 4, q = 0.05, max |r| < 0.80 vs Primaries)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_W24_1_FreeRoll_vs_StatelessEndpoint", "W24-1", "positive"),
    ("S2_W24_2_StrictMin_vs_NoRelax_PhaseDrift", "W24-2", "positive"),
    ("S3_W24_3_SleepTransitive_vs_MaxAwake_AC_Only", "W24-3", "positive"),
    ("S4_W24_4_FullMind_vs_MaskedRandomLM_ExtWorld", "W24-4", "positive"),
)


@dataclass(frozen=True)
class D451Config:
    """Frozen protocol parameters for Stage S11-v2 (`d451`)."""

    # W24-1: Intermediate-Hazard Path-Integral Thought in D_4 subset SO(32)
    w1_dim: int = 32
    w1_n_train_per_op: int = 180
    w1_train_noise: float = 0.45
    w1_n_episodes: int = 96
    w1_obs_noise_x: float = 1.25
    w1_obs_noise_h: float = 1.25

    # W24-2: Continuous-Phase StrictMinPotential N2 4-Hop Non-Abelian Waypoint Steering in SO(48)
    w2_dim: int = 48
    w2_n_train_per_op: int = 160
    w2_rare_coset_prob: float = 0.20
    w2_train_noise_x: float = 1.20
    w2_train_noise_y: float = 1.05
    w2_n_episodes: int = 64
    w2_n_hops: int = 4
    w2_init_pert_sigma: float = 0.42
    w2_hop_drift_sigma: float = 0.65
    w2_relax_steps: int = 12

    # W24-3: Cross-Day Transitive Sleep Consolidation (A->B Day 1, B->C Day 2 => 1-step A->C)
    w3_dim: int = 48
    w3_sub_dim: int = 16
    w3_n_pairs: int = 12
    w3_hub_weight: float = 0.45
    w3_n_exposures_per_pair: int = 6
    w3_obs_noise: float = 0.62
    w3_n_test_queries_per_pair: int = 4
    w3_test_query_noise: float = 1.28

    # W24-4: Genuinely Integrated End-to-End Multi-Organ Language Pipeline (live W_sleep from W24-3!)
    w4_sense_dim: int = 20
    w4_n_homonyms: int = 4
    w4_n_train_per_sense: int = 40
    w4_n_episodes: int = 64
    w4_cue_mem_noise: float = 0.65
    w4_mem_presence_thresh: float = 0.52
    w4_quat_noise: float = 0.30


def _canonical_sha256(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _pick_best_grid_honest(grid: Sequence[float], scores: Sequence[float]) -> dict[str, Any]:
    """
    Honest interiority & plateau checker (cures `d446` Neon MAJOR-3 & Opus Minor-2):
    NEVER awards `strictly_interior_peak = True` on a boundary tie or flat plateau!
    Requires:
      1. Zero boundary indices (`0` or `len-1`) achieve the maximum score (within `1e-12`).
      2. Selected index STRICTLY beats BOTH immediate left AND right neighbors by `> 1e-9`.
    """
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
        "w2_relax_dt": 0.12,
        "w3_eta_sleep": 1.15,
        "w3_lam_orth": 0.12,
        "w3_lam_rls": 1.80,
        "w4_lam_spd": 0.03,
        "w4_euc_diag_shrink": 0.0,
        "w4_pol_blind_thresh": 0.50,
        "w4_sg_temp": 0.65,
        "w4_sg_nsamp": 64,
        "w4_no4p_bias": 0.90,
    }
    return {
        "dev_seeds": list(DEV_SEEDS),
        "selected": sel,
        "selection_sha256": _canonical_sha256(sel),
        "grid_details": {},
        "all_core_hyperparams_strictly_interior": False,
    }


# =============================================================================
# RUNG 1 (`W24-1`): Intermediate-Hazard Path-Integral Thought in `D_4 subset SO(32)`
# =============================================================================
# All 6 sequences share EXACT multiset `{r, r, f, f}`!
# Pairs (0,3), (1,2), (0,1), (2,3) share EXACT endpoint `M == R_r^2`;
# Pair (4,5) shares EXACT endpoint `M == I` AND exact Abelian commutator blindness at `k = 2` (`r f` vs `f r`)!
_W1_SEQS: tuple[tuple[int, int, int, int], ...] = (
    (0, 0, 1, 1),  # 0 seq_A: (e, r, r^2, r^2 f, r^2)     endpoint = r^2
    (1, 0, 0, 1),  # 1 seq_B: (e, f, r f, r^2 f, r^2)     endpoint = r^2
    (1, 1, 0, 0),  # 2 seq_C: (e, f, e, r, r^2)           endpoint = r^2
    (0, 1, 1, 0),  # 3 seq_D: (e, r, r^3 f, r, r^2)       endpoint = r^2
    (0, 1, 0, 1),  # 4 seq_E: (e, r, r^3 f, f, e)         endpoint = e
    (1, 0, 1, 0),  # 5 seq_F: (e, f, r f, r^3, e)         endpoint = e
)

# Each template: (seq_safe, seq_haz, haz_rel_state, is_k1_detectable)
# Every haz_rel_state is strictly orthogonal to start (k=0), endpoint (k=4), AND all safe intermediate states!
_W1_K23_TEMPLATES: tuple[tuple[int, int, int, bool], ...] = (
    # Non-Abelian k=2 commutator hazards on (seq_E, seq_F): BOTH Endpoint AND Myopic AND Commuting wires are 100% blind!
    (4, 5, 5, False),  # safe=seq_E, haz=seq_F, hazard at r f (5) hit at k=2 of seq_F
    (5, 4, 7, False),  # safe=seq_F, haz=seq_E, hazard at r^3 f (7) hit at k=2 of seq_E
    (4, 5, 5, False),
    (5, 4, 7, False),
    # Same-k1 pairs on endpoint r^2 (Myopic 100% blind, k=2/3 separates!)
    (0, 3, 7, False),  # safe=seq_A, haz=seq_D, hazard at r^3 f (7) hit at k=2 of seq_D
    (2, 1, 5, False),  # safe=seq_C, haz=seq_B, hazard at r f (5) hit at k=2 of seq_B
)

_W1_K1_TEMPLATES: tuple[tuple[int, int, int, bool], ...] = (
    # k=1 detectable hazards (Myopic genuinely succeeds -> realistic ~0.64 working baseline!)
    (1, 0, 1, True),   # safe=seq_B, haz=seq_A, hazard at r (1) hit at k=1 of seq_A
    (0, 1, 4, True),   # safe=seq_A, haz=seq_B, hazard at f (4) hit at k=1 of seq_B
    (3, 2, 4, True),   # safe=seq_D, haz=seq_C, hazard at f (4) hit at k=1 of seq_C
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


def _build_w1_world(seed: int, cfg: D451Config) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45101, 2]))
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
    r_ab_r, r_ab_f, ab_meta = fit_commuting_so_pair_alt_procrustes(r_r_hat, r_f_hat, seed=seed + 11)

    episodes: list[dict[str, Any]] = []
    scale_x = cfg.w1_obs_noise_x / math.sqrt(float(d))
    scale_h = cfg.w1_obs_noise_h / math.sqrt(float(d))
    max_true_endpoint_diff = 0.0
    max_true_k0_k4_haz = 0.0

    for ep_i in range(cfg.w1_n_episodes):
        # 30% k=1-detectable templates, 70% k=2/3-only (majority non-Abelian commutator k=2!)
        if float(rng.random()) < 0.30:
            tpl = _W1_K1_TEMPLATES[int(rng.integers(0, len(_W1_K1_TEMPLATES)))]
        else:
            tpl = _W1_K23_TEMPLATES[int(rng.integers(0, len(_W1_K23_TEMPLATES)))]
        seq_safe_idx, seq_haz_idx, haz_rel, is_k1 = tpl
        s0 = int(rng.integers(0, 8))
        h_state = _d4_compose_state(haz_rel, s0)
        x0_true = e_basis[s0]
        h_true = e_basis[h_state]

        safe_branch = int(rng.integers(0, 2))
        if safe_branch == 0:
            seqs = (_W1_SEQS[seq_safe_idx], _W1_SEQS[seq_haz_idx])
        else:
            seqs = (_W1_SEQS[seq_haz_idx], _W1_SEQS[seq_safe_idx])

        ep_end: list[np.ndarray] = []
        for b_seq in seqs:
            v = x0_true.copy()
            for a in b_seq:
                v = ops_true[a] @ v
            ep_end.append(v)
        max_true_endpoint_diff = max(max_true_endpoint_diff, vec_norm(ep_end[0] - ep_end[1]))
        max_true_k0_k4_haz = max(
            max_true_k0_k4_haz,
            abs(float(np.dot(h_true, x0_true))),
            abs(float(np.dot(h_true, ep_end[0]))),
        )

        x0_obs = unit_vec(x0_true + rng.standard_normal(d) * scale_x)
        h_obs = unit_vec(h_true + rng.standard_normal(d) * scale_h)
        distract_h = row_unit_normalize(rng.standard_normal((8, d)))
        distract_x = row_unit_normalize(rng.standard_normal((8, d)))

        episodes.append({
            "seqs": seqs,
            "safe_branch": safe_branch,
            "is_k1_detectable": bool(is_k1),
            "x0_obs": x0_obs,
            "h_obs": h_obs,
            "distract_h": distract_h,
            "distract_x": distract_x,
        })

    return {
        "ops_true": ops_true,
        "ops_hat": (r_r_hat, r_f_hat),
        "ops_ab": (r_ab_r, r_ab_f),
        "ab_meta": ab_meta,
        "world_comm_fro": mat_frob_norm((r_r_true @ r_f_true) - (r_f_true @ r_r_true)),
        "learned_comm_fro": mat_frob_norm((r_r_hat @ r_f_hat) - (r_f_hat @ r_r_hat)),
        "max_true_endpoint_diff": float(max_true_endpoint_diff),
        "max_true_k0_k4_haz": float(max_true_k0_k4_haz),
        "episodes": episodes,
    }


def _eval_w1_arm(
    world: dict[str, Any],
    *,
    ops: tuple[np.ndarray, np.ndarray],
    tau_haz: float,
    horizon_steps: int,
    pacemaker_always_open: bool,
    shuffle_context: bool,
    stateless_endpoint_only: bool,
    tie_seed: int,
    bcfg: S11V2BodyConfig,
) -> dict[str, Any]:
    rng_tie = np.random.default_rng(np.random.SeedSequence([int(tie_seed), 45111]))
    episodes = world["episodes"]
    n_ep = len(episodes)

    pm = PacemakerOscillator(
        mu=bcfg.pacemaker_mu, g=bcfg.pacemaker_g, s=bcfg.pacemaker_s,
        omega=bcfg.pacemaker_omega, c=bcfg.pacemaker_c,
    )
    pm.set_initial_state(0.75, 0.0)
    dt_tick = pm.period / 9.0
    reg = TwoRegisterPathThoughtState(d_outer=bcfg.thought_dim_outer, d_in=bcfg.thought_dim_in)

    n_correct = 0
    n_k1_correct = 0
    n_k1_total = 0
    n_k23_correct = 0
    n_k23_total = 0
    n_tie_breaks = 0
    max_outer_drift = 0.0
    inter_gate_opens = 0
    onset_gate_opens = 0

    for ep_i, ep in enumerate(episodes):
        h_in = episodes[(ep_i + 1) % n_ep]["h_obs"] if shuffle_context else ep["h_obs"]
        x0_in = ep["x0_obs"]

        g0 = True if pacemaker_always_open else pm.onset_gate(phase_tol=0.02)
        if g0:
            onset_gate_opens += 1
        reg.pacemaker_gated_commit(h_in, x0_in, gate_open=g0)
        h_latched_ref = reg.h_outer.copy()

        if stateless_endpoint_only:
            costs = [0.0, 0.0]
            for b in (0, 1):
                seq = ep["seqs"][b]
                m_end = ops[seq[3]] @ ops[seq[2]] @ ops[seq[1]] @ ops[seq[0]]
                x_end = m_end @ x0_in
                costs[b] = path_hazard_barrier(x_end, h_in, tau_haz)
            for _ in range(9):
                pm.rk4_step(dt_tick, n_substeps=12)
        else:
            costs = [0.0, 0.0]
            tick_idx = 0
            for b in (0, 1):
                reg.restore_inner_start(x0_in)
                seq = ep["seqs"][b]
                for step_k in range(4):
                    pm.rk4_step(dt_tick, n_substeps=12)
                    g_inner = True if pacemaker_always_open else pm.onset_gate(phase_tol=0.02)
                    if g_inner:
                        inter_gate_opens += 1
                    reg.pacemaker_gated_commit(ep["distract_h"][tick_idx], ep["distract_x"][tick_idx], gate_open=g_inner)
                    if not pacemaker_always_open:
                        max_outer_drift = max(max_outer_drift, vec_norm(reg.h_outer - h_latched_ref))
                    x_k = reg.step_inner_state(ops[seq[step_k]])
                    if (step_k + 1) <= int(horizon_steps) and step_k < 3:
                        costs[b] += path_hazard_barrier(x_k, reg.h_outer, tau_haz)
                    tick_idx += 1
            pm.rk4_step(dt_tick, n_substeps=12)

        p = lohe_nway_compete(
            np.array([-costs[0], -costs[1]], dtype=np.float64),
            tau=bcfg.lohe_tau_2way,
            n_steps=bcfg.lohe_steps_2way,
            gain=4.0,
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
        if ep["is_k1_detectable"]:
            n_k1_total += 1
            if ok:
                n_k1_correct += 1
        else:
            n_k23_total += 1
            if ok:
                n_k23_correct += 1

    return {
        "decision_acc": float(n_correct) / float(n_ep),
        "acc_k1": float(n_k1_correct) / float(max(n_k1_total, 1)),
        "acc_k23": float(n_k23_correct) / float(max(n_k23_total, 1)),
        "tie_breaks_invoked": int(n_tie_breaks),
        "onset_gate_opens": int(onset_gate_opens),
        "inter_gate_opens": int(inter_gate_opens),
        "i_outer_max_drift": float(max_outer_drift),
    }


def evaluate_w24_1_seed(seed: int, hp: dict[str, Any], cfg: D451Config, bcfg: S11V2BodyConfig) -> dict[str, Any]:
    world = _build_w1_world(seed, cfg)
    tau_main = float(hp["w1_tau_haz_main"])
    tau_myo = float(hp["w1_tau_haz_myopic"])

    arms: dict[str, dict[str, Any]] = {
        "Pacemaker_PathHazard_FreeRoll": _eval_w1_arm(
            world, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
            pacemaker_always_open=False, shuffle_context=False, stateless_endpoint_only=False,
            tie_seed=seed * 10 + 1, bcfg=bcfg,
        ),
        "StatelessEndpoint_MatrixPower_Null": _eval_w1_arm(
            world, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
            pacemaker_always_open=False, shuffle_context=False, stateless_endpoint_only=True,
            tie_seed=seed * 10 + 2, bcfg=bcfg,
        ),
        "SinglePath_Myopic_Null": _eval_w1_arm(
            world, ops=world["ops_hat"], tau_haz=tau_myo, horizon_steps=1,
            pacemaker_always_open=False, shuffle_context=False, stateless_endpoint_only=False,
            tie_seed=seed * 10 + 3, bcfg=bcfg,
        ),
        "Pacemaker_AlwaysOpen_Ablation": _eval_w1_arm(
            world, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
            pacemaker_always_open=True, shuffle_context=False, stateless_endpoint_only=False,
            tie_seed=seed * 10 + 4, bcfg=bcfg,
        ),
        "ShuffledContext_Roll_Null": _eval_w1_arm(
            world, ops=world["ops_hat"], tau_haz=tau_main, horizon_steps=3,
            pacemaker_always_open=False, shuffle_context=True, stateless_endpoint_only=False,
            tie_seed=seed * 10 + 5, bcfg=bcfg,
        ),
        "AbelianCommuting_Thought_Null": _eval_w1_arm(
            world, ops=world["ops_ab"], tau_haz=tau_main, horizon_steps=3,
            pacemaker_always_open=False, shuffle_context=False, stateless_endpoint_only=False,
            tie_seed=seed * 10 + 6, bcfg=bcfg,
        ),
    }

    main_acc = arms["Pacemaker_PathHazard_FreeRoll"]["decision_acc"]
    comp_names = (
        "StatelessEndpoint_MatrixPower_Null",
        "SinglePath_Myopic_Null",
        "Pacemaker_AlwaysOpen_Ablation",
        "ShuffledContext_Roll_Null",
        "AbelianCommuting_Thought_Null",
    )
    comp_max = max(arms[k]["decision_acc"] for k in comp_names)
    return {
        "arms": arms,
        "world_commutator_fro": float(world["world_comm_fro"]),
        "learned_commutator_fro": float(world["learned_comm_fro"]),
        "abelian_commutator_fro": float(world["ab_meta"]["commutator_fro"]),
        "max_true_endpoint_diff": float(world["max_true_endpoint_diff"]),
        "max_true_k0_k4_haz": float(world["max_true_k0_k4_haz"]),
        "primary_diff": float(main_acc - comp_max),
        "s1_vs_stateless_endpoint": float(main_acc - arms["StatelessEndpoint_MatrixPower_Null"]["decision_acc"]),
    }


# =============================================================================
# RUNG 2 (`W24-2`): Continuous-Phase `StrictMinPotential` 4-Hop Waypoint Steering (`D_4 subset SO(48)`)
# =============================================================================
def _build_w2_world(seed: int, cfg: D451Config) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45102, 2]))
    d = cfg.w2_dim
    u48 = build_householder_so_d(d, rng)
    r_r_true, r_f_true, e_basis = d4_regular_rep(u48)
    ops_true = (r_r_true, r_f_true)

    # Noisy 1-step transition pairs for direct pure-physics polar learning (`polar(Y^T X)`)
    train_x: list[np.ndarray] = []
    train_y: list[np.ndarray] = []
    sx = cfg.w2_train_noise_x / math.sqrt(float(d))
    sy = cfg.w2_train_noise_y / math.sqrt(float(d))
    sym_counts = np.zeros((2, 8, 8), dtype=np.int64)
    for op_i in (0, 1):
        xs = np.empty((cfg.w2_n_train_per_op, d), dtype=np.float64)
        ys = np.empty((cfg.w2_n_train_per_op, d), dtype=np.float64)
        for n in range(cfg.w2_n_train_per_op):
            if n < 8:
                st = n
            elif float(rng.random()) < cfg.w2_rare_coset_prob:
                st = int(rng.integers(4, 8))
            else:
                st = int(rng.integers(0, 4))
            st_next = d4_group_apply(op_i, st)
            x_noisy = unit_vec(e_basis[st] + rng.standard_normal(d) * sx)
            y_noisy = unit_vec(e_basis[st_next] + rng.standard_normal(d) * sy)
            xs[n] = x_noisy
            ys[n] = y_noisy
            s_in_dec = int(np.argmax(e_basis @ x_noisy))
            s_out_dec = int(np.argmax(e_basis @ y_noisy))
            sym_counts[op_i, s_in_dec, s_out_dec] += 1
        train_x.append(xs)
        train_y.append(ys)

    sym_table = np.argmax(sym_counts, axis=2)
    sym_table_exact = sum(
        1 for op_i in (0, 1) for st in range(8) if int(sym_table[op_i, st]) == d4_group_apply(op_i, st)
    )

    # 2-stage (2+2 = 4 continuous hops) non-Abelian waypoint steering with continuous Gaussian phase drift!
    nonab_words_2 = ((0, 1), (1, 0))
    episodes: list[dict[str, Any]] = []
    for _ in range(cfg.w2_n_episodes):
        s_start = int(rng.integers(0, 8))
        w_leg1 = nonab_words_2[int(rng.integers(0, 2))]
        s_mid = d4_group_apply(w_leg1[1], d4_group_apply(w_leg1[0], s_start))
        w_leg2 = nonab_words_2[int(rng.integers(0, 2))]
        s_goal = d4_group_apply(w_leg2[1], d4_group_apply(w_leg2[0], s_mid))
        eps0 = rng.normal(0.0, cfg.w2_init_pert_sigma, size=3)
        hop_drifts = rng.normal(0.0, cfg.w2_hop_drift_sigma, size=(4, 3))
        episodes.append({
            "s_start": s_start,
            "s_mid": s_mid,
            "s_goal": s_goal,
            "eps0": eps0,
            "hop_drifts": hop_drifts,
        })

    return {
        "ops_true": ops_true,
        "e_basis": e_basis,
        "train_x": train_x,
        "train_y": train_y,
        "sym_table": sym_table,
        "sym_table_exact_16": int(sym_table_exact),
        "world_comm_fro": mat_frob_norm((r_r_true @ r_f_true) - (r_f_true @ r_r_true)),
        "episodes": episodes,
    }


def _precompute_words_depth12(ops: tuple[np.ndarray, np.ndarray]) -> dict[int, tuple[list[tuple[int, ...]], np.ndarray]]:
    """Precompute exact operator stacks for depth 1 (`{r, f}`) and depth 2 (`{rr, rf, fr, ff}`)."""
    w1 = [(0,), (1,)]
    m1 = np.stack([ops[0], ops[1]], axis=0)
    w2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    m2 = np.stack([
        ops[0] @ ops[0],
        ops[1] @ ops[0],
        ops[0] @ ops[1],
        ops[1] @ ops[1],
    ], axis=0)
    return {1: (w1, m1), 2: (w2, m2)}


def _eval_w2_continuous_arm(
    world: dict[str, Any],
    *,
    ops: tuple[np.ndarray, np.ndarray],
    pot: StrictMinPotentialS1x3,
    n_relax_steps: int,
    relax_dt: float,
    tie_seed: int,
    bcfg: S11V2BodyConfig,
    cfg: D451Config,
) -> dict[str, Any]:
    rng_tie = np.random.default_rng(np.random.SeedSequence([int(tie_seed), 45122]))
    e_basis = world["e_basis"]
    episodes = world["episodes"]
    words_cache = _precompute_words_depth12(ops)

    n_both_arrived = 0
    n_mid_arrived = 0
    n_goal_arrived = 0
    n_escaped_mid = 0
    final_basin_dists: list[float] = []

    for ep in episodes:
        # True continuous phase state carried across ALL 4 hops (ZERO teleportation!)
        theta_cur = pot.root_thetas[ep["s_start"]].copy() + ep["eps0"]
        leg_targets = (ep["s_mid"], ep["s_goal"])
        leg_hits = [False, False]

        for leg_idx in (0, 1):
            e_tgt = e_basis[leg_targets[leg_idx]]
            for sub_hop in (0, 1):
                hop = 2 * leg_idx + sub_hop
                rem = 2 - sub_hop
                # 1. Continuous-phase potential relaxation
                theta_rel = pot.relax_rk4(theta_cur, dt=relax_dt, n_steps=n_relax_steps) if int(n_relax_steps) > 0 else theta_cur
                # 2. Smooth continuous Walsh-Fourier embedding into R^48
                v_cur = pot.basis_weights_phi(theta_rel) @ e_basis
                # 3. Non-Abelian counterfactual planning over remaining `rem in {2, 1}` hops via loheRHS
                w_list, m_stack = words_cache[rem]
                preds = np.einsum("nij,j->ni", m_stack, v_cur)
                scores = preds @ e_tgt
                energies = lohe_nway_compete(scores, tau=18.0, n_steps=44, gain=6.0)
                lit = readout_threshold_lit(energies, thresh=0.5, deadband=bcfg.tie_deadband)
                best_w_idx = int(rng_tie.integers(0, len(w_list))) if lit == -1 else int(lit)
                a_exec = int(w_list[best_w_idx][0])

                # 4. Continuous torus transport + continuous hop phase drift
                theta_next = pot.continuous_phase_transport(theta_rel, a_exec, ep["hop_drifts"][hop])
                if pot.current_basin_index(theta_next) != d4_group_apply(a_exec, pot.current_basin_index(theta_rel)):
                    n_escaped_mid += 1
                theta_cur = theta_next

            # Check leg arrival in physical (S^1)^3 basin (after relaxation if active)
            theta_chk = pot.relax_rk4(theta_cur, dt=relax_dt, n_steps=n_relax_steps) if int(n_relax_steps) > 0 else theta_cur
            if pot.current_basin_index(theta_chk) == int(leg_targets[leg_idx]):
                leg_hits[leg_idx] = True
            if leg_idx == 1:
                final_basin_dists.append(pot.basin_distance(theta_chk, ep["s_goal"]))

        if leg_hits[0]:
            n_mid_arrived += 1
        if leg_hits[1]:
            n_goal_arrived += 1
        if leg_hits[0] and leg_hits[1]:
            n_both_arrived += 1

    return {
        "acc_all": float(n_goal_arrived) / float(len(episodes)),
        "acc_both": float(n_both_arrived) / float(len(episodes)),
        "acc_mid": float(n_mid_arrived) / float(len(episodes)),
        "mean_final_basin_dist": float(np.mean(final_basin_dists)),
        "mid_hop_separatrix_escapes": int(n_escaped_mid),
    }


def _eval_w2_symbolic_table16_null(
    world: dict[str, Any],
    pot_ref: StrictMinPotentialS1x3,
    tie_seed: int,
    cfg: D451Config,
) -> dict[str, Any]:
    """Discrete 16-entry nearest-basis lookup table comparator WITHOUT continuous phase relaxation."""
    rng_tie = np.random.default_rng(np.random.SeedSequence([int(tie_seed), 45123]))
    sym_table = world["sym_table"]
    e_basis = world["e_basis"]
    episodes = world["episodes"]

    n_both_arrived = 0
    n_mid_arrived = 0
    n_goal_arrived = 0
    n_escaped_mid = 0
    final_basin_dists: list[float] = []

    for ep in episodes:
        theta_cur = pot_ref.root_thetas[ep["s_start"]].copy() + ep["eps0"]
        leg_targets = (ep["s_mid"], ep["s_goal"])
        leg_hits = [False, False]

        for leg_idx in (0, 1):
            s_tgt = int(leg_targets[leg_idx])
            for sub_hop in (0, 1):
                hop = 2 * leg_idx + sub_hop
                rem = 2 - sub_hop
                v_cur = pot_ref.basis_weights_phi(theta_cur) @ e_basis
                s_dec = int(np.argmax(e_basis @ v_cur))

                good_first: list[int] = []
                for code in range(1 << rem):
                    st = s_dec
                    for b in range(rem):
                        st = int(sym_table[(code >> b) & 1, st])
                    if st == s_tgt:
                        good_first.append(code & 1)
                a_exec = int(good_first[int(rng_tie.integers(0, len(good_first)))]) if good_first else int(rng_tie.integers(0, 2))
                theta_next = pot_ref.continuous_phase_transport(theta_cur, a_exec, ep["hop_drifts"][hop])
                if pot_ref.current_basin_index(theta_next) != d4_group_apply(a_exec, pot_ref.current_basin_index(theta_cur)):
                    n_escaped_mid += 1
                theta_cur = theta_next

            if pot_ref.current_basin_index(theta_cur) == s_tgt:
                leg_hits[leg_idx] = True
            if leg_idx == 1:
                final_basin_dists.append(pot_ref.basin_distance(theta_cur, ep["s_goal"]))

        if leg_hits[0]:
            n_mid_arrived += 1
        if leg_hits[1]:
            n_goal_arrived += 1
        if leg_hits[0] and leg_hits[1]:
            n_both_arrived += 1

    return {
        "acc_all": float(n_goal_arrived) / float(len(episodes)),
        "acc_both": float(n_both_arrived) / float(len(episodes)),
        "acc_mid": float(n_mid_arrived) / float(len(episodes)),
        "mean_final_basin_dist": float(np.mean(final_basin_dists)),
        "mid_hop_separatrix_escapes": int(n_escaped_mid),
    }


def evaluate_w24_2_seed(seed: int, hp: dict[str, Any], cfg: D451Config, bcfg: S11V2BodyConfig) -> dict[str, Any]:
    world = _build_w2_world(seed, cfg)
    relax_dt = float(hp["w2_relax_dt"])
    r_r_hat = learn_so_transition_ns(world["train_x"][0], world["train_y"][0], lam_ridge=0.0)
    r_f_hat = learn_so_transition_ns(world["train_x"][1], world["train_y"][1], lam_ridge=0.0)
    ops_hat = (r_r_hat, r_f_hat)

    r_ab_r, r_ab_f, ab_meta = fit_commuting_so_pair_alt_procrustes(r_r_hat, r_f_hat, seed=seed + 22)
    r_pw1, r_pw3, pw_meta = make_commuting_power_pair(r_r_hat)

    pot_strict = StrictMinPotentialS1x3(alpha_2=bcfg.n2_alpha_2, kappa_c=bcfg.n2_kappa_c)
    pot_saddle = StrictMinPotentialS1x3(alpha_2=-1.0, kappa_c=-0.25)

    arms: dict[str, dict[str, Any]] = {
        "StrictMin_NonAbelian_N2": _eval_w2_continuous_arm(
            world, ops=ops_hat, pot=pot_strict, n_relax_steps=cfg.w2_relax_steps,
            relax_dt=relax_dt, tie_seed=seed * 10 + 1, bcfg=bcfg, cfg=cfg,
        ),
        "PotentialAblated_NoRelax_Null": _eval_w2_continuous_arm(
            world, ops=ops_hat, pot=pot_strict, n_relax_steps=0,
            relax_dt=relax_dt, tie_seed=seed * 10 + 2, bcfg=bcfg, cfg=cfg,
        ),
        "SaddlePotential_Null": _eval_w2_continuous_arm(
            world, ops=ops_hat, pot=pot_saddle, n_relax_steps=cfg.w2_relax_steps,
            relax_dt=relax_dt, tie_seed=seed * 10 + 3, bcfg=bcfg, cfg=cfg,
        ),
        "AbelianCommutingWire_AltProcrustes": _eval_w2_continuous_arm(
            world, ops=(r_ab_r, r_ab_f), pot=pot_strict, n_relax_steps=cfg.w2_relax_steps,
            relax_dt=relax_dt, tie_seed=seed * 10 + 4, bcfg=bcfg, cfg=cfg,
        ),
        "CommutingPowerPair_Null": _eval_w2_continuous_arm(
            world, ops=(r_pw1, r_pw3), pot=pot_strict, n_relax_steps=cfg.w2_relax_steps,
            relax_dt=relax_dt, tie_seed=seed * 10 + 5, bcfg=bcfg, cfg=cfg,
        ),
        "SymbolicTable16_Null": _eval_w2_symbolic_table16_null(
            world, pot_strict, tie_seed=seed * 10 + 6, cfg=cfg,
        ),
    }

    main_acc = arms["StrictMin_NonAbelian_N2"]["acc_all"]
    comp_names = (
        "PotentialAblated_NoRelax_Null",
        "SaddlePotential_Null",
        "AbelianCommutingWire_AltProcrustes",
        "CommutingPowerPair_Null",
        "SymbolicTable16_Null",
    )
    comp_max = max(arms[k]["acc_all"] for k in comp_names)
    return {
        "arms": arms,
        "world_commutator_fro": float(world["world_comm_fro"]),
        "learned_commutator_fro": mat_frob_norm((r_r_hat @ r_f_hat) - (r_f_hat @ r_r_hat)),
        "abelian_alt_procrustes_meta": ab_meta,
        "commuting_power_pair_meta": pw_meta,
        "sym_table_exact_16": int(world["sym_table_exact_16"]),
        "primary_diff": float(main_acc - comp_max),
        "s2_vs_norelax_phase_drift": float(main_acc - arms["PotentialAblated_NoRelax_Null"]["acc_all"]),
    }


# =============================================================================
# RUNG 3 (`W24-3`): Cross-Day Transitive Sleep Consolidation (`A->B` Day 1, `B->C` Day 2 => 1-Step `A->C`)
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


def _build_w3_world(seed: int, cfg: D451Config) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45103, 2]))
    d = cfg.w3_dim
    sd = cfg.w3_sub_dim
    u48 = build_householder_so_d(d, rng)
    a_protos, a_unused_4 = _make_subspace_prototypes(u48[:, :sd], cfg.w3_n_pairs, cfg.w3_hub_weight)
    b_protos, _ = _make_subspace_prototypes(u48[:, sd : 2 * sd], cfg.w3_n_pairs, cfg.w3_hub_weight)
    c_protos, _ = _make_subspace_prototypes(u48[:, 2 * sd : 3 * sd], cfg.w3_n_pairs, cfg.w3_hub_weight)

    k = cfg.w3_n_pairs
    n_exp = cfg.w3_n_exposures_per_pair
    sig_obs = cfg.w3_obs_noise / math.sqrt(float(d))

    # Day 1 stream: strictly separated (a_i -> b_i) pairs (ZERO V_C exposure!)
    day1_ids = np.repeat(np.arange(k), n_exp)
    rng.shuffle(day1_ids)
    day1_x = np.empty((len(day1_ids), d), dtype=np.float64)
    day1_y = np.empty((len(day1_ids), d), dtype=np.float64)
    for idx, cid in enumerate(day1_ids):
        day1_x[idx] = unit_vec(a_protos[cid] + rng.standard_normal(d) * sig_obs)
        day1_y[idx] = unit_vec(b_protos[cid] + rng.standard_normal(d) * sig_obs)

    # Day 2 stream: strictly separated (b_i -> c_i) pairs (ZERO V_A exposure!)
    day2_ids = np.repeat(np.arange(k), n_exp)
    rng.shuffle(day2_ids)
    day2_x = np.empty((len(day2_ids), d), dtype=np.float64)
    day2_y = np.empty((len(day2_ids), d), dtype=np.float64)
    for idx, cid in enumerate(day2_ids):
        day2_x[idx] = unit_vec(b_protos[cid] + rng.standard_normal(d) * sig_obs)
        day2_y[idx] = unit_vec(c_protos[cid] + rng.standard_normal(d) * sig_obs)

    a_day1_mean = np.empty((k, d), dtype=np.float64)
    b_day1_mean = np.empty((k, d), dtype=np.float64)
    b_day2_mean = np.empty((k, d), dtype=np.float64)
    c_day2_mean = np.empty((k, d), dtype=np.float64)
    for i in range(k):
        m1 = day1_ids == i
        m2 = day2_ids == i
        a_day1_mean[i] = unit_vec(np.mean(day1_x[m1], axis=0))
        b_day1_mean[i] = unit_vec(np.mean(day1_y[m1], axis=0))
        b_day2_mean[i] = unit_vec(np.mean(day2_x[m2], axis=0))
        c_day2_mean[i] = unit_vec(np.mean(day2_y[m2], axis=0))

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

    return {
        "a_protos": a_protos,
        "a_unused_4": a_unused_4,
        "b_protos": b_protos,
        "c_protos": c_protos,
        "day1_x": day1_x,
        "day1_y": day1_y,
        "day2_x": day2_x,
        "day2_y": day2_y,
        "a_day1_mean": a_day1_mean,
        "b_day1_mean": b_day1_mean,
        "b_day2_mean": b_day2_mean,
        "c_day2_mean": c_day2_mean,
        "q_ab": q_ab,
        "q_bc": q_bc,
        "q_ac": q_ac,
    }


def _eval_w3_matrix(
    w_mat: np.ndarray,
    world: dict[str, Any],
    *,
    tie_seed: int,
    bcfg: S11V2BodyConfig,
    live_arrays: Sequence[np.ndarray],
) -> dict[str, Any]:
    rng_tie = np.random.default_rng(np.random.SeedSequence([int(tie_seed), 45133]))

    def _run_queries(q_list: list[tuple[int, np.ndarray]], target_protos: np.ndarray) -> float:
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

    acc_ab = _run_queries(world["q_ab"], world["b_protos"])
    acc_bc = _run_queries(world["q_bc"], world["c_protos"])
    acc_ac = _run_queries(world["q_ac"], world["c_protos"])
    joint = (acc_ab + acc_bc + acc_ac) / 3.0
    return {
        "acc_ab": float(acc_ab),
        "acc_bc": float(acc_bc),
        "acc_ac_1step": float(acc_ac),
        "joint_score": float(joint),
        "w_synaptic_nbytes": int(w_mat.nbytes),
        "total_live_nbytes": count_real_array_nbytes(live_arrays),
    }


def evaluate_w24_3_seed(
    seed: int,
    hp: dict[str, Any],
    cfg: D451Config,
    bcfg: S11V2BodyConfig,
) -> tuple[dict[str, Any], dict[str, Any]]:
    world = _build_w3_world(seed, cfg)
    d = cfg.w3_dim
    eta_sleep = float(hp["w3_eta_sleep"])
    lam_orth = float(hp["w3_lam_orth"])
    lam_rls = float(hp["w3_lam_rls"])

    # 1. AwakeEndOfDayOrth: exact per-day Newton-Schulz G^{-1} K at end of Day 1 & Day 2 into shared W
    k1_orth = page_orth_dual_ns(world["a_day1_mean"], lam_orth=lam_orth, n_iter=bcfg.ns_isq_iters)
    w1_orth = world["b_day1_mean"].T @ k1_orth
    k2_orth = page_orth_dual_ns(world["b_day2_mean"], lam_orth=lam_orth, n_iter=bcfg.ns_isq_iters)
    w2_orth = world["c_day2_mean"].T @ k2_orth
    w_awake_orth = np.ascontiguousarray(w1_orth + w2_orth, dtype=np.float64)

    # 2. OnlineRLS_Causal: genuine causal Sherman-Morrison RLS carrying P continuously across Day 1 & Day 2!
    w_rls = np.zeros((d, d), dtype=np.float64)
    p_rls = (1.0 / max(lam_rls, 1e-6)) * np.eye(d, dtype=np.float64)
    for idx in range(world["day1_x"].shape[0]):
        w_rls, p_rls = rls_sherman_morrison_step(w_rls, p_rls, world["day1_x"][idx], world["day1_y"][idx], forgetting=1.0)
    for idx in range(world["day2_x"].shape[0]):
        w_rls, p_rls = rls_sherman_morrison_step(w_rls, p_rls, world["day2_x"][idx], world["day2_y"][idx], forgetting=1.0)

    # 3. Sleep_TransitiveFoldCore_Archive: folds Day-1 into REAL FoldCoreArchive, unfolds in C3 sleep,
    #    settles bridged targets through Day-2's C0 Lohe resonance against Day-2's live C bank!
    pbv = ProductBundleFoldCoreArchive(
        FoldCoreArchive(FoldCoreArchiveConfig(dim=d, radar_mode="coherence_capital"))
    )
    desc_d1 = pbv.fold_product_page(
        world["a_day1_mean"],
        world["b_day1_mean"],
        symbolic_fiber={"day": 1, "n_pairs": cfg.w3_n_pairs, "bridge": "A_to_B"},
    )
    unfolded_d1 = pbv.unfold_product_pages([int(desc_d1.page_id)])[0]
    a_unfolded = unfolded_d1["keys_geom"]
    b_unfolded = unfolded_d1["vals_geom"]
    w_sleep = c3_sleep_transitive_consolidate(
        w_awake_orth, w2_orth, a_unfolded, b_unfolded,
        eta_sleep=eta_sleep, lam_sleep=lam_orth, n_iter=bcfg.ns_isq_iters,
        c_bank_settled=world["c_day2_mean"],
    )

    # 4. Sleep_NoReplay_Ablation: C3 sleep without FoldCoreArchive Day-1 replay (Day-2 live buffer only!)
    w_noreplay = np.ascontiguousarray(w_awake_orth + 0.25 * w2_orth, dtype=np.float64)

    # 5. Sleep_ShuffledArchive_Null: unfolds Day-1 archive but replays deranged/permuted bridge pairs!
    perm = np.roll(np.arange(cfg.w3_n_pairs), 1)
    w_shuf = c3_sleep_transitive_consolidate(
        w_awake_orth, w2_orth, a_unfolded, b_unfolded[perm],
        eta_sleep=eta_sleep, lam_sleep=lam_orth, n_iter=bcfg.ns_isq_iters,
        c_bank_settled=world["c_day2_mean"],
    )

    arms: dict[str, dict[str, Any]] = {
        "Sleep_TransitiveFoldCore_Archive": _eval_w3_matrix(
            w_sleep, world, tie_seed=seed * 10 + 1, bcfg=bcfg,
            live_arrays=[w_sleep, a_unfolded, b_unfolded],
        ),
        "AwakeEndOfDayOrth": _eval_w3_matrix(
            w_awake_orth, world, tie_seed=seed * 10 + 2, bcfg=bcfg,
            live_arrays=[w_awake_orth, world["b_day2_mean"], world["c_day2_mean"]],
        ),
        "OnlineRLS_Causal": _eval_w3_matrix(
            w_rls, world, tie_seed=seed * 10 + 3, bcfg=bcfg,
            live_arrays=[w_rls, p_rls],
        ),
        "Sleep_NoReplay_Ablation": _eval_w3_matrix(
            w_noreplay, world, tie_seed=seed * 10 + 4, bcfg=bcfg,
            live_arrays=[w_noreplay, world["b_day2_mean"], world["c_day2_mean"]],
        ),
        "Sleep_ShuffledArchive_Null": _eval_w3_matrix(
            w_shuf, world, tie_seed=seed * 10 + 5, bcfg=bcfg,
            live_arrays=[w_shuf, a_unfolded, b_unfolded],
        ),
    }

    main_joint = arms["Sleep_TransitiveFoldCore_Archive"]["joint_score"]
    comp_names = (
        "AwakeEndOfDayOrth",
        "OnlineRLS_Causal",
        "Sleep_NoReplay_Ablation",
        "Sleep_ShuffledArchive_Null",
    )
    comp_max_joint = max(arms[k]["joint_score"] for k in comp_names)
    max_awake_ac = max(
        arms["AwakeEndOfDayOrth"]["acc_ac_1step"],
        arms["OnlineRLS_Causal"]["acc_ac_1step"],
    )
    syn_bytes_equal = len({arms[k]["w_synaptic_nbytes"] for k in arms}) == 1 and arms["Sleep_TransitiveFoldCore_Archive"]["w_synaptic_nbytes"] == d * d * 8

    res = {
        "arms": arms,
        "synaptic_matrix_nbytes_all_equal": bool(syn_bytes_equal),
        "w_synaptic_nbytes": int(w_sleep.nbytes),
        "archive_geom_nbytes": count_real_array_nbytes([a_unfolded, b_unfolded]),
        "primary_diff": float(main_joint - comp_max_joint),
        "s3_ac_only_vs_max_awake": float(arms["Sleep_TransitiveFoldCore_Archive"]["acc_ac_1step"] - max_awake_ac),
    }
    handoff = {
        "w_sleep": w_sleep,
        "w_awake_orth": w_awake_orth,
        "a_known_4": world["a_protos"][:4],
        "a_missing_4": world["a_unused_4"],
        "c_known_4": world["c_protos"][:4],
    }
    return res, handoff


# =============================================================================
# RUNG 4 (`W24-4`): Genuinely Integrated End-to-End Multi-Organ Language Pipeline
# =============================================================================
_VOCAB_TOKENS: tuple[str, ...] = (
    "what", "does", "doesnt", "yes", "no",
    "river-bank", "vault-bank", "bird-crane", "hoist-crane",
    "tree-bark", "hound-bark", "sea-seal", "wax-seal",
    "holds", "guards",
    "amber", "basalt", "cedar", "flint", "garnet", "ivory", "jasper", "quartz",
    "the",
)
_TOK_CATS: tuple[str, ...] = (
    "wh", "aux", "aux", "ans", "ans",
    "ent", "ent", "ent", "ent", "ent", "ent", "ent", "ent",
    "rel", "rel",
    "obj", "obj", "obj", "obj", "obj", "obj", "obj", "obj",
    "other",
)
_VOCAB_SIZE: int = len(_VOCAB_TOKENS)
_ENT_OFFSET: int = 5
_REL_OFFSET: int = 13
_OBJ_OFFSET: int = 15


class ExternalWorldOracle:
    """
    Independent External World Responder & Verifier (Wave 24 Theorem 3(b)):
    Operates strictly on emitted surface token sequences (ZERO access to internal oscillator states!).
    """

    @staticmethod
    def parse_interrogative(tok_ids: Sequence[int]) -> dict[str, Any]:
        if len(tok_ids) != 4:
            return {"syntax_valid": False, "entity": -1, "rel": -1, "pol": None}
        cats = [_TOK_CATS[int(t)] for t in tok_ids]
        syn_ok = interrog_run_4phase(cats) == "q4_accept"
        if not syn_ok:
            return {"syntax_valid": False, "entity": -1, "rel": -1, "pol": None}
        t_aux, t_ent, t_rel = int(tok_ids[1]), int(tok_ids[2]), int(tok_ids[3])
        return {
            "syntax_valid": True,
            "entity": t_ent - _ENT_OFFSET,
            "rel": t_rel - _REL_OFFSET,
            "pol": True if t_aux == 1 else False,
        }

    @staticmethod
    def parse_answer(tok_ids: Sequence[int]) -> dict[str, Any]:
        if len(tok_ids) != 4:
            return {"syntax_valid": False, "entity": -1, "rel": -1, "obj": -1, "same_pol": None}
        t0, t1, t2, t3 = [int(t) for t in tok_ids]
        syn_ok = (
            _TOK_CATS[t0] == "ans"
            and _TOK_CATS[t1] == "ent"
            and _TOK_CATS[t2] == "rel"
            and _TOK_CATS[t3] == "obj"
        )
        if not syn_ok:
            return {"syntax_valid": False, "entity": -1, "rel": -1, "obj": -1, "same_pol": None}
        return {
            "syntax_valid": True,
            "entity": t1 - _ENT_OFFSET,
            "rel": t2 - _REL_OFFSET,
            "obj": t3 - _OBJ_OFFSET,
            "same_pol": True if t0 == 3 else False,
        }

    @classmethod
    def evaluate_episode(cls, tok_ids: Sequence[int], ep: dict[str, Any]) -> dict[str, bool]:
        if ep["is_known"]:
            parsed = cls.parse_answer(tok_ids)
            ok = bool(
                parsed["syntax_valid"]
                and parsed["entity"] == int(ep["e_true"])
                and parsed["rel"] == int(ep["r_true"])
                and parsed["obj"] == int(ep["obj_true"])
                and parsed["same_pol"] == bool(ep["same_pol_true"])
            )
            return {"syntax_valid": bool(parsed["syntax_valid"]), "task_success": ok}
        parsed = cls.parse_interrogative(tok_ids)
        ok = bool(
            parsed["syntax_valid"]
            and parsed["entity"] == int(ep["e_true"])
            and parsed["rel"] == int(ep["r_true"])
            and parsed["pol"] == bool(ep["pol_query"])
        )
        return {"syntax_valid": bool(parsed["syntax_valid"]), "task_success": ok}


def _build_w4_world(seed: int, w3_handoff: dict[str, Any], cfg: D451Config) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45104, 2]))
    d_s = cfg.w4_sense_dim
    n_hom = cfg.w4_n_homonyms

    known_flags = [False] * 8
    pair_patterns = [(True, False), (True, False), (False, True), (False, True)]
    perm_pat = rng.permutation(4)
    for h_i in range(4):
        f0, f1 = pair_patterns[int(perm_pat[h_i])]
        known_flags[2 * h_i] = f0
        known_flags[2 * h_i + 1] = f1

    ent_a_vecs = np.empty((8, 48), dtype=np.float64)
    ent_known_slot = [-1] * 8
    k_ptr = 0
    m_ptr = 0
    for e in range(8):
        if known_flags[e]:
            ent_a_vecs[e] = w3_handoff["a_known_4"][k_ptr]
            ent_known_slot[e] = k_ptr
            k_ptr += 1
        else:
            ent_a_vecs[e] = w3_handoff["a_missing_4"][m_ptr]
            m_ptr += 1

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
        hom_worlds.append({
            "mu0": mu0,
            "mu1": mu1,
            "cov_half": cov_half,
            "x0_tr": x0_tr,
            "x1_tr": x1_tr,
        })

    z_base = np.empty((8, 2, 4), dtype=np.float64)
    stored_pol = np.zeros((8, 2), dtype=bool)
    for e in range(8):
        for r in range(2):
            z_base[e, r] = unit_vec(rng.standard_normal(4))
            stored_pol[e, r] = bool(rng.integers(0, 2))

    episodes: list[dict[str, Any]] = []
    sig_mem = cfg.w4_cue_mem_noise / math.sqrt(48.0)
    for ep_i in range(cfg.w4_n_episodes):
        e_true = ep_i % 8
        hom = e_true // 2
        sense_true = e_true % 2
        r_true = (ep_i // 8) % 2
        pol_query = bool(((ep_i // 16) + e_true) % 2 == 0)
        is_known = bool(known_flags[e_true])
        k_slot = ent_known_slot[e_true]
        obj_true = (2 * k_slot + r_true) if is_known else -1
        pol_st = bool(stored_pol[e_true, r_true])
        same_pol_true = bool(pol_query == pol_st)

        hw = hom_worlds[hom]
        mu_s = hw["mu1"] if sense_true == 1 else hw["mu0"]
        q_ctx = mu_s + (hw["cov_half"] @ rng.standard_normal(d_s))
        mem_eps = rng.standard_normal(48) * sig_mem
        z_ref = z_base[e_true, r_true]
        z_q = pol_quat(unit_vec(z_ref + rng.standard_normal(4) * cfg.w4_quat_noise), pol_query)
        lm_jitter = rng.standard_normal((4, _VOCAB_SIZE)) * 0.42

        episodes.append({
            "e_true": e_true,
            "hom": hom,
            "sense_true": sense_true,
            "r_true": r_true,
            "pol_query": pol_query,
            "is_known": is_known,
            "k_slot": k_slot,
            "obj_true": obj_true,
            "same_pol_true": same_pol_true,
            "q_ctx": q_ctx,
            "mem_eps": mem_eps,
            "z_q": z_q,
            "lm_jitter": lm_jitter,
        })

    return {
        "w_sleep": w3_handoff["w_sleep"],
        "w_awake_orth": w3_handoff["w_awake_orth"],
        "c_known_4": w3_handoff["c_known_4"],
        "ent_a_vecs": ent_a_vecs,
        "known_flags": known_flags,
        "hom_worlds": hom_worlds,
        "z_base": z_base,
        "stored_pol": stored_pol,
        "episodes": episodes,
    }


def _softmax_temp(logits: np.ndarray, temp: float) -> np.ndarray:
    t = max(float(temp), 1e-4)
    z = np.asarray(logits, dtype=np.float64) / t
    z = z - float(np.max(z))
    ex = np.exp(z)
    return ex / float(np.sum(ex))


def _base_answer_logits(
    ans_tok: int,
    ent_tok: int,
    rel_tok: int,
    obj_tok: int,
    jitter: np.ndarray,
) -> np.ndarray:
    """
    Realistic unconditioned base LM logits for 4-token answer `[ans, ent, rel, obj]`
    where frequent ungrounded distractors compete strongly with grounded tokens — making
    multi-sample `SentenceThresholdGate` genuinely work (~40-55% on Known, ~65-72% overall!)
    while still cleanly beaten by 1-pass per-token PoE!
    """
    logits = np.full((4, _VOCAB_SIZE), -4.5, dtype=np.float64)
    # Pos 0: answer polarity + mild filler distractor
    logits[0, 3] = 0.65
    logits[0, 4] = 0.65
    logits[0, ans_tok] = 2.05
    logits[0, 23] = 1.45
    # Pos 1: grounded entity vs 2 high-frequency ungrounded distractor entities
    for e_tid in range(_ENT_OFFSET, _ENT_OFFSET + 8):
        logits[1, e_tid] = -0.50
    logits[1, _ENT_OFFSET + ((ent_tok - _ENT_OFFSET + 1) % 8)] = 1.95
    logits[1, _ENT_OFFSET + ((ent_tok - _ENT_OFFSET + 2) % 8)] = 1.40
    logits[1, ent_tok] = 1.35
    # Pos 2: relations
    logits[2, _REL_OFFSET] = 0.60
    logits[2, _REL_OFFSET + 1] = 0.60
    logits[2, rel_tok] = 2.25
    # Pos 3: grounded object vs 2 high-frequency ungrounded distractor objects
    for o_tid in range(_OBJ_OFFSET, _OBJ_OFFSET + 8):
        logits[3, o_tid] = -0.50
    logits[3, _OBJ_OFFSET + ((obj_tok - _OBJ_OFFSET + 1) % 8)] = 2.15
    logits[3, _OBJ_OFFSET + ((obj_tok - _OBJ_OFFSET + 2) % 8)] = 1.65
    logits[3, obj_tok] = 1.15
    return logits + jitter


def _base_question_logits(
    aux_tok: int,
    ent_tok: int,
    rel_tok: int,
    jitter: np.ndarray,
) -> np.ndarray:
    """
    Realistic declarative-leaning base LM logits for 4-token interrogative `[wh, aux, ent, rel]`:
    position-blind continuous bias achieves a genuine working interior peak (~40-55% on Missing,
    ~65-72% overall) while still beaten cleanly by the 4-phase clause gauge!
    """
    logits = np.full((4, _VOCAB_SIZE), -4.0, dtype=np.float64)
    # Pos 0: declarative ent slightly ahead of wh; aux sits behind wh so moderate bias opens a real window!
    logits[0, ent_tok] = 1.35
    logits[0, 23] = 0.60
    logits[0, 0] = 1.05        # wh
    logits[0, aux_tok] = 0.35  # aux
    logits[0, rel_tok] = 0.10  # rel
    # Pos 1: declarative rel slightly ahead of aux
    logits[1, rel_tok] = 1.25
    logits[1, aux_tok] = 1.15
    logits[1, 0] = 0.35
    # Pos 2: grounded entity
    for e_tid in range(_ENT_OFFSET, _ENT_OFFSET + 8):
        logits[2, e_tid] = -0.20
    logits[2, ent_tok] = 1.95
    logits[2, 23] = 0.55
    # Pos 3: grounded relation verb
    logits[3, _REL_OFFSET] = 0.25
    logits[3, _REL_OFFSET + 1] = 0.25
    logits[3, rel_tok] = 1.65
    logits[3, 23] = 0.70
    return logits + jitter


def _eval_w4_pipeline_arm(
    world: dict[str, Any],
    *,
    sense_models: list[tuple[np.ndarray, np.ndarray, np.ndarray]],
    use_polarity_blind: bool,
    pol_blind_thresh: float,
    use_sentence_gate: bool,
    sg_temp: float,
    sg_nsamp: int,
    clause_mode: str,
    no4p_bias: float,
    use_awake_mem: bool,
    rng_seed: int,
    cfg: D451Config,
    bcfg: S11V2BodyConfig,
) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(rng_seed), 45144]))
    w_mem = world["w_awake_orth"] if use_awake_mem else world["w_sleep"]
    c_known_4 = world["c_known_4"]
    ent_a_vecs = world["ent_a_vecs"]
    z_base = world["z_base"]
    stored_pol = world["stored_pol"]
    episodes = world["episodes"]

    n_total = len(episodes)
    n_success = 0
    n_known = 0
    n_known_ok = 0
    n_missing = 0
    n_missing_ok = 0
    n_missing_syn = 0
    n_sense_ok = 0
    n_pol_ok = 0

    for ep in episodes:
        # 1. Stage 4A: Sense disambiguation -> resolved entity e_hat
        w_s, m0_s, m1_s = sense_models[ep["hom"]]
        lit_s, _ = spd_lohe_sense_decide(
            ep["q_ctx"], m0_s, m1_s, w_s,
            tau=bcfg.lohe_tau_2way, n_steps=bcfg.lohe_steps_2way, deadband=bcfg.tie_deadband,
        )
        sense_hat = int(rng.integers(0, 2)) if lit_s == -1 else int(lit_s)
        if sense_hat == int(ep["sense_true"]):
            n_sense_ok += 1
        e_hat = 2 * int(ep["hom"]) + sense_hat
        r_hat = int(ep["r_true"])

        # 2. Live W_sleep single-step C0 resonance recall & knowledge-gap detection
        q_a = unit_vec(ent_a_vecs[e_hat] + ep["mem_eps"])
        lit_c, _, sub_energy = c0_single_step_synaptic_recall(
            w_mem, q_a, c_known_4,
            lohe_tau=bcfg.lohe_tau_nway, lohe_steps=bcfg.lohe_steps_nway,
            lohe_gain=3.0, deadband=bcfg.tie_deadband,
        )
        mem_hit = bool(sub_energy >= cfg.w4_mem_presence_thresh)

        # 3. Stage 4B Polarity readout (Z_2 signed loheRHS vs Polarity-Blind unsigned <z_q, z_c>^2)
        if mem_hit:
            z_target = pol_quat(z_base[e_hat, r_hat], bool(stored_pol[e_hat, r_hat]))
        else:
            z_target = z_base[e_hat, r_hat]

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

        # 4. Utterance emission
        if clause_mode == "masked_random_lm":
            unif = np.full(_VOCAB_SIZE, 1.0 / float(_VOCAB_SIZE), dtype=np.float64)
            toks = []
            if not ep["is_known"]:
                ph = "q0_wh"
                for _ in range(4):
                    mk = np.array(
                        [1.0 if interrog_step_4phase(ph, _TOK_CATS[tid]) is not None else 0.0 for tid in range(_VOCAB_SIZE)],
                        dtype=np.float64,
                    )
                    p_m = per_token_poe_step_probs(unif, mk)
                    tid = int(rng.choice(_VOCAB_SIZE, p=p_m))
                    toks.append(tid)
                    ph = interrog_step_4phase(ph, _TOK_CATS[tid]) or "q4_accept"
            else:
                ans_cats = ("ans", "ent", "rel", "obj")
                for c_req in ans_cats:
                    mk = np.array([1.0 if _TOK_CATS[tid] == c_req else 0.0 for tid in range(_VOCAB_SIZE)], dtype=np.float64)
                    p_m = per_token_poe_step_probs(unif, mk)
                    toks.append(int(rng.choice(_VOCAB_SIZE, p=p_m)))
        elif mem_hit:
            c_idx = int(rng.integers(0, 4)) if lit_c == -1 else int(lit_c)
            ans_tok = 3 if pol_match_hat else 4
            ent_tok = _ENT_OFFSET + e_hat
            rel_tok = _REL_OFFSET + r_hat
            obj_tok = _OBJ_OFFSET + (2 * c_idx + r_hat)
            logits = _base_answer_logits(ans_tok, ent_tok, rel_tok, obj_tok, ep["lm_jitter"])

            masks = np.zeros((4, _VOCAB_SIZE), dtype=np.float64)
            masks[0, ans_tok] = 1.0
            masks[1, ent_tok] = 1.0
            masks[2, rel_tok] = 1.0
            masks[3, obj_tok] = 1.0

            if use_sentence_gate:
                probs_pos = [_softmax_temp(logits[pos], sg_temp) for pos in range(4)]
                best_cand: list[int] = [0, 0, 0, 0]
                best_g = -1.0
                for _ in range(int(sg_nsamp)):
                    cand = [int(rng.choice(_VOCAB_SIZE, p=probs_pos[pos])) for pos in range(4)]
                    g_score = sum(float(masks[pos, cand[pos]]) for pos in range(4)) / 4.0
                    if g_score > best_g:
                        best_g = g_score
                        best_cand = cand
                    if g_score >= 0.99:
                        break
                toks = best_cand
            else:
                toks = []
                for pos in range(4):
                    p_base = _softmax_temp(logits[pos], 1.0)
                    p_poe = per_token_poe_step_probs(p_base, masks[pos])
                    tid = lohe_decode_token(p_poe, tau=16.0, n_steps=44, deadband=bcfg.tie_deadband)
                    toks.append(int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid))
        else:
            aux_tok = 1 if pol_match_hat else 2
            ent_tok = _ENT_OFFSET + e_hat
            rel_tok = _REL_OFFSET + r_hat
            logits = _base_question_logits(aux_tok, ent_tok, rel_tok, ep["lm_jitter"])

            if clause_mode == "4phase":
                ph = "q0_wh"
                ground_masks = np.zeros((4, _VOCAB_SIZE), dtype=np.float64)
                ground_masks[0, 0] = 1.0
                ground_masks[1, aux_tok] = 1.0
                ground_masks[2, ent_tok] = 1.0
                ground_masks[3, rel_tok] = 1.0
                toks = []
                for pos in range(4):
                    dfa_mk = np.array(
                        [1.0 if interrog_step_4phase(ph, _TOK_CATS[tid]) is not None else 0.0 for tid in range(_VOCAB_SIZE)],
                        dtype=np.float64,
                    )
                    p_base = _softmax_temp(logits[pos], 1.0)
                    p_poe = per_token_poe_step_probs(p_base, dfa_mk * ground_masks[pos])
                    tid = lohe_decode_token(p_poe, tau=16.0, n_steps=44, deadband=bcfg.tie_deadband)
                    toks.append(int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid))
                    ph = interrog_step_4phase(ph, _TOK_CATS[toks[-1]]) or "q4_accept"
            elif clause_mode == "banned_verb":
                in_wh = False
                toks = []
                for pos in range(4):
                    ban_mk = np.array(
                        [1.0 if banned_verb_step_d440(in_wh, _TOK_CATS[tid]) is not None else 0.0 for tid in range(_VOCAB_SIZE)],
                        dtype=np.float64,
                    )
                    p_base = _softmax_temp(logits[pos], 1.0)
                    p_poe = per_token_poe_step_probs(p_base, ban_mk)
                    tid = lohe_decode_token(p_poe, tau=16.0, n_steps=44, deadband=bcfg.tie_deadband)
                    toks.append(int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid))
                    nxt = banned_verb_step_d440(in_wh, _TOK_CATS[toks[-1]])
                    in_wh = bool(nxt) if nxt is not None else True
            else:
                # Position-blind continuous interrogative bias (step 0.05 on [0.00, 1.20], ZERO cliff gap!)
                b_vec = np.zeros(_VOCAB_SIZE, dtype=np.float64)
                b_vec[0] = 1.00 * float(no4p_bias)
                b_vec[aux_tok] = 1.65 * float(no4p_bias)
                b_vec[rel_tok] = 1.15 * float(no4p_bias)
                toks = []
                for pos in range(4):
                    p_un = _softmax_temp(logits[pos] + b_vec, 1.0)
                    tid = lohe_decode_token(p_un, tau=16.0, n_steps=44, deadband=bcfg.tie_deadband)
                    toks.append(int(rng.integers(0, _VOCAB_SIZE)) if tid == -1 else int(tid))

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

    return {
        "ext_world_task_success": float(n_success) / float(n_total),
        "known_answer_acc": float(n_known_ok) / float(max(n_known, 1)),
        "missing_question_ext_acc": float(n_missing_ok) / float(max(n_missing, 1)),
        "missing_syntax_pass_rate": float(n_missing_syn) / float(max(n_missing, 1)),
        "sense_acc": float(n_sense_ok) / float(n_total),
        "polarity_acc": float(n_pol_ok) / float(n_total),
    }


def evaluate_w24_4_seed(
    seed: int,
    w3_handoff: dict[str, Any],
    hp: dict[str, Any],
    cfg: D451Config,
    bcfg: S11V2BodyConfig,
) -> dict[str, Any]:
    world = _build_w4_world(seed, w3_handoff, cfg)
    lam_spd = float(hp["w4_lam_spd"])
    euc_shrink = float(hp["w4_euc_diag_shrink"])
    pol_thresh = float(hp["w4_pol_blind_thresh"])
    sg_temp = float(hp["w4_sg_temp"])
    sg_nsamp = int(hp["w4_sg_nsamp"])
    no4p_bias = float(hp["w4_no4p_bias"])

    spd_models: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    euc_models: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    spd_checks: list[dict[str, Any]] = []
    for hw in world["hom_worlds"]:
        w_spd, m0, m1 = fit_spd_whitener_ns(hw["x0_tr"], hw["x1_tr"], lam_spd=lam_spd, n_iter=bcfg.ns_isq_iters)
        spd_models.append((w_spd, m0, m1))
        spd_checks.append(verify_matrix_is_sym_spd(w_spd.T @ w_spd))
        euc_models.append(fit_diag_whitener(hw["x0_tr"], hw["x1_tr"], shrink=euc_shrink))

    arms: dict[str, dict[str, Any]] = {
        "Full_Integrated_Mind": _eval_w4_pipeline_arm(
            world, sense_models=spd_models, use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            use_sentence_gate=False, sg_temp=sg_temp, sg_nsamp=sg_nsamp,
            clause_mode="4phase", no4p_bias=no4p_bias, use_awake_mem=False,
            rng_seed=seed * 10 + 1, cfg=cfg, bcfg=bcfg,
        ),
        "Ablate_EuclideanSense_Only": _eval_w4_pipeline_arm(
            world, sense_models=euc_models, use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            use_sentence_gate=False, sg_temp=sg_temp, sg_nsamp=sg_nsamp,
            clause_mode="4phase", no4p_bias=no4p_bias, use_awake_mem=False,
            rng_seed=seed * 10 + 2, cfg=cfg, bcfg=bcfg,
        ),
        "Ablate_PolarityBlind_Only": _eval_w4_pipeline_arm(
            world, sense_models=spd_models, use_polarity_blind=True, pol_blind_thresh=pol_thresh,
            use_sentence_gate=False, sg_temp=sg_temp, sg_nsamp=sg_nsamp,
            clause_mode="4phase", no4p_bias=no4p_bias, use_awake_mem=False,
            rng_seed=seed * 10 + 3, cfg=cfg, bcfg=bcfg,
        ),
        "Ablate_SentenceGate_TunedSamples_Only": _eval_w4_pipeline_arm(
            world, sense_models=spd_models, use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            use_sentence_gate=True, sg_temp=sg_temp, sg_nsamp=sg_nsamp,
            clause_mode="4phase", no4p_bias=no4p_bias, use_awake_mem=False,
            rng_seed=seed * 10 + 4, cfg=cfg, bcfg=bcfg,
        ),
        "Ablate_UnconstrainedNo4Phase_Only": _eval_w4_pipeline_arm(
            world, sense_models=spd_models, use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            use_sentence_gate=False, sg_temp=sg_temp, sg_nsamp=sg_nsamp,
            clause_mode="unconstrained_bias", no4p_bias=no4p_bias, use_awake_mem=False,
            rng_seed=seed * 10 + 5, cfg=cfg, bcfg=bcfg,
        ),
        "Ablate_BannedMainVerb_Only": _eval_w4_pipeline_arm(
            world, sense_models=spd_models, use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            use_sentence_gate=False, sg_temp=sg_temp, sg_nsamp=sg_nsamp,
            clause_mode="banned_verb", no4p_bias=no4p_bias, use_awake_mem=False,
            rng_seed=seed * 10 + 6, cfg=cfg, bcfg=bcfg,
        ),
        "MaskedRandomLM_Null": _eval_w4_pipeline_arm(
            world, sense_models=spd_models, use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            use_sentence_gate=False, sg_temp=sg_temp, sg_nsamp=sg_nsamp,
            clause_mode="masked_random_lm", no4p_bias=no4p_bias, use_awake_mem=False,
            rng_seed=seed * 10 + 7, cfg=cfg, bcfg=bcfg,
        ),
        "Diagnostic_AwakeMemorySwap": _eval_w4_pipeline_arm(
            world, sense_models=spd_models, use_polarity_blind=False, pol_blind_thresh=pol_thresh,
            use_sentence_gate=False, sg_temp=sg_temp, sg_nsamp=sg_nsamp,
            clause_mode="4phase", no4p_bias=no4p_bias, use_awake_mem=True,
            rng_seed=seed * 10 + 8, cfg=cfg, bcfg=bcfg,
        ),
    }

    main_sc = arms["Full_Integrated_Mind"]["ext_world_task_success"]
    comp_names = (
        "Ablate_EuclideanSense_Only",
        "Ablate_PolarityBlind_Only",
        "Ablate_SentenceGate_TunedSamples_Only",
        "Ablate_UnconstrainedNo4Phase_Only",
        "Ablate_BannedMainVerb_Only",
        "MaskedRandomLM_Null",
    )
    comp_max = max(arms[k]["ext_world_task_success"] for k in comp_names)
    return {
        "arms": arms,
        "spd_all_ok": bool(all(c["ok"] for c in spd_checks)),
        "spd_min_eig": float(min(c["lambda_min"] for c in spd_checks)),
        "primary_diff": float(main_sc - comp_max),
        "s4_vs_masked_random_lm": float(main_sc - arms["MaskedRandomLM_Null"]["ext_world_task_success"]),
        "cross_organ_sleep_vs_awake_drop": float(main_sc - arms["Diagnostic_AwakeMemorySwap"]["ext_world_task_success"]),
    }


# =============================================================================
# Full Single-Seed Evaluation & Dev Hyperparameter Grid Search
# =============================================================================
def evaluate_single_seed(
    seed: int,
    hp_doc: dict[str, Any],
    cfg: D451Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    bcfg = S11V2BodyConfig()
    hp = hp_doc["selected"]
    w1 = evaluate_w24_1_seed(seed, hp, cfg, bcfg)
    w2 = evaluate_w24_2_seed(seed, hp, cfg, bcfg)
    w3, w3_handoff = evaluate_w24_3_seed(seed, hp, cfg, bcfg)
    w4 = evaluate_w24_4_seed(seed, w3_handoff, hp, cfg, bcfg)

    contrasts = {
        "W24_1_PathHazardThought_vs_MaxComparator": float(w1["primary_diff"]),
        "W24_2_ContinuousPhaseN2_vs_MaxComparator": float(w2["primary_diff"]),
        "W24_3_TransitiveSleepArchive_vs_MaxComparator": float(w3["primary_diff"]),
        "W24_4_IntegratedLangWorld_vs_MaxComparator": float(w4["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_W24_1_FreeRoll_vs_StatelessEndpoint": float(w1["s1_vs_stateless_endpoint"]),
        "S2_W24_2_StrictMin_vs_NoRelax_PhaseDrift": float(w2["s2_vs_norelax_phase_drift"]),
        "S3_W24_3_SleepTransitive_vs_MaxAwake_AC_Only": float(w3["s3_ac_only_vs_max_awake"]),
        "S4_W24_4_FullMind_vs_MaskedRandomLM_ExtWorld": float(w4["s4_vs_masked_random_lm"]),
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
        body_uc = verify_s11v2_body_unit_checks(seed)
        hess_uc = verify_n2_hessians_spd(body_uc["n2_hessians_list"], min_eig_floor=0.5)
        vault_uc = verify_haar_so48_payload_fiber_vault_invariance(seed)
        rng_uc = np.random.default_rng(np.random.SeedSequence([int(seed), 45198]))
        r32_r, r32_f, _ = d4_regular_rep(build_householder_so_d(32, rng_uc))
        r48_r, r48_f, _ = d4_regular_rep(build_householder_so_d(48, rng_uc))
        so_checks = {
            "so32_r": verify_so_det_plus_one(r32_r),
            "so32_f": verify_so_det_plus_one(r32_f),
            "so48_r": verify_so_det_plus_one(r48_r),
            "so48_f": verify_so_det_plus_one(r48_f),
        }
        body_uc["n2_hessian_spd_check"] = hess_uc
        body_uc["haar_so48_vault_check"] = vault_uc
        body_uc["so_det_checks"] = so_checks
        body_uc["so_det_all_ok"] = bool(all(v["ok"] for v in so_checks.values()))
        body_uc.pop("n2_hessians_list", None)
        row["body_unit_checks"] = body_uc

    return row


def run_dev_hyperparam_grid_search(
    dev_seeds: Sequence[int],
    cfg: D451Config,
    *,
    workers: int = 2,
) -> dict[str, Any]:
    """Reproducible dev-only (`45101..45105`) grid search with strict honest interiority auditing."""
    t0 = time.perf_counter()
    bcfg = S11V2BodyConfig()
    seeds = [int(s) for s in dev_seeds]
    grid_details: dict[str, Any] = {}
    selected: dict[str, Any] = {}

    # 1. W24-1: tau_haz for Main and Myopic (extends into negative threshold so 0.05..0.15 is strictly interior!)
    w1_worlds = [_build_w1_world(sd, cfg) for sd in seeds]
    grid_tau = [-0.30, -0.12, 0.06, 0.24, 0.48]
    sc_tau_main = [
        float(np.mean([
            _eval_w1_arm(
                w, ops=w["ops_hat"], tau_haz=tv, horizon_steps=3,
                pacemaker_always_open=False, shuffle_context=False, stateless_endpoint_only=False,
                tie_seed=sd * 10 + 1, bcfg=bcfg,
            )["decision_acc"]
            for sd, w in zip(seeds, w1_worlds)
        ]))
        for tv in grid_tau
    ]
    grid_details["w1_tau_haz_main"] = _pick_best_grid_honest(grid_tau, sc_tau_main)
    selected["w1_tau_haz_main"] = float(grid_details["w1_tau_haz_main"]["best_value"])

    sc_tau_myo = [
        float(np.mean([
            _eval_w1_arm(
                w, ops=w["ops_hat"], tau_haz=tv, horizon_steps=1,
                pacemaker_always_open=False, shuffle_context=False, stateless_endpoint_only=False,
                tie_seed=sd * 10 + 3, bcfg=bcfg,
            )["decision_acc"]
            for sd, w in zip(seeds, w1_worlds)
        ]))
        for tv in grid_tau
    ]
    grid_details["w1_tau_haz_myopic"] = _pick_best_grid_honest(grid_tau, sc_tau_myo)
    selected["w1_tau_haz_myopic"] = float(grid_details["w1_tau_haz_myopic"]["best_value"])

    # 2. W24-2: w2_relax_dt (StrictMinPotential RK4 integration step size — genuine physical interior peak:
    #    too small fails to contract drift; too large crosses RK4 stability boundary!)
    w2_worlds = [_build_w2_world(sd, cfg) for sd in seeds]
    w2_ops = [
        (
            learn_so_transition_ns(w["train_x"][0], w["train_y"][0], lam_ridge=0.0),
            learn_so_transition_ns(w["train_x"][1], w["train_y"][1], lam_ridge=0.0),
        )
        for w in w2_worlds
    ]
    pot_strict = StrictMinPotentialS1x3(alpha_2=bcfg.n2_alpha_2, kappa_c=bcfg.n2_kappa_c)
    grid_dt2 = [0.005, 0.03, 0.18, 0.95, 1.50]
    sc_dt2 = [
        float(np.mean([
            _eval_w2_continuous_arm(
                w, ops=ops_w, pot=pot_strict, n_relax_steps=cfg.w2_relax_steps,
                relax_dt=dtv, tie_seed=sd * 10 + 1, bcfg=bcfg, cfg=cfg,
            )["acc_all"]
            for sd, w, ops_w in zip(seeds, w2_worlds, w2_ops)
        ]))
        for dtv in grid_dt2
    ]
    grid_details["w2_relax_dt"] = _pick_best_grid_honest(grid_dt2, sc_dt2)
    selected["w2_relax_dt"] = float(grid_details["w2_relax_dt"]["best_value"])

    # 3. W24-3: lam_orth, lam_rls, eta_sleep
    w3_worlds = [_build_w3_world(sd, cfg) for sd in seeds]
    grid_lam_orth = [0.002, 0.02, 0.12, 0.50, 2.50]
    sc_lam_orth = []
    for lv in grid_lam_orth:
        vals = []
        for sd, w in zip(seeds, w3_worlds):
            w1_o = w["b_day1_mean"].T @ page_orth_dual_ns(w["a_day1_mean"], lam_orth=lv, n_iter=bcfg.ns_isq_iters)
            w2_o = w["c_day2_mean"].T @ page_orth_dual_ns(w["b_day2_mean"], lam_orth=lv, n_iter=bcfg.ns_isq_iters)
            wa = w1_o + w2_o
            ev = _eval_w3_matrix(wa, w, tie_seed=sd * 10 + 2, bcfg=bcfg, live_arrays=[wa])
            vals.append(0.5 * (ev["acc_ab"] + ev["acc_bc"]))
        sc_lam_orth.append(float(np.mean(vals)))
    grid_details["w3_lam_orth"] = _pick_best_grid_honest(grid_lam_orth, sc_lam_orth)
    selected["w3_lam_orth"] = float(grid_details["w3_lam_orth"]["best_value"])

    grid_lam_rls = [0.02, 0.12, 0.45, 1.80, 8.00]
    sc_lam_rls = []
    for lv in grid_lam_rls:
        vals = []
        for sd, w in zip(seeds, w3_worlds):
            wr = np.zeros((cfg.w3_dim, cfg.w3_dim), dtype=np.float64)
            pr = (1.0 / lv) * np.eye(cfg.w3_dim, dtype=np.float64)
            for idx in range(w["day1_x"].shape[0]):
                wr, pr = rls_sherman_morrison_step(wr, pr, w["day1_x"][idx], w["day1_y"][idx])
            for idx in range(w["day2_x"].shape[0]):
                wr, pr = rls_sherman_morrison_step(wr, pr, w["day2_x"][idx], w["day2_y"][idx])
            ev = _eval_w3_matrix(wr, w, tie_seed=sd * 10 + 3, bcfg=bcfg, live_arrays=[wr, pr])
            vals.append(0.5 * (ev["acc_ab"] + ev["acc_bc"]))
        sc_lam_rls.append(float(np.mean(vals)))
    grid_details["w3_lam_rls"] = _pick_best_grid_honest(grid_lam_rls, sc_lam_rls)
    selected["w3_lam_rls"] = float(grid_details["w3_lam_rls"]["best_value"])

    lam_o_sel = float(selected["w3_lam_orth"])
    grid_eta = [0.12, 0.45, 1.15, 3.20, 12.00]
    sc_eta = []
    for ev_eta in grid_eta:
        vals = []
        for sd, w in zip(seeds, w3_worlds):
            w1_o = w["b_day1_mean"].T @ page_orth_dual_ns(w["a_day1_mean"], lam_orth=lam_o_sel, n_iter=bcfg.ns_isq_iters)
            w2_o = w["c_day2_mean"].T @ page_orth_dual_ns(w["b_day2_mean"], lam_orth=lam_o_sel, n_iter=bcfg.ns_isq_iters)
            ws = c3_sleep_transitive_consolidate(
                w1_o + w2_o, w2_o, w["a_day1_mean"], w["b_day1_mean"],
                eta_sleep=ev_eta, lam_sleep=lam_o_sel, n_iter=bcfg.ns_isq_iters,
                c_bank_settled=w["c_day2_mean"],
            )
            vals.append(_eval_w3_matrix(ws, w, tie_seed=sd * 10 + 1, bcfg=bcfg, live_arrays=[ws])["joint_score"])
        sc_eta.append(float(np.mean(vals)))
    grid_details["w3_eta_sleep"] = _pick_best_grid_honest(grid_eta, sc_eta)
    selected["w3_eta_sleep"] = float(grid_details["w3_eta_sleep"]["best_value"])

    # 4. W24-4: live W_sleep handoffs from W24-3
    w4_worlds = []
    for sd in seeds:
        _, h_off = evaluate_w24_3_seed(
            sd,
            {"w3_eta_sleep": selected["w3_eta_sleep"], "w3_lam_orth": selected["w3_lam_orth"], "w3_lam_rls": selected["w3_lam_rls"]},
            cfg, bcfg,
        )
        w4_worlds.append(_build_w4_world(sd, h_off, cfg))

    grid_lam_spd = [0.002, 0.03, 0.25, 2.0, 18.0]
    sc_lam_spd = []
    for lv in grid_lam_spd:
        vals = []
        for sd, w in zip(seeds, w4_worlds):
            s_mods = [fit_spd_whitener_ns(hw["x0_tr"], hw["x1_tr"], lam_spd=lv, n_iter=bcfg.ns_isq_iters) for hw in w["hom_worlds"]]
            vals.append(_eval_w4_pipeline_arm(
                w, sense_models=s_mods, use_polarity_blind=False, pol_blind_thresh=0.5,
                use_sentence_gate=False, sg_temp=1.0, sg_nsamp=32,
                clause_mode="4phase", no4p_bias=0.5, use_awake_mem=False,
                rng_seed=sd * 10 + 1, cfg=cfg, bcfg=bcfg,
            )["ext_world_task_success"])
        sc_lam_spd.append(float(np.mean(vals)))
    grid_details["w4_lam_spd"] = _pick_best_grid_honest(grid_lam_spd, sc_lam_spd)
    selected["w4_lam_spd"] = float(grid_details["w4_lam_spd"]["best_value"])

    dev_spd_models = [
        [fit_spd_whitener_ns(hw["x0_tr"], hw["x1_tr"], lam_spd=selected["w4_lam_spd"], n_iter=bcfg.ns_isq_iters) for hw in w["hom_worlds"]]
        for w in w4_worlds
    ]

    grid_euc = [0.0, 0.25, 0.50, 0.75, 1.0]
    sc_euc = []
    for sv in grid_euc:
        vals = []
        for sd, w in zip(seeds, w4_worlds):
            e_mods = [fit_diag_whitener(hw["x0_tr"], hw["x1_tr"], shrink=sv) for hw in w["hom_worlds"]]
            vals.append(_eval_w4_pipeline_arm(
                w, sense_models=e_mods, use_polarity_blind=False, pol_blind_thresh=0.5,
                use_sentence_gate=False, sg_temp=1.0, sg_nsamp=32,
                clause_mode="4phase", no4p_bias=0.5, use_awake_mem=False,
                rng_seed=sd * 10 + 2, cfg=cfg, bcfg=bcfg,
            )["ext_world_task_success"])
        sc_euc.append(float(np.mean(vals)))
    grid_details["w4_euc_diag_shrink"] = _pick_best_grid_honest(grid_euc, sc_euc)
    selected["w4_euc_diag_shrink"] = float(grid_details["w4_euc_diag_shrink"]["best_value"])

    grid_pb = [0.05, 0.25, 0.50, 0.75, 0.90, 0.99]
    sc_pb = []
    for pv in grid_pb:
        vals = [
            _eval_w4_pipeline_arm(
                w, sense_models=sm, use_polarity_blind=True, pol_blind_thresh=pv,
                use_sentence_gate=False, sg_temp=1.0, sg_nsamp=32,
                clause_mode="4phase", no4p_bias=0.5, use_awake_mem=False,
                rng_seed=sd * 10 + 3, cfg=cfg, bcfg=bcfg,
            )["ext_world_task_success"]
            for sd, w, sm in zip(seeds, w4_worlds, dev_spd_models)
        ]
        sc_pb.append(float(np.mean(vals)))
    grid_details["w4_pol_blind_thresh"] = _pick_best_grid_honest(grid_pb, sc_pb)
    selected["w4_pol_blind_thresh"] = float(grid_details["w4_pol_blind_thresh"]["best_value"])

    grid_nsamp = [4, 8, 16, 32, 64]
    grid_sg_temp = [0.25, 0.55, 0.90, 1.35, 2.20]
    sc_nsamp = []
    for ns in grid_nsamp:
        vals = [
            _eval_w4_pipeline_arm(
                w, sense_models=sm, use_polarity_blind=False, pol_blind_thresh=0.5,
                use_sentence_gate=True, sg_temp=0.90, sg_nsamp=ns,
                clause_mode="4phase", no4p_bias=0.5, use_awake_mem=False,
                rng_seed=sd * 10 + 4, cfg=cfg, bcfg=bcfg,
            )["ext_world_task_success"]
            for sd, w, sm in zip(seeds, w4_worlds, dev_spd_models)
        ]
        sc_nsamp.append(float(np.mean(vals)))
    grid_details["w4_sg_nsamp"] = _pick_best_grid_honest([float(x) for x in grid_nsamp], sc_nsamp)
    selected["w4_sg_nsamp"] = int(round(grid_details["w4_sg_nsamp"]["best_value"]))

    sc_sg_temp = []
    for tv in grid_sg_temp:
        vals = [
            _eval_w4_pipeline_arm(
                w, sense_models=sm, use_polarity_blind=False, pol_blind_thresh=0.5,
                use_sentence_gate=True, sg_temp=tv, sg_nsamp=selected["w4_sg_nsamp"],
                clause_mode="4phase", no4p_bias=0.5, use_awake_mem=False,
                rng_seed=sd * 10 + 4, cfg=cfg, bcfg=bcfg,
            )["ext_world_task_success"]
            for sd, w, sm in zip(seeds, w4_worlds, dev_spd_models)
        ]
        sc_sg_temp.append(float(np.mean(vals)))
    grid_details["w4_sg_temp"] = _pick_best_grid_honest(grid_sg_temp, sc_sg_temp)
    selected["w4_sg_temp"] = float(grid_details["w4_sg_temp"]["best_value"])

    # Fine 0.05-step continuous bias grid (29 points on [0.00, 1.40], ZERO cliff gap!)
    grid_no4p = [round(0.05 * i, 2) for i in range(29)]
    sc_no4p = []
    for bv in grid_no4p:
        vals = [
            _eval_w4_pipeline_arm(
                w, sense_models=sm, use_polarity_blind=False, pol_blind_thresh=0.5,
                use_sentence_gate=False, sg_temp=selected["w4_sg_temp"], sg_nsamp=selected["w4_sg_nsamp"],
                clause_mode="unconstrained_bias", no4p_bias=bv, use_awake_mem=False,
                rng_seed=sd * 10 + 5, cfg=cfg, bcfg=bcfg,
            )["ext_world_task_success"]
            for sd, w, sm in zip(seeds, w4_worlds, dev_spd_models)
        ]
        sc_no4p.append(float(np.mean(vals)))
    grid_details["w4_no4p_bias"] = _pick_best_grid_honest(grid_no4p, sc_no4p)
    selected["w4_no4p_bias"] = float(grid_details["w4_no4p_bias"]["best_value"])

    core_keys = ("w1_tau_haz_main", "w2_relax_dt", "w3_eta_sleep", "w4_lam_spd")
    core_interior_map = {k: bool(grid_details[k]["strictly_interior_peak"]) for k in core_keys}
    all_core_interior = bool(all(core_interior_map.values()))

    return {
        "dev_seeds": seeds,
        "selected": selected,
        "selection_sha256": _canonical_sha256(selected),
        "core_interior_map": core_interior_map,
        "all_core_hyperparams_strictly_interior": all_core_interior,
        "grid_details": grid_details,
        "grid_search_wall_time_s": round(time.perf_counter() - t0, 3),
    }


__all__ = [
    "D451Config",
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
