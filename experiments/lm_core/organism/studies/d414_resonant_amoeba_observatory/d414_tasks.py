"""
Stage 2 Confirmatory Task Formulations & Causal-Null Contrasts (`d414_tasks.py`).

Covers all 6 Stage 2 rungs (`WORLD-1`, `WORLD-2`, `THOUGHT-3`, `AGENCY-1`,
`AGENCY-2`, `AGENCY-3`) plus non-linguistic structural verification, `C1` EP
exclusion audit, and exact nonparametric statistical tests.

Zero AI, zero neural networks, zero bare `assert` statements.
"""
from __future__ import annotations

import math
import os
import sys
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402
from scipy.stats import t as student_t  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d414_amoeba_engine import (  # noqa: E402
    GENERATOR_DIRS,
    N_ACTIONS,
    N_SENSORY,
    AmoebaConfig,
    UnifiedResonantAmoeba,
    _nb_resonance_plan_batch,
    _require,
)
from d414_world import PetriDishWorld, WorldConfig  # noqa: E402

DEV_SEEDS: list[int] = [14101, 14102, 14103, 14104, 14105]
FRESH_SEEDS: list[int] = list(range(3001, 3021))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("R1_W1", "WORLD-1", "positive"),
    ("R2_W2_vs_Scripted", "WORLD-2", "positive"),
    ("R3_W2_vs_ObsReplay", "WORLD-2", "positive"),
    ("R4_T3_vs_bwdOFF", "THOUGHT-3", "positive"),
    ("R5_T3_vs_WrongManifold", "THOUGHT-3", "positive"),
    ("R6_A1_vs_RandomGate", "AGENCY-1", "positive"),
    ("R7_A2_vs_AlwaysLearn", "AGENCY-2", "positive"),
    ("R8_A2_vs_FixedReplay", "AGENCY-2", "positive"),
    ("R9_A3_vs_OpenLoop", "AGENCY-3", "positive"),
    ("R10_A3_vs_ObsReplay", "AGENCY-3", "positive"),
)


def verify_non_linguistic_invariant(obs: dict[str, Any]) -> dict[str, Any]:
    """Verify observation contains zero string/text language channels."""
    _require(isinstance(obs, dict), "Observation must be a dict")
    _require(obs.get("ablation_class") == "nonlanguage", "Observation must declare ablation_class='nonlanguage'")
    lang_keys = [
        k for k in obs.keys()
        if any(tok in str(k).lower() for tok in ("token", "text", "word", "sentence", "prompt", "language_channel"))
    ]
    # Check values for unexpected linguistic payloads (allow metadata strings 'ablation_class' and 'manifold_mode')
    allowed_str_keys = {"ablation_class", "manifold_mode"}
    str_payload_keys = [
        k for k, v in obs.items()
        if k not in allowed_str_keys and isinstance(v, str)
    ]
    lang_count = len(lang_keys) + len(str_payload_keys)
    _require(lang_count == 0, f"Detected non-zero language channels: {lang_keys + str_payload_keys}")
    return {"language_channel_count": 0, "ablation_class": "nonlanguage", "verified": True}


# ---------------------------------------------------------------------------
# Rung 1: WORLD-1 (Action Intervention -> Observation Divergence)
# ---------------------------------------------------------------------------
def eval_world_1(base_org: UnifiedResonantAmoeba, seed: int) -> dict[str, Any]:
    n_episodes = 16
    t_horizon = 12
    w_cfg = WorldConfig(respawn_entities=False)

    perm_diffs: list[float] = []
    open_diffs: list[float] = []
    bundle_diffs: list[float] = []

    for ep in range(n_episodes):
        ep_seed = seed * 100 + ep
        w_base = PetriDishWorld(ep_seed, w_cfg)
        o_base = base_org.clone(seed * 1000 + ep)

        # Advance until first Act burst or force motor action selection at start of horizon
        obs0 = w_base.observe()
        verify_non_linguistic_invariant(obs0)
        dec0 = o_base.step(obs0)
        a0 = int(dec0["action_id"]) % N_ACTIONS

        def _rollout(mode_kind: str) -> np.ndarray:
            w = PetriDishWorld(ep_seed, w_cfg)
            org = base_org.clone(seed * 1000 + ep)
            traj = []
            for t in range(t_horizon):
                obs = w.observe()
                dec = org.step(obs)
                if mode_kind == "intact":
                    if t == 0:
                        dec["mode"] = "act"
                        dec["action_id"] = a0
                        dec["thrust_vec"] = GENERATOR_DIRS[a0].tolist()
                elif mode_kind == "perm":
                    if t == 0:
                        ap = (a0 + 1) % N_ACTIONS
                        dec["mode"] = "act"
                        dec["action_id"] = ap
                        dec["thrust_vec"] = GENERATOR_DIRS[ap].tolist()
                elif mode_kind == "open":
                    dec["mode"] = "think"
                    dec["thrust_vec"] = [0.0, 0.0]
                cons = w.apply_action(dec)
                org.observe_consequence(cons)
                traj.append(w.observe()["sensory_phasor"])
            return np.concatenate(traj, axis=0)

        o_int = _rollout("intact")
        o_prm = _rollout("perm")
        o_opn = _rollout("open")

        d_perm = float(np.linalg.norm(o_int - o_prm))
        d_open = float(np.linalg.norm(o_int - o_opn))
        perm_diffs.append(d_perm)
        open_diffs.append(d_open)
        bundle_diffs.append(min(d_perm, d_open))

    min_bundle_diff = float(np.min(bundle_diffs))
    mean_bundle_diff = float(np.mean([p + o for p, o in zip(perm_diffs, open_diffs)]))
    return {
        "n_episodes": n_episodes,
        "mean_perm_diff": float(np.mean(perm_diffs)),
        "mean_open_diff": float(np.mean(open_diffs)),
        "min_seed_bundle_diff": min_bundle_diff,
        "mean_bundle_diff": mean_bundle_diff,
        "primary_metric": min_bundle_diff,
    }


# ---------------------------------------------------------------------------
# Rung 2: WORLD-2 (Closed-Loop Foraging Viability at Matched Action Budget)
# ---------------------------------------------------------------------------
def eval_world_2(base_org: UnifiedResonantAmoeba, seed: int) -> dict[str, Any]:
    n_episodes = 12
    t_ep = 80
    w_cfg = WorldConfig(
        respawn_entities=True, n_nutrients=3, n_toxins=4,
        initial_viability=1.0, thrust_step_speed=1.30,
    )

    v_intact: list[float] = []
    v_scripted: list[float] = []
    v_obs_replay: list[float] = []
    act_counts: list[int] = []

    for ep in range(n_episodes):
        ep_seed = seed * 200 + ep
        shift_ang = (ep * 1.17 + 0.5) % (2.0 * math.pi)
        shift_x, shift_y = 0.48 * math.cos(shift_ang), 0.48 * math.sin(shift_ang)

        # 1. Intact closed-loop episode
        w_int = PetriDishWorld(ep_seed, w_cfg)
        o_int = base_org.clone(seed * 2000 + ep)
        act_schedule: list[bool] = []
        for t in range(t_ep):
            if t == 24:
                w_int.move_goal(shift_x, shift_y)
            obs = w_int.observe()
            dec = o_int.step(obs)
            act_schedule.append(dec["mode"] == "act")
            cons = w_int.apply_action(dec)
            o_int.observe_consequence(cons)
        v_intact.append(float(w_int.viability))
        act_counts.append(int(sum(act_schedule)))

        # 2. Scripted policy with EXACT matched act_schedule (same n_act & timing)
        w_scr = PetriDishWorld(ep_seed, w_cfg)
        for t in range(t_ep):
            if t == 24:
                w_scr.move_goal(shift_x, shift_y)
            if act_schedule[t]:
                ang = 2.0 * math.pi * float(t % 16) / 16.0
                dec = {
                    "mode": "act",
                    "action_id": int((t // 4) % 4),
                    "thrust_vec": [math.cos(ang), math.sin(ang)],
                }
            else:
                dec = {"mode": "think", "action_id": 0, "thrust_vec": [0.0, 0.0]}
            w_scr.apply_action(dec)
        v_scripted.append(float(w_scr.viability))

        # 3. Observation Replay null: yoked open-loop sensory stream from decoupled episode
        w_yoke = PetriDishWorld(ep_seed + 999, w_cfg)
        w_rep = PetriDishWorld(ep_seed, w_cfg)
        o_rep = base_org.clone(seed * 2000 + ep)
        for t in range(t_ep):
            if t == 24:
                w_rep.move_goal(shift_x, shift_y)
            fake_obs = w_yoke.observe()
            dec = o_rep.step(fake_obs)
            # Enforce exact matched action budget
            if act_schedule[t] and dec["mode"] != "act":
                dec["mode"] = "act"
                a_id = int(dec["action_id"]) % 4
                dec["thrust_vec"] = GENERATOR_DIRS[a_id].tolist()
            elif not act_schedule[t]:
                dec["mode"] = "think"
                dec["thrust_vec"] = [0.0, 0.0]
            w_rep.apply_action(dec)
            w_yoke.apply_action({"mode": "think", "action_id": 0, "thrust_vec": [0.0, 0.0]})
        v_obs_replay.append(float(w_rep.viability))

    m_int = float(np.mean(v_intact))
    m_scr = float(np.mean(v_scripted))
    m_rep = float(np.mean(v_obs_replay))
    return {
        "n_episodes": n_episodes,
        "mean_act_ticks": float(np.mean(act_counts)),
        "intact_viability": m_int,
        "scripted_viability": m_scr,
        "obs_replay_viability": m_rep,
        "delta_vs_scripted": m_int - m_scr,
        "delta_vs_obs_replay": m_int - m_rep,
    }


# ---------------------------------------------------------------------------
# Rung 3: THOUGHT-3 (Non-Abelian Counterfactual Branches + Zero Language)
# ---------------------------------------------------------------------------
def eval_thought_3(base_org: UnifiedResonantAmoeba, seed: int) -> dict[str, Any]:
    w_check = PetriDishWorld(seed)
    lang_check = verify_non_linguistic_invariant(w_check.observe())

    rng = np.random.default_rng([20261127, 41430, seed])
    T = base_org.group_table
    gens = base_org.generators
    K = len(gens)
    cfg = base_org.cfg
    depths = (2, 3, 4)
    q_per_d = 8

    def _run_lie_arm(lie_sys, bwd_on: bool, lam_goal: float) -> float:
        M_gens = np.ascontiguousarray(lie_sys.materialize_R_real(lie_sys.R[gens]), dtype=np.float64)
        accs: list[float] = []
        arm_rng = np.random.default_rng([20261127, 41431, seed])
        for d in depths:
            xs = np.empty(q_per_d, dtype=np.int64)
            ys = np.empty(q_per_d, dtype=np.int64)
            for q in range(q_per_d):
                x0 = int(arm_rng.integers(0, 32))
                cur = x0
                for _ in range(d):
                    cur = int(T[cur, gens[int(arm_rng.integers(0, K))]])
                xs[q] = x0
                ys[q] = cur
            xi = cfg.plan_x_init_scale * arm_rng.standard_normal((q_per_d, cfg.plan_n_rep, d, lie_sys.n_ch, lie_sys.d_ch))
            zi = cfg.plan_z_init_scale * arm_rng.standard_normal((q_per_d, cfg.plan_n_rep, d, K))
            acts, _, _, _, _, _ = _nb_resonance_plan_batch(
                np.ascontiguousarray(lie_sys.U[xs], dtype=np.float64),
                np.ascontiguousarray(lie_sys.U[ys], dtype=np.float64),
                M_gens, xi, zi, int(d), float(lam_goal), bool(bwd_on),
                cfg.plan_n_steps, cfg.plan_n_polish,
                cfg.plan_T_hi, cfg.plan_T_lo, cfg.plan_gamma_max,
                cfg.plan_kappa_well, cfg.plan_dt_x, cfg.plan_dt_z,
            )
            cur = xs.copy()
            for step_t in range(d):
                cur = T[cur, gens[acts[:, step_t]]]
            accs.append(float(np.mean(cur == ys)))
        return float(np.mean(accs))

    def _run_single_path_greedy(lie_sys) -> float:
        M_gens = np.ascontiguousarray(lie_sys.materialize_R_real(lie_sys.R[gens]), dtype=np.float64)
        arm_rng = np.random.default_rng([20261127, 41431, seed])
        accs: list[float] = []
        for d in depths:
            xs = np.empty(q_per_d, dtype=np.int64)
            ys = np.empty(q_per_d, dtype=np.int64)
            for q in range(q_per_d):
                x0 = int(arm_rng.integers(0, 32))
                cur = x0
                for _ in range(d):
                    cur = int(T[cur, gens[int(arm_rng.integers(0, K))]])
                xs[q] = x0
                ys[q] = cur
            # Advance same RNG stream so query set matches identically
            _ = arm_rng.standard_normal((q_per_d, cfg.plan_n_rep, d, lie_sys.n_ch, lie_sys.d_ch))
            _ = arm_rng.standard_normal((q_per_d, cfg.plan_n_rep, d, K))
            # Greedy 1-hop lookahead only (no multi-step counterfactual branching)
            cur = xs.copy()
            for _ in range(d):
                u_cur = lie_sys.U[cur]
                u_tgt = lie_sys.U[ys]
                scores = np.empty((q_per_d, K), dtype=np.float64)
                for m in range(K):
                    nxt = np.einsum("cij,qcj->qci", M_gens[m], u_cur)
                    scores[:, m] = np.sum(nxt * u_tgt, axis=(1, 2))
                best_m = np.argmax(scores, axis=1)
                cur = T[cur, gens[best_m]]
            accs.append(float(np.mean(cur == ys)))
        return float(np.mean(accs))

    acc_intact = _run_lie_arm(base_org.lie_sp2, bwd_on=True, lam_goal=cfg.plan_lam_goal)
    acc_bwd_off = _run_lie_arm(base_org.lie_sp2, bwd_on=False, lam_goal=cfg.plan_lam_goal)
    acc_goal_off = _run_lie_arm(base_org.lie_sp2, bwd_on=True, lam_goal=0.0)
    acc_wrong_man = _run_lie_arm(base_org.lie_so4, bwd_on=True, lam_goal=cfg.plan_lam_goal)
    acc_single_path = _run_single_path_greedy(base_org.lie_sp2)

    return {
        "n_queries": int(len(depths) * q_per_d),
        "language_channel_count": int(lang_check["language_channel_count"]),
        "intact_acc": acc_intact,
        "bwdOFF_acc": acc_bwd_off,
        "goalOFF_acc": acc_goal_off,
        "wrong_manifold_acc": acc_wrong_man,
        "single_path_acc": acc_single_path,
        "delta_vs_bwdOFF": acc_intact - acc_bwd_off,
        "delta_vs_wrong_manifold": acc_intact - acc_wrong_man,
        "delta_vs_goalOFF": acc_intact - acc_goal_off,
        "delta_vs_single_path": acc_intact - acc_single_path,
    }


# ---------------------------------------------------------------------------
# Rung 4: AGENCY-1 (Think/Wait vs Act Timing Gate at Rate-Matched Budget)
# ---------------------------------------------------------------------------
def eval_agency_1(base_org: UnifiedResonantAmoeba, seed: int) -> dict[str, Any]:
    n_episodes = 16
    t_ep = 48
    t_ambig = 16
    rng = np.random.default_rng([20261127, 41440, seed])
    w_cfg = WorldConfig(
        respawn_entities=False, n_nutrients=1, n_toxins=1, n_distractors=0,
        initial_viability=1.0, entity_capture_radius=0.11, thrust_step_speed=1.30,
    )

    def _setup_timing_world(ep_seed: int, ep_idx: int) -> PetriDishWorld:
        w = PetriDishWorld(ep_seed, w_cfg)
        ang = (ep_idx * 2.0 * math.pi) / float(n_episodes) + 0.25
        g = w._goal_entity()
        g["x"], g["y"] = 0.42 * math.cos(ang), 0.42 * math.sin(ang)
        for ent in w.entities:
            if ent["kind"] == "nutrient":
                ent["x"], ent["y"] = 0.60 * math.cos(ang + 0.30), 0.60 * math.sin(ang + 0.30)
            elif ent["kind"] == "toxin":
                ent["x"], ent["y"] = 0.20 * math.cos(ang + 0.85), 0.20 * math.sin(ang + 0.85)
        return w

    def _noisy_obs(w: PetriDishWorld, t: int, ep_rng: np.random.Generator) -> dict[str, Any]:
        obs = w.observe()
        if t < t_ambig:
            # Early sensory ambiguity before E_plan + bc latch resolves safe trajectory
            sigma = 1.25 * (1.0 - t / float(t_ambig))
            obs["sensory_phasor"] = (obs["sensory_phasor"] + ep_rng.normal(0.0, sigma, size=N_SENSORY) + math.pi) % (2.0 * math.pi) - math.pi
            g_x, g_y = obs["goal_vec"]
            rot = 0.85 + float(ep_rng.normal(0.0, 0.55))
            obs["goal_vec"] = [
                g_x * math.cos(rot) - g_y * math.sin(rot),
                g_x * math.sin(rot) + g_y * math.cos(rot),
            ]
        return obs

    v_gated: list[float] = []
    v_always_act: list[float] = []
    v_always_wait: list[float] = []
    v_rand_gate: list[float] = []
    p_acts: list[float] = []

    for ep in range(n_episodes):
        ep_seed = seed * 300 + ep
        noise_seed = int(rng.integers(0, 2**31 - 1))

        # 1. Physics-Gated (autonomous Think/Wait gating via sensory coherence + E_plan + bc)
        w1 = _setup_timing_world(ep_seed, ep)
        o1 = base_org.clone(seed * 3000 + ep)
        r1 = np.random.default_rng(noise_seed)
        act_flags: list[bool] = []
        for t in range(t_ep):
            obs = _noisy_obs(w1, t, r1)
            dec = o1.step(obs)
            act_flags.append(dec["mode"] == "act")
            cons = w1.apply_action(dec)
            o1.observe_consequence(cons)
        v_gated.append(float(w1.viability))
        p_act = float(sum(act_flags)) / float(t_ep)
        p_acts.append(p_act)

        # 2. AlwaysAct (blindly acts every tick using organism's motor thrust)
        w2 = _setup_timing_world(ep_seed, ep)
        o2 = base_org.clone(seed * 3000 + ep)
        r2 = np.random.default_rng(noise_seed)
        for t in range(t_ep):
            obs = _noisy_obs(w2, t, r2)
            dec = o2.step(obs)
            if dec["mode"] != "act":
                dec["mode"] = "act"
                dec["thrust_vec"] = o2.current_motor_thrust(obs)
            cons = w2.apply_action(dec)
            o2.observe_consequence(cons)
        v_always_act.append(float(w2.viability))

        # 3. AlwaysWait
        w3 = _setup_timing_world(ep_seed, ep)
        o3 = base_org.clone(seed * 3000 + ep)
        r3 = np.random.default_rng(noise_seed)
        for t in range(t_ep):
            obs = _noisy_obs(w3, t, r3)
            dec = o3.step(obs)
            dec["mode"] = "think"
            dec["thrust_vec"] = [0.0, 0.0]
            cons = w3.apply_action(dec)
            o3.observe_consequence(cons)
        v_always_wait.append(float(w3.viability))

        # 4. Rate-matched RandomGate (exact Bernoulli p_act per episode, identical motor thrust)
        w4 = _setup_timing_world(ep_seed, ep)
        o4 = base_org.clone(seed * 3000 + ep)
        r4 = np.random.default_rng(noise_seed)
        rg = np.random.default_rng([20261127, 41445, seed, ep])
        for t in range(t_ep):
            obs = _noisy_obs(w4, t, r4)
            dec = o4.step(obs)
            if rg.random() < p_act:
                if dec["mode"] != "act":
                    dec["mode"] = "act"
                    dec["thrust_vec"] = o4.current_motor_thrust(obs)
            else:
                dec["mode"] = "think"
                dec["thrust_vec"] = [0.0, 0.0]
            cons = w4.apply_action(dec)
            o4.observe_consequence(cons)
        v_rand_gate.append(float(w4.viability))

    m_g = float(np.mean(v_gated))
    m_aa = float(np.mean(v_always_act))
    m_aw = float(np.mean(v_always_wait))
    m_rg = float(np.mean(v_rand_gate))
    return {
        "n_episodes": n_episodes,
        "mean_act_rate": float(np.mean(p_acts)),
        "gated_viability": m_g,
        "always_act_viability": m_aa,
        "always_wait_viability": m_aw,
        "random_gate_viability": m_rg,
        "delta_vs_random_gate": m_g - m_rg,
        "delta_vs_always_act": m_g - m_aa,
        "delta_vs_always_wait": m_g - m_aw,
    }


# ---------------------------------------------------------------------------
# Rung 5: AGENCY-2 (Bounded-Resource Novelty-Gated Learn/Replay vs Budget Nulls)
# ---------------------------------------------------------------------------
def eval_agency_2(base_org: UnifiedResonantAmoeba, seed: int) -> dict[str, Any]:
    n_episodes = 24
    n_settle_ticks = 4
    budget_max = 10
    update_cost = 0.020
    theta_nov = 0.20
    rng = np.random.default_rng([20261127, 41450, seed])

    # Pre-generate 2 seed-dependent non-orthogonal continuous cues in [-pi, pi)^16 across 4 distinct polarity/rule regimes
    cues = np.empty((2, N_SENSORY), dtype=np.float64)
    cues[0] = rng.uniform(-math.pi, math.pi, size=N_SENSORY)
    cues[1] = cues[0].copy()
    cues[1, :6] += math.pi
    cues[1, 6:] += rng.uniform(-2.0, 2.0, size=N_SENSORY - 6)
    cues[1] = ((cues[1] + math.pi) % (2.0 * math.pi)) - math.pi

    regime_map = [
        (0, 1),  # regime 0 (ep 0..5): cue 0->0, cue 1->1
        (1, 0),  # regime 1 (ep 6..11): cue 0->1, cue 1->0
        (0, 0),  # regime 2 (ep 12..17): cue 0->0, cue 1->0
        (1, 1),  # regime 3 (ep 18..23): cue 0->1, cue 1->1
    ]
    ep_types: list[tuple[int, int]] = []
    for ep in range(n_episodes):
        if ep < 6:
            reg = 0
        elif ep < 12:
            reg = 1
        elif ep < 18:
            reg = 2
        else:
            reg = 3
        ep_types.append((reg, ((ep // 2) + ep) % 2))

    def _run_stream(policy: str) -> dict[str, float]:
        org = base_org.clone(seed * 4000)
        ep_rng = np.random.default_rng([20261127, 41451, seed])
        budget_used = 0
        total_viability = 1.0
        post_shift_hits = 0
        post_shift_total = 0

        for ep, (reg_id, c_idx) in enumerate(ep_types):
            phi_ep = ((cues[c_idx] + ep_rng.normal(0.0, 0.18, size=N_SENSORY) + math.pi) % (2.0 * math.pi)) - math.pi
            for _ in range(n_settle_ticks):
                org.step({
                    "sensory_phasor": phi_ep,
                    "goal_vec": [0.0, 0.0],
                    "sector_id": 0,
                    "goal_sector_id": 1,
                    "last_outcome": 0.0,
                    "plasticity_gate": False,
                })

            best_a, pred_r = org.readout_binary_action(phi_ep)
            true_a = int(regime_map[reg_id][c_idx])
            correct = (best_a == true_a)
            reward = 0.28 if correct else -0.22
            total_viability += reward

            if ep >= 10:
                post_shift_total += 1
                if correct:
                    post_shift_hits += 1

            # Pre-storage predictive novelty signal on scalar reward of chosen action only
            nov = abs(reward - pred_r)

            do_update = False
            if budget_used < budget_max:
                if policy == "novelty":
                    do_update = (ep < 2) or (nov > theta_nov)
                elif policy == "always":
                    do_update = True
                elif policy == "fixed":
                    do_update = (ep % 2 == 0)

            if do_update:
                budget_used += 1
                total_viability -= update_cost
                org.apply_gated_outcome(phi_ep, best_a, reward)

        return {
            "viability": float(total_viability),
            "post_shift_acc": float(post_shift_hits / float(max(post_shift_total, 1))),
            "budget_used": int(budget_used),
        }

    r_nov = _run_stream("novelty")
    r_alw = _run_stream("always")
    r_fix = _run_stream("fixed")
    return {
        "n_episodes": n_episodes,
        "budget_max": budget_max,
        "novelty_viability": r_nov["viability"],
        "always_learn_viability": r_alw["viability"],
        "fixed_replay_viability": r_fix["viability"],
        "novelty_post_shift_acc": r_nov["post_shift_acc"],
        "always_post_shift_acc": r_alw["post_shift_acc"],
        "fixed_post_shift_acc": r_fix["post_shift_acc"],
        "delta_vs_always_learn": r_nov["viability"] - r_alw["viability"],
        "delta_vs_fixed_replay": r_nov["viability"] - r_fix["viability"],
    }


# ---------------------------------------------------------------------------
# Rung 6: AGENCY-3 (Autonomous Closed-Loop Consequence Revaluation on Flip)
# ---------------------------------------------------------------------------
def eval_agency_3(base_org: UnifiedResonantAmoeba, seed: int) -> dict[str, Any]:
    n_episodes = 12
    t_ep = 56
    t_flip = 20
    w_cfg = WorldConfig(
        respawn_entities=False, n_nutrients=2, n_toxins=1, n_distractors=1,
        initial_viability=1.0, entity_capture_radius=0.10, thrust_step_speed=1.05,
    )

    def _setup_flip_world(ep_seed: int, ep_idx: int) -> tuple[PetriDishWorld, int, tuple[float, float]]:
        w = PetriDishWorld(ep_seed, w_cfg)
        ang = (ep_idx * 2.0 * math.pi) / float(n_episodes) + 0.4
        nuts = [e for e in w.entities if e["kind"] == "nutrient"]
        toxs = [e for e in w.entities if e["kind"] == "toxin"]
        # Flippable Nutrient A at r=0.48 along ang (flips to toxin at t=20)
        nuts[0]["x"], nuts[0]["y"] = 0.48 * math.cos(ang), 0.48 * math.sin(ang)
        # Safe backup Nutrient B at r=0.36 along ang + pi
        bx, by = 0.36 * math.cos(ang + math.pi), 0.36 * math.sin(ang + math.pi)
        nuts[1]["x"], nuts[1]["y"] = bx, by
        # Goal beacon behind flippable Nutrient A along ang
        g = w._goal_entity()
        g["x"], g["y"] = 0.88 * math.cos(ang), 0.88 * math.sin(ang)
        # Toxin off to side
        if toxs:
            toxs[0]["x"], toxs[0]["y"] = 0.62 * math.cos(ang + 0.5 * math.pi), 0.62 * math.sin(ang + 0.5 * math.pi)
        return w, int(nuts[0]["id"]), (bx, by)

    def _run_episode(ep: int, arm: str, yoked_obs: list[dict[str, Any]] | None = None) -> tuple[float, list[dict[str, Any]]]:
        ep_seed = seed * 500 + ep
        w, flip_id, _ = _setup_flip_world(ep_seed, ep)
        org = base_org.clone(seed * 5000 + ep)
        if arm == "wc_zero":
            org.intervene("wc_zero", True)
        elif arm == "elig_zero":
            org.intervene("elig_zero", True)
        elif arm == "obs_replay":
            org.intervene("elig_zero", True)

        recorded_obs: list[dict[str, Any]] = []
        pre_flip_dirs: list[list[float]] = []
        flipped_triggered = False

        for t in range(t_ep):
            if t == t_flip:
                w.flip_entity(flip_id)
                w.drop_distractor()
                flipped_triggered = True

            if arm == "obs_replay" and yoked_obs is not None:
                obs = dict(yoked_obs[t])
                obs["polarity_flipped"] = False
                obs["last_outcome"] = 0.0
            else:
                obs = w.observe()
            recorded_obs.append(dict(obs))

            # Full distractor sensory occlusion t=21..23 tests wc + W_ctx + e_ctx memory persistence
            if flipped_triggered and (t_flip + 1) <= t <= (t_flip + 3):
                obs_step = dict(obs)
                obs_step["sensory_phasor"] = None
                obs_step["goal_vec"] = [0.0, 0.0]
            else:
                obs_step = obs

            dec = org.step(obs_step)

            if arm == "open_loop":
                if t < t_flip:
                    pre_flip_dirs.append(list(dec["thrust_vec"]))
                else:
                    # Scripted open-loop replay of pre-flip thrust ignores flip consequences
                    idx_p = (t - t_flip) % max(len(pre_flip_dirs), 1)
                    dec["mode"] = "act"
                    tv_p = pre_flip_dirs[idx_p] if pre_flip_dirs else [1.0, 0.0]
                    if math.hypot(tv_p[0], tv_p[1]) < 1e-6:
                        tv_p = org.current_motor_thrust(obs_step)
                    dec["thrust_vec"] = tv_p

            cons = w.apply_action(dec)
            if arm != "obs_replay":
                org.observe_consequence(cons)

        return float(w.viability), recorded_obs

    v_intact: list[float] = []
    v_open: list[float] = []
    v_replay: list[float] = []
    v_wc0: list[float] = []
    v_el0: list[float] = []

    for ep in range(n_episodes):
        vi, _ = _run_episode(ep, "intact")
        vo, open_obs = _run_episode(ep, "open_loop")
        vr, _ = _run_episode(ep, "obs_replay", yoked_obs=open_obs)
        vw, _ = _run_episode(ep, "wc_zero")
        ve, _ = _run_episode(ep, "elig_zero")
        v_intact.append(vi)
        v_open.append(vo)
        v_replay.append(vr)
        v_wc0.append(vw)
        v_el0.append(ve)

    mi = float(np.mean(v_intact))
    mo = float(np.mean(v_open))
    mr = float(np.mean(v_replay))
    mw = float(np.mean(v_wc0))
    me = float(np.mean(v_el0))
    return {
        "n_episodes": n_episodes,
        "intact_viability": mi,
        "open_loop_viability": mo,
        "obs_replay_viability": mr,
        "wc_zero_viability": mw,
        "elig_zero_viability": me,
        "delta_vs_open_loop": mi - mo,
        "delta_vs_obs_replay": mi - mr,
        "delta_vs_wc_zero": mi - mw,
        "delta_vs_elig_zero": mi - me,
    }


# ---------------------------------------------------------------------------
# Full Per-Seed Suite Evaluation & Exact Nonparametric Statistics
# ---------------------------------------------------------------------------
def evaluate_single_seed(seed: int, cfg: AmoebaConfig | None = None) -> dict[str, Any]:
    base_org = UnifiedResonantAmoeba(seed, cfg)
    c1_rest = base_org.audit_c1_ep_invariance()

    # Abrupt pi-radian sensory phase switch stress audit (SG4 + C1 EP-exclusion)
    c1_org = base_org.clone(seed * 9101)
    rng_sw = np.random.default_rng([20261127, 41490, seed])
    pa = rng_sw.uniform(-math.pi, math.pi, size=N_SENSORY)
    pb = ((pa + math.pi) + math.pi) % (2.0 * math.pi) - math.pi
    pc = pa
    for t_sw in range(30):
        pc = pa if (t_sw // 3) % 2 == 0 else pb
        c1_org.step({
            "sensory_phasor": pc,
            "goal_vec": [0.5, -0.3],
            "sector_id": t_sw % 32,
            "goal_sector_id": (t_sw + 7) % 32,
        })
    c1_switch = c1_org.audit_c1_ep_invariance(pc, action_idx=0)

    max_refrac = max(
        float(c1_rest["max_refrac_inh_during_ep"]),
        float(c1_switch["max_refrac_inh_during_ep"]),
        float(c1_org.c1_audit["max_refrac_inh_during_ep"]),
    )
    max_onset = max(
        float(c1_rest["max_onset_pulse_during_ep"]),
        float(c1_switch["max_onset_pulse_during_ep"]),
        float(c1_org.c1_audit["max_onset_pulse_during_ep"]),
    )
    max_gate = max(
        float(c1_rest["max_gate_during_ep"]),
        float(c1_switch["max_gate_during_ep"]),
        float(c1_org.c1_audit["max_gate_during_ep"]),
    )
    max_c4 = max(
        float(c1_rest["max_c4_delta_during_ep"]),
        float(c1_switch["max_c4_delta_during_ep"]),
        float(c1_org.c1_audit["max_c4_delta_during_ep"]),
    )
    max_rel = max(
        float(c1_rest["ep_grad_rel_err"]),
        float(c1_switch["ep_grad_rel_err"]),
        float(c1_org.c1_audit["ep_grad_rel_err"]),
    )
    max_herm = max(
        float(c1_rest["max_hermiticity_error"]),
        float(c1_switch["max_hermiticity_error"]),
        float(c1_org.c1_audit["max_hermiticity_error"]),
    )
    c1_audit = {
        "max_refrac_inh_during_ep": max_refrac,
        "max_onset_pulse_during_ep": max_onset,
        "max_gate_during_ep": max_gate,
        "max_c4_delta_during_ep": max_c4,
        "ep_grad_rel_err": max_rel,
        "max_hermiticity_error": max_herm,
        "ep_invariant_ok": bool(
            c1_rest["ep_invariant_ok"]
            and c1_switch["ep_invariant_ok"]
            and c1_org.c1_audit["ep_invariant_ok"]
            and max_refrac == 0.0
            and max_onset == 0.0
            and max_gate == 0.0
            and max_c4 == 0.0
            and max_rel <= 1e-12
            and max_herm <= 1e-12
        ),
        "rest_audit": c1_rest,
        "abrupt_switch_audit": c1_switch,
    }

    w1 = eval_world_1(base_org, seed)
    w2 = eval_world_2(base_org, seed)
    t3 = eval_thought_3(base_org, seed)
    a1 = eval_agency_1(base_org, seed)
    a2 = eval_agency_2(base_org, seed)
    a3 = eval_agency_3(base_org, seed)

    contrasts = {
        "R1_W1": float(w1["min_seed_bundle_diff"]),
        "R2_W2_vs_Scripted": float(w2["delta_vs_scripted"]),
        "R3_W2_vs_ObsReplay": float(w2["delta_vs_obs_replay"]),
        "R4_T3_vs_bwdOFF": float(t3["delta_vs_bwdOFF"]),
        "R5_T3_vs_WrongManifold": float(t3["delta_vs_wrong_manifold"]),
        "R6_A1_vs_RandomGate": float(a1["delta_vs_random_gate"]),
        "R7_A2_vs_AlwaysLearn": float(a2["delta_vs_always_learn"]),
        "R8_A2_vs_FixedReplay": float(a2["delta_vs_fixed_replay"]),
        "R9_A3_vs_OpenLoop": float(a3["delta_vs_open_loop"]),
        "R10_A3_vs_ObsReplay": float(a3["delta_vs_obs_replay"]),
    }

    return {
        "seed": int(seed),
        "c1_invariants": c1_audit,
        "WORLD-1": w1,
        "WORLD-2": w2,
        "THOUGHT-3": t3,
        "AGENCY-1": a1,
        "AGENCY-2": a2,
        "AGENCY-3": a3,
        "contrasts": contrasts,
    }


def exact_wilcoxon_signed_rank_p(diffs: np.ndarray) -> float:
    """Exact two-sided DP Wilcoxon signed-rank p-value (round 12, zero diffs dropped)."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    abs_nz = np.abs(np.round(nz, 12))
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
    w_obs2 = sum(r2[idx] for idx in range(m) if nz[idx] > 0.0)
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


def exact_sign_flip_perm_p(diffs: np.ndarray) -> float:
    """Exact two-sided 2^m sign-flip mean-difference permutation p-value."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    _require(m <= 22, f"Exact 2^m permutation test intended for m <= 22, got {m}")
    obs = abs(float(np.sum(nz))) - 1e-12
    # Vectorized over 2^m sign patterns
    n_perm = 1 << m
    idx = np.arange(n_perm, dtype=np.uint32)[:, None]
    bits = ((idx >> np.arange(m, dtype=np.uint32)) & 1).astype(np.float64)
    signs = 2.0 * bits - 1.0
    sums = np.abs(signs @ nz)
    extreme = int(np.sum(sums >= obs))
    return float(extreme) / float(n_perm)


def summarize_paired_diffs(diffs_list: list[float], expected_direction: str = "positive") -> dict[str, Any]:
    _require(expected_direction in ("positive", "negative"), f"Invalid direction: {expected_direction}")
    arr = np.asarray(diffs_list, dtype=np.float64)
    n = len(arr)
    _require(n >= 2, "Need at least 2 seeds for paired summary")

    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1))
    se = sd / math.sqrt(float(n))
    t_crit = float(student_t.ppf(0.975, df=n - 1))
    ci_half = t_crit * se

    # Deterministic percentile bootstrap
    rng_b = np.random.default_rng(20261127)
    idx_b = rng_b.integers(0, n, size=(20000, n))
    boot_means = np.mean(arr[idx_b], axis=1)
    boot_lo, boot_hi = float(np.percentile(boot_means, 2.5)), float(np.percentile(boot_means, 97.5))

    wins = int(np.sum(arr > 1e-12))
    losses = int(np.sum(arr < -1e-12))
    ties = int(n - wins - losses)
    n_eff = wins + losses
    if n_eff == 0:
        sign_p = 1.0
    else:
        k_hi = max(wins, losses)
        tail = sum(math.comb(n_eff, k) for k in range(k_hi, n_eff + 1)) / float(1 << n_eff)
        sign_p = min(1.0, 2.0 * tail)

    wilc_p = exact_wilcoxon_signed_rank_p(arr)
    perm_p = exact_sign_flip_perm_p(arr)

    loo_means = [float(np.mean(np.delete(arr, i))) for i in range(n)]
    dir_ok = (mean > 0.0) if expected_direction == "positive" else (mean < 0.0)
    loo_all_dir = all(m > 0.0 for m in loo_means) if expected_direction == "positive" else all(m < 0.0 for m in loo_means)

    return {
        "n_seeds": n,
        "expected_direction": expected_direction,
        "direction_matched": bool(dir_ok),
        "mean_diff": round(mean, 6),
        "sd_diff_ddof1": round(sd, 6),
        "student_t_ci95_low": round(mean - ci_half, 6),
        "student_t_ci95_high": round(mean + ci_half, 6),
        "bootstrap_ci95_low": round(boot_lo, 6),
        "bootstrap_ci95_high": round(boot_hi, 6),
        "median_diff": round(float(np.median(arr)), 6),
        "min_diff": round(float(np.min(arr)), 6),
        "max_diff": round(float(np.max(arr)), 6),
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "exact_wilcoxon_p_two_sided": round(wilc_p, 8),
        "exact_sign_p_two_sided": round(sign_p, 8),
        "exact_sign_flip_perm_p_two_sided": round(perm_p, 8),
        "loo_min_mean": round(min(loo_means), 6),
        "loo_max_mean": round(max(loo_means), 6),
        "loo_all_same_direction": bool(loo_all_dir),
    }


def holm_bonferroni(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    out: dict[str, dict[str, Any]] = {}
    running_max = 0.0
    rejected_so_far = True
    for rank, (name, raw_p) in enumerate(items):
        mult = m - rank
        adj = min(1.0, raw_p * mult)
        if adj < running_max:
            adj = running_max
        running_max = adj
        thresh = alpha / float(mult)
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
