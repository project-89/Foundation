"""
Stage 6 Strategic, Causal, Temporal & Non-Abelian Benchmark Suite & Exact Inference (`d422_tasks.py`).

Implements the 6 preregistered primary confirmatory contrasts (`m = 6`, Holm-Bonferroni `alpha = 0.05`)
+ mechanistic secondary contrasts (`S1-S8`, BH-FDR `q = 0.05`), strictly disjoint
`DEV_SEEDS = [42201, 42202, 42203]` and `FRESH_SEEDS = [42211..42230]`, non-colliding derived seeds
(`seed * 1000 + task_id`), exact unique tick/leg/substep counting, strict Zero-(x,y)-GPS observation
checks AND strict sanitized consequence checks on EVERY tick, zero AI/ML, zero graph search,
and zero bare `assert`s:
  - `ST1` (`ST1_CausalSubgoal_KeyDoorGoal_Intact_vs_Myopic`): Key Switch [0.0 reward] -> Locked Door -> Goal
    in 6x6 Kruskal Rat Labyrinth (`Intact_SubgoalPlan` vs `Myopic_SingleSheet`; `S1` vs `Wiped`, `S2` key captures).
  - `ST2` (`ST2_TimeCells_PeriodicForaging_Intact_vs_NoTimeCells`): Periodic 2-patch foraging (`T_fast=34`,
    `T_slow=102`) in 6x6 Kruskal Rat Labyrinth with positive visit & travel cost (`Intact_TimeCells_Rho2` vs
    `NoTimeCells_StaticMemory`; `S3` vs `SingleTimescale_1Band` [Wave 9 Thm 7], `S4` harvest efficiency).
  - `ST3a` (`ST3a_NonAbelian_SU2_OrderPortals_vs_AbelianU1`): Embodied order-sensitive `alpha->beta` vs
    `beta->alpha` portals (`Intact_SU2_Spinor` vs parameter-matched `Abelian_U1_Quotient`).
  - `ST3b` (`ST3b_SpatialActiveQuestioning_Gate_vs_BestFixed`): `V_mixed(Intact_ActiveQuestionGate) -
    max(V_mixed(AlwaysBlindRush), V_mixed(AlwaysDetour))` across balanced Clear + Masked trials at
    STRICTLY CONSTANT physical probe detour + coil cost (null <= 0.0 by construction!).
  - `ST4` (`ST4_GrandRatMaze7x7_FullStackByteRestart_vs_Wiped`): 7x7 Grand Rat-Maze Gauntlet
    (31-35 interior walls) combining Key->Door->Goal + True R3 Zero-Pickle Byte Kill-and-Restart +
    Mid-Gauntlet Goal Relocation (`Intact_FullStack_ByteRestart` vs `Wiped_BlankSlate`; `S5` vs
    `NoSubgoalNoSurprise`, `S6` exact 0.0 byte roundtrip error).
  - `ST5` (`ST5_ProtoLanguage_VeteranBroadcast_vs_Scrambled`): Removable 4-channel phase-coded
    oscillatory wave (`Veteran MOUTH -> Naive EAR`, 64 bytes, zero weight copying) onto unseen twin
    6x6 mazes (`Naive_VeteranBroadcast` vs power-matched `Naive_ScrambledBroadcast`; `S7` Removable
    Language Severing Invariance `|vet_severed - vet_unsevered| == 0.0` + retained mastery vs Wiped,
    `S8` vs `Naive_Silent`).
"""
from __future__ import annotations

import copy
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

from d422_engine import (  # noqa: E402
    D422Config,
    StrategicLivingMind,
    run_ep_gradcheck,
    verify_all_pillar_invariants,
    verify_bessel_accuracy,
)
from d422_world import (  # noqa: E402
    D422WorldConfig,
    N_EAR_CHANNELS,
    StrategicMazeWorld,
    _make_orthonormal_complex_bank,
    _require,
    sanitize_consequence,
    verify_egocentric_zero_gps_obs,
    verify_sanitized_cons,
)

DEV_SEEDS: list[int] = [42201, 42202, 42203]
FRESH_SEEDS: list[int] = list(range(42211, 42231))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("ST1_CausalSubgoal_KeyDoorGoal_Intact_vs_Myopic", "ST1", "positive"),
    ("ST2_TimeCells_PeriodicForaging_Intact_vs_NoTimeCells", "ST2", "positive"),
    ("ST3a_NonAbelian_SU2_OrderPortals_vs_AbelianU1", "ST3a", "positive"),
    ("ST3b_SpatialActiveQuestioning_Gate_vs_BestFixed", "ST3b", "positive"),
    ("ST4_GrandRatMaze7x7_FullStackByteRestart_vs_Wiped", "ST4", "positive"),
    ("ST5_ProtoLanguage_VeteranBroadcast_vs_Scrambled", "ST5", "positive"),
)


def _run_ticks(
    org: StrategicLivingMind,
    world: StrategicMazeWorld,
    max_steps: int,
    *,
    stop_on_goal: bool = False,
    stop_on_portal_choice: bool = False,
    verify_every_tick: bool = True,
) -> dict[str, Any]:
    obs_checks_passed = 0
    cons_checks_passed = 0
    start_step = int(world.step_count)
    start_goals = int(world.goal_captures)
    start_nuts = int(world.nutrient_captures)
    start_tox = int(world.toxin_hits)
    start_keys = int(world.key_activations)
    start_harvests = int(world.patch_harvests)
    start_premature = int(world.premature_visits)
    start_think = int(world.think_ticks)
    start_act = int(world.act_ticks)
    start_path = float(world.path_length_total)
    start_ver_ticks = int(world.ticks_verified_zero_crossings)
    start_ver_legs = int(world.legs_verified_zero_crossings)
    start_cross = int(world.wall_crossings_count)
    first_cap_rel: int | None = None

    for t in range(max_steps):
        if world.starved:
            break
        if stop_on_goal and (world.goal_captures - start_goals) >= 1:
            break
        if stop_on_portal_choice and world.portal_choice_done:
            break

        obs = world.observe()
        if verify_every_tick:
            verify_egocentric_zero_gps_obs(obs)
            obs_checks_passed += 1

        dec = org.step(obs)
        cons_full = world.apply_action(dec)
        cons_san = sanitize_consequence(cons_full)
        if verify_every_tick:
            verify_sanitized_cons(cons_san)
            cons_checks_passed += 1
        org.observe_consequence(cons_san)

        if first_cap_rel is None and (world.goal_captures - start_goals) >= 1:
            first_cap_rel = t + 1

    steps_run = int(world.step_count) - start_step
    g_cap = int(world.goal_captures) - start_goals
    n_cap = int(world.nutrient_captures) - start_nuts
    t_hit = int(world.toxin_hits) - start_tox
    k_act = int(world.key_activations) - start_keys
    p_harv = int(world.patch_harvests) - start_harvests
    p_prem = int(world.premature_visits) - start_premature

    return {
        "steps_run": steps_run,
        "goal_captures": g_cap,
        "nutrient_captures": n_cap,
        "toxin_hits": t_hit,
        "key_activations": k_act,
        "patch_harvests": p_harv,
        "premature_visits": p_prem,
        "starved": bool(world.starved),
        "terminal_viability": round(float(world.viability), 6),
        "first_capture_step": int(first_cap_rel) if first_cap_rel is not None else int(max_steps),
        "think_ticks": int(world.think_ticks) - start_think,
        "act_ticks": int(world.act_ticks) - start_act,
        "path_length": round(float(world.path_length_total) - start_path, 5),
        "portal_choice_done": bool(world.portal_choice_done),
        "portal_choice_correct": world.portal_choice_correct,
        "portal_outcome_sum": round(float(world.portal_outcome_sum), 6),
        "probe_visited": bool(world.probe_visited),
        "probe_cost_paid": round(float(world.probe_cost_paid), 6),
        "obs_checks_passed": int(obs_checks_passed),
        "cons_checks_passed": int(cons_checks_passed),
        "obs_all_ok": bool(steps_run > 0 and obs_checks_passed == steps_run and cons_checks_passed == steps_run),
        "wall_crossings": int(world.wall_crossings_count) - start_cross,
        "ticks_verified_zero_crossings": int(world.ticks_verified_zero_crossings) - start_ver_ticks,
        "legs_verified_zero_crossings": int(world.legs_verified_zero_crossings) - start_ver_legs,
    }


def _collect_org_stats(org: StrategicLivingMind) -> dict[str, Any]:
    return {
        "lyapunov_violations": int(org.lyapunov_violations),
        "lyapunov_substeps_checked": int(org.lyapunov_substeps_checked),
        "max_ep_relax_res": float(org.max_ep_relax_res),
        "ep_unconverged_count": int(org.ep_unconverged_count),
        "max_ep_kappa": float(org.max_ep_kappa),
        "max_hermiticity_err": float(org.max_hermiticity_err),
        "ep_updates_count": int(org.ep_updates_count),
        "causal_consolidations_count": int(org.causal_consolidations_count),
        "time_cell_ep_updates": int(org.time_cell_ep_updates),
        "time_cell_wait_ticks": int(org.time_cell_wait_ticks),
        "portal_ep_updates": int(org.portal_ep_updates),
        "surprise_gate_openings": int(org.surprise_gate_openings),
        "w_seq_updates_count": int(org.w_seq_updates_count),
        "w_seq_asymmetry_fro": round(float(np.linalg.norm(org.W_seq - np.conj(np.swapaxes(org.W_seq, 1, 2)))), 5),
        "sheet1_ticks": int(org.sheet1_ticks),
        "max_capital_sq_observed": round(float(org.max_capital_sq_observed), 6),
        "min_chiral_current": round(float(org.min_chiral_current if org.chiral_ticks_measured > 0 else 0.0), 6),
        "bond_cut_l1": round(float(org.total_bond_cut_l1), 4),
        "bond_grow_l1": round(float(org.total_bond_grow_l1), 4),
    }


def _merge_org_stats(stats_list: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "lyapunov_violations": sum(int(s["lyapunov_violations"]) for s in stats_list),
        "lyapunov_substeps_checked": sum(int(s["lyapunov_substeps_checked"]) for s in stats_list),
        "max_ep_relax_res": max(float(s["max_ep_relax_res"]) for s in stats_list),
        "ep_unconverged_count": sum(int(s["ep_unconverged_count"]) for s in stats_list),
        "max_ep_kappa": max(float(s["max_ep_kappa"]) for s in stats_list),
        "max_hermiticity_err": max(float(s["max_hermiticity_err"]) for s in stats_list),
        "ep_updates_count": sum(int(s["ep_updates_count"]) for s in stats_list),
        "causal_consolidations_count": sum(int(s["causal_consolidations_count"]) for s in stats_list),
        "time_cell_ep_updates": sum(int(s["time_cell_ep_updates"]) for s in stats_list),
        "time_cell_wait_ticks": sum(int(s["time_cell_wait_ticks"]) for s in stats_list),
        "portal_ep_updates": sum(int(s["portal_ep_updates"]) for s in stats_list),
        "surprise_gate_openings": sum(int(s["surprise_gate_openings"]) for s in stats_list),
        "w_seq_updates_count": sum(int(s["w_seq_updates_count"]) for s in stats_list),
        "w_seq_asymmetry_fro": max(float(s["w_seq_asymmetry_fro"]) for s in stats_list),
        "sheet1_ticks": sum(int(s["sheet1_ticks"]) for s in stats_list),
        "max_capital_sq_observed": max(float(s["max_capital_sq_observed"]) for s in stats_list),
        "min_chiral_current": min(float(s["min_chiral_current"]) for s in stats_list),
        "bond_cut_l1": round(sum(float(s["bond_cut_l1"]) for s in stats_list), 4),
        "bond_grow_l1": round(sum(float(s["bond_grow_l1"]) for s in stats_list), 4),
    }


# ---------------------------------------------------------------------------
# ST1: Causal Multi-Step Subgoal Planning (`Key [0 reward] -> Door -> Goal`)
# ---------------------------------------------------------------------------
def eval_st1_causal_key_door(seed: int, base_cfg: D422Config) -> dict[str, Any]:
    w_cfg = D422WorldConfig(
        preset="causal_key_door_maze",
        initial_viability=1.55,
        act_thrust_cost=0.0038,
        starvation_enabled=False,  # Life 1 discovery; starvation ON for Lives 2..4!
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=False,
        permute_banks=True,
        sigma_odom=0.0045,
        sigma_gyro=0.011,
    )
    w_seed = seed * 1000 + 101
    life1_steps = 520
    eval_steps = 195

    def _run_arm(arm_name: str, *, enable_causal: bool, wipe_eval: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.enable_causal_subgoal = bool(enable_causal)
        cfg.n_sheets = 2 if enable_causal else 1
        world = StrategicMazeWorld(w_seed, w_cfg)
        _require(21 <= world.initial_interior_wall_count <= 25,
                 f"ST1 6x6 wall count out of range: {world.initial_interior_wall_count}")
        org = StrategicLivingMind(seed * 1000 + 102, cfg)

        lives: list[dict[str, Any]] = []
        org_parts: list[dict[str, Any]] = []

        # Life 1: Discovery
        r1 = _run_ticks(org, world, life1_steps, stop_on_goal=True, verify_every_tick=True)
        r1["life"] = 1
        lives.append(r1)

        # Lives 2..4: Door RE-LOCKED at every respawn! Starvation ON!
        world.cfg.starvation_enabled = True
        eval_score_sum = 0.0
        eval_goals_sum = 0
        eval_keys_sum = 0
        for life_idx in range(2, 5):
            world.respawn_at_start(jitter_pos=0.025, jitter_ang=0.16, reset_entities=True, reset_viability=True, relock_door=True)
            if wipe_eval:
                org_parts.append(_collect_org_stats(org))
                org = StrategicLivingMind(seed * 1000 + 105 + life_idx, cfg)
            else:
                org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            sp = 0.55 * float(eval_steps - rl["first_capture_step"]) / float(eval_steps) if rl["goal_captures"] > 0 else 0.0
            sc = 1.60 * float(rl["goal_captures"]) + 0.35 * float(rl["nutrient_captures"]) - 0.55 * float(rl["toxin_hits"]) + sp
            rl["life"] = life_idx
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            eval_score_sum += sc
            eval_goals_sum += int(rl["goal_captures"])
            eval_keys_sum += int(rl["key_activations"])

        _require(world.key_direct_reward_total == 0.0, f"ST1 Key Switch emitted non-zero reward: {world.key_direct_reward_total}")
        org_parts.append(_collect_org_stats(org))
        merged = _merge_org_stats(org_parts)
        return {
            "arm": arm_name,
            "interior_walls_locked": int(world.initial_interior_wall_count),
            "key_direct_reward_total": float(world.key_direct_reward_total),
            "life1_key": int(r1["key_activations"]),
            "life1_goal": int(r1["goal_captures"]),
            "lives24_score": round(eval_score_sum, 6),
            "lives24_goals": int(eval_goals_sum),
            "lives24_keys": int(eval_keys_sum),
            "steps_run": sum(int(r["steps_run"]) for r in lives),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in lives),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in lives),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
            "think_ticks": sum(int(r["think_ticks"]) for r in lives),
            "act_ticks": sum(int(r["act_ticks"]) for r in lives),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
            **merged,
        }

    return {
        "intact": _run_arm("Intact_SubgoalPlan", enable_causal=True, wipe_eval=False),
        "myopic": _run_arm("Myopic_SingleSheet", enable_causal=False, wipe_eval=False),
        "wiped": _run_arm("Wiped_BlankSlate", enable_causal=True, wipe_eval=True),
    }


# ---------------------------------------------------------------------------
# ST2: Periodic Patch Refill via 8-Band BellTransport Time Cells (`rho = 2.0`)
# ---------------------------------------------------------------------------
def eval_st2_periodic_time_cells(seed: int, base_cfg: D422Config) -> dict[str, Any]:
    w_cfg = D422WorldConfig(
        preset="periodic_patch_labyrinth",
        initial_viability=1.65,
        act_thrust_cost=0.0040,
        starvation_enabled=False,
        permute_banks=True,
        patch_t_fast=34,
        patch_t_slow=102,
        patch_harvest_gain=0.55,
        patch_premature_cost=-0.22,
        patch_probe_cooldown=11,
        sigma_odom=0.0045,
        sigma_gyro=0.011,
    )
    w_seed = seed * 1000 + 201
    cal_steps = 380
    eval_steps = 600

    def _run_arm(arm_name: str, *, enable_tc: bool, single_band: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.n_sheets = 1
        cfg.enable_causal_subgoal = False
        cfg.enable_time_cells = bool(enable_tc)
        cfg.time_cell_single_band = bool(single_band)
        world = StrategicMazeWorld(w_seed, w_cfg)
        _require(21 <= world.initial_interior_wall_count <= 25,
                 f"ST2 6x6 wall count out of range: {world.initial_interior_wall_count}")
        org = StrategicLivingMind(seed * 1000 + 202, cfg)

        r_cal = _run_ticks(org, world, cal_steps, verify_every_tick=True)
        r_ev = _run_ticks(org, world, eval_steps, verify_every_tick=True)

        harv = int(r_ev["patch_harvests"])
        prem = int(r_ev["premature_visits"])
        act_t = int(r_ev["act_ticks"])
        net_score = 1.00 * float(harv) - 0.65 * float(prem) - 0.0020 * float(act_t)
        eff = float(harv) / float(max(1, harv + prem))

        st = _collect_org_stats(org)
        recs = (r_cal, r_ev)
        return {
            "arm": arm_name,
            "interior_walls": int(world.initial_interior_wall_count),
            "patch_periods": list(world.patch_periods),
            "cal_harvests": int(r_cal["patch_harvests"]),
            "cal_premature": int(r_cal["premature_visits"]),
            "eval_harvests": harv,
            "eval_premature": prem,
            "eval_act_ticks": act_t,
            "eval_think_ticks": int(r_ev["think_ticks"]),
            "net_foraging_score": round(net_score, 6),
            "harvest_efficiency": round(eff, 6),
            "steps_run": sum(int(r["steps_run"]) for r in recs),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in recs),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in recs),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in recs),
            "think_ticks": sum(int(r["think_ticks"]) for r in recs),
            "act_ticks": sum(int(r["act_ticks"]) for r in recs),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in recs),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in recs),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in recs),
            **st,
        }

    return {
        "intact_rho2": _run_arm("Intact_TimeCells_Rho2", enable_tc=True, single_band=False),
        "no_timecells": _run_arm("NoTimeCells_StaticMemory", enable_tc=False, single_band=False),
        "single_band": _run_arm("SingleTimescale_1Band", enable_tc=True, single_band=True),
    }


# ---------------------------------------------------------------------------
# ST3a & ST3b: Embodied Non-Abelian SU(2) Portals & Spatial Active Questioning
# ---------------------------------------------------------------------------
def eval_st3_nonabelian_active_questioning(seed: int, base_cfg: D422Config) -> dict[str, Any]:
    rng_s = np.random.default_rng([20261129, 64223, int(seed)])
    global_sign = +1 if int(rng_s.integers(0, 2)) == 0 else -1
    probe_side = +1 if int(rng_s.integers(0, 2)) == 0 else -1

    tex_rng = np.random.default_rng([20261129, 94531, int(seed)])
    lm_bank = (
        _make_orthonormal_complex_bank(tex_rng, 24, 8),
        _make_orthonormal_complex_bank(tex_rng, 24, 8),
    )

    # Balanced schedules (zero directional or order bias!)
    train_orders = [0] * 8 + [1] * 8
    rng_s.shuffle(train_orders)

    st3a_orders = [0] * 6 + [1] * 6
    rng_s.shuffle(st3a_orders)

    st3b_trials: list[tuple[int, bool]] = (
        [(0, False)] * 4 + [(1, False)] * 4 + [(0, True)] * 4 + [(1, True)] * 4
    )
    rng_s.shuffle(st3b_trials)

    max_tr_steps = 46

    def _run_trials(
        org: StrategicLivingMind,
        schedule: list[tuple[int, bool]],
        *,
        allow_probe: bool,
        seed_offset: int,
    ) -> dict[str, Any]:
        tot_steps = 0
        tot_obs = 0
        tot_cons = 0
        all_ok = True
        tot_think = 0
        tot_act = 0
        tot_cross = 0
        tot_vt = 0
        tot_vl = 0
        n_correct = 0
        n_resolved = 0
        val_sum = 0.0
        probe_clear = 0
        probe_masked = 0
        clear_val_sum = 0.0
        masked_val_sum = 0.0
        n_clear = 0
        n_masked = 0

        for idx, (ord_v, is_masked) in enumerate(schedule):
            wc = D422WorldConfig(
                preset="nonabelian_probe_labyrinth",
                initial_viability=2.50,
                starvation_enabled=False,
                portal_order=int(ord_v),
                portal_masked=bool(is_masked),
                portal_global_sign=int(global_sign),
                probe_side=int(probe_side),
                portal_goal_gain=1.00,
                portal_toxin_penalty=-1.40,
                probe_activation_cost=0.40,
                sigma_odom=0.0035,
                sigma_gyro=0.008,
            )
            world = StrategicMazeWorld(
                seed * 1000 + seed_offset + idx, wc, shared_landmark_bank=lm_bank,
            )
            org.begin_new_portal_trial(allow_probe=allow_probe)
            r = _run_ticks(org, world, max_tr_steps, stop_on_portal_choice=True, verify_every_tick=True)
            tot_steps += int(r["steps_run"])
            tot_obs += int(r["obs_checks_passed"])
            tot_cons += int(r["cons_checks_passed"])
            all_ok = all_ok and bool(r["obs_all_ok"])
            tot_think += int(r["think_ticks"])
            tot_act += int(r["act_ticks"])
            tot_cross += int(r["wall_crossings"])
            tot_vt += int(r["ticks_verified_zero_crossings"])
            tot_vl += int(r["legs_verified_zero_crossings"])

            tr_val = float(r["portal_outcome_sum"]) - float(r["probe_cost_paid"]) - 0.0020 * float(r["act_ticks"])
            val_sum += tr_val
            if r["portal_choice_done"]:
                n_resolved += 1
                if r["portal_choice_correct"]:
                    n_correct += 1
            if is_masked:
                n_masked += 1
                masked_val_sum += tr_val
                if r["probe_visited"]:
                    probe_masked += 1
            else:
                n_clear += 1
                clear_val_sum += tr_val
                if r["probe_visited"]:
                    probe_clear += 1

        n_tr = max(1, len(schedule))
        return {
            "n_trials": len(schedule),
            "n_resolved": int(n_resolved),
            "n_correct": int(n_correct),
            "accuracy": round(float(n_correct) / float(n_tr), 6),
            "mean_value": round(val_sum / float(n_tr), 6),
            "mean_clear_value": round(clear_val_sum / float(max(1, n_clear)), 6),
            "mean_masked_value": round(masked_val_sum / float(max(1, n_masked)), 6),
            "probe_detours_clear": int(probe_clear),
            "probe_detours_masked": int(probe_masked),
            "steps_run": tot_steps,
            "obs_checks_passed": tot_obs,
            "cons_checks_passed": tot_cons,
            "obs_all_ok": bool(all_ok),
            "think_ticks": tot_think,
            "act_ticks": tot_act,
            "wall_crossings": tot_cross,
            "ticks_verified_zero_crossings": tot_vt,
            "legs_verified_zero_crossings": tot_vl,
        }

    # --- Train Intact SU(2) Spinor & Matched Abelian U(1) Twin ---
    cfg_su2 = copy.deepcopy(base_cfg)
    cfg_su2.n_sheets = 1
    cfg_su2.enable_causal_subgoal = False
    cfg_su2.use_abelian_u1_twin = False
    org_su2 = StrategicLivingMind(seed * 1000 + 301, cfg_su2)
    tr_su2 = _run_trials(org_su2, [(o, False) for o in train_orders], allow_probe=False, seed_offset=310)

    cfg_u1 = copy.deepcopy(cfg_su2)
    cfg_u1.use_abelian_u1_twin = True
    org_u1 = StrategicLivingMind(seed * 1000 + 302, cfg_u1)
    tr_u1 = _run_trials(org_u1, [(o, False) for o in train_orders], allow_probe=False, seed_offset=310)

    # Freeze plasticity (`ep_enabled = False`) for ALL held-out evaluations!
    su2_blob = org_su2.serialize_to_bytes()
    org_su2.cfg.ep_enabled = False
    org_u1.cfg.ep_enabled = False

    # --- ST3a Held-Out Clear-Portal Order Sensitivity ---
    ev_su2 = _run_trials(org_su2, [(o, False) for o in st3a_orders], allow_probe=False, seed_offset=340)
    ev_u1 = _run_trials(org_u1, [(o, False) for o in st3a_orders], allow_probe=False, seed_offset=340)

    # --- ST3b Held-Out Mixed Clear + Masked Spatial Active Questioning ---
    # All 3 arms start from IDENTICAL trained SU(2) weights (`su2_blob`) with frozen plasticity!
    st3b_arms: dict[str, dict[str, Any]] = {}
    for arm_key, pol_name, org_seed_off in (
        ("gate", "gate", 361),
        ("always_rush", "always_rush", 362),
        ("always_detour", "always_detour", 363),
    ):
        c_p = copy.deepcopy(cfg_su2)
        c_p.ep_enabled = False
        c_p.probe_policy = pol_name
        o_p = StrategicLivingMind.from_bytes(su2_blob, seed * 1000 + org_seed_off, c_p)
        ev_p = _run_trials(o_p, st3b_trials, allow_probe=True, seed_offset=370)
        st_p = _collect_org_stats(o_p)
        st3b_arms[arm_key] = {"arm": f"ST3b_{pol_name}", **ev_p, **st_p}

    st_su2 = _collect_org_stats(org_su2)
    st_u1 = _collect_org_stats(org_u1)

    def _combine(arm: str, r1: dict[str, Any], r2: dict[str, Any], st: dict[str, Any]) -> dict[str, Any]:
        return {
            "arm": arm,
            "train_acc": float(r1["accuracy"]),
            "held_out_acc": float(r2["accuracy"]),
            "held_out_value": float(r2["mean_value"]),
            "held_out_resolved": int(r2["n_resolved"]),
            "steps_run": int(r1["steps_run"]) + int(r2["steps_run"]),
            "obs_checks_passed": int(r1["obs_checks_passed"]) + int(r2["obs_checks_passed"]),
            "cons_checks_passed": int(r1["cons_checks_passed"]) + int(r2["cons_checks_passed"]),
            "obs_all_ok": bool(r1["obs_all_ok"]) and bool(r2["obs_all_ok"]),
            "think_ticks": int(r1["think_ticks"]) + int(r2["think_ticks"]),
            "act_ticks": int(r1["act_ticks"]) + int(r2["act_ticks"]),
            "wall_crossings": int(r1["wall_crossings"]) + int(r2["wall_crossings"]),
            "ticks_verified_zero_crossings": int(r1["ticks_verified_zero_crossings"]) + int(r2["ticks_verified_zero_crossings"]),
            "legs_verified_zero_crossings": int(r1["legs_verified_zero_crossings"]) + int(r2["legs_verified_zero_crossings"]),
            **st,
        }

    return {
        "global_sign": int(global_sign),
        "probe_side": int(probe_side),
        "st3a_su2": _combine("Intact_SU2_Spinor", tr_su2, ev_su2, st_su2),
        "st3a_u1": _combine("Abelian_U1_Quotient", tr_u1, ev_u1, st_u1),
        "st3b_gate": st3b_arms["gate"],
        "st3b_always_rush": st3b_arms["always_rush"],
        "st3b_always_detour": st3b_arms["always_detour"],
    }


# ---------------------------------------------------------------------------
# ST4: 7x7 Grand Rat-Maze Full-Stack Gauntlet + R3 Byte Kill-and-Restart + Relocation
# ---------------------------------------------------------------------------
def eval_st4_grand_rat_maze_7x7(seed: int, base_cfg: D422Config) -> dict[str, Any]:
    w_cfg = D422WorldConfig(
        preset="grand_rat_maze_7x7_gauntlet",
        initial_viability=1.65,
        act_thrust_cost=0.0036,
        starvation_enabled=False,  # Life 1 discovery; starvation ON for Lives 2..4!
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=False,
        permute_banks=True,
        sigma_odom=0.0045,
        sigma_gyro=0.011,
    )
    w_seed = seed * 1000 + 401
    life1_steps = 680
    eval_steps = 250
    reloc_steps = 240

    def _run_arm(
        arm_name: str,
        *,
        enable_causal: bool,
        enable_surprise: bool,
        wipe_after_kill: bool,
    ) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.enable_causal_subgoal = bool(enable_causal)
        cfg.enable_surprise_gate = bool(enable_surprise)
        cfg.n_sheets = 2 if enable_causal else 1
        world = StrategicMazeWorld(w_seed, w_cfg)
        _require(31 <= world.initial_interior_wall_count <= 35,
                 f"ST4 7x7 wall count out of range: {world.initial_interior_wall_count}")
        org = StrategicLivingMind(seed * 1000 + 402, cfg)

        lives: list[dict[str, Any]] = []
        org_parts: list[dict[str, Any]] = []

        # Life 1: Discovery of 7x7 Grand Rat Labyrinth (33 walls)
        r1 = _run_ticks(org, world, life1_steps, stop_on_goal=True, verify_every_tick=True)
        r1["life"] = 1
        lives.append(r1)

        # TRUE R3 Zero-Pickle Byte Kill-and-Restart between Life 1 and Life 2!
        org_parts.append(_collect_org_stats(org))
        byte_payload_len = 0
        byte_rt_err = 0.0
        if not wipe_after_kill:
            blob = org.serialize_to_bytes()
            byte_payload_len = len(blob)
            gx_ref = org.gx.copy()
            c_map_ref = org.C_causal_map.copy()
            body_ref = org.body_C.copy()
            del org
            org = StrategicLivingMind.from_bytes(blob, seed * 1000 + 409, cfg)
            byte_rt_err = max(
                float(np.max(np.abs(gx_ref - org.gx))),
                float(np.max(np.abs(c_map_ref - org.C_causal_map))),
                float(np.max(np.abs(body_ref - org.body_C))),
            )
            _require(byte_rt_err == 0.0, f"ST4 R3 Byte roundtrip error non-zero: {byte_rt_err}")
        else:
            del org
            org = StrategicLivingMind(seed * 1000 + 408, cfg)

        world.cfg.starvation_enabled = True
        eval_score_sum = 0.0
        eval_goals_sum = 0

        # Lives 2 & 3: Post-restart 7x7 Key -> Door -> Goal mastery!
        for life_idx in (2, 3):
            world.respawn_at_start(jitter_pos=0.02, jitter_ang=0.14, reset_entities=True, reset_viability=True, relock_door=True)
            if wipe_after_kill:
                org_parts.append(_collect_org_stats(org))
                org = StrategicLivingMind(seed * 1000 + 410 + life_idx, cfg)
            else:
                org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            sp = 0.55 * float(eval_steps - rl["first_capture_step"]) / float(eval_steps) if rl["goal_captures"] > 0 else 0.0
            sc = 1.60 * float(rl["goal_captures"]) + 0.35 * float(rl["nutrient_captures"]) - 0.55 * float(rl["toxin_hits"]) + sp
            rl["life"] = life_idx
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            eval_score_sum += sc
            eval_goals_sum += int(rl["goal_captures"])

        # Mid-gauntlet secret Goal Relocation before Lives 4..5!
        moved = world.relocate_goal_to_opposite_corner()
        _require(moved, "ST4 goal relocation failed")
        reloc_goals_sum = 0
        for rel_idx in (4, 5):
            world.respawn_at_start(jitter_pos=0.02, jitter_ang=0.14, reset_entities=True, reset_viability=True, relock_door=True)
            if wipe_after_kill:
                org_parts.append(_collect_org_stats(org))
                org = StrategicLivingMind(seed * 1000 + 410 + rel_idx, cfg)
            else:
                org.begin_new_life(clear_fatigue=True)
            rr = _run_ticks(org, world, reloc_steps, stop_on_goal=True, verify_every_tick=True)
            spr = 0.55 * float(reloc_steps - rr["first_capture_step"]) / float(reloc_steps) if rr["goal_captures"] > 0 else 0.0
            scr = 1.60 * float(rr["goal_captures"]) + 0.35 * float(rr["nutrient_captures"]) - 0.55 * float(rr["toxin_hits"]) + spr
            rr["life"] = rel_idx
            rr["life_score"] = round(scr, 6)
            lives.append(rr)
            eval_score_sum += scr
            eval_goals_sum += int(rr["goal_captures"])
            reloc_goals_sum += int(rr["goal_captures"])

        _require(world.key_direct_reward_total == 0.0, f"ST4 Key Switch non-zero reward: {world.key_direct_reward_total}")
        org_parts.append(_collect_org_stats(org))
        merged = _merge_org_stats(org_parts)
        return {
            "arm": arm_name,
            "interior_walls_locked": int(world.initial_interior_wall_count),
            "byte_restart_payload_bytes": int(byte_payload_len),
            "byte_roundtrip_err": float(byte_rt_err),
            "life1_goal": int(r1["goal_captures"]),
            "lives24_score": round(eval_score_sum, 6),
            "lives24_goals": int(eval_goals_sum),
            "life4_reloc_goal": int(reloc_goals_sum),
            "steps_run": sum(int(r["steps_run"]) for r in lives),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in lives),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in lives),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
            "think_ticks": sum(int(r["think_ticks"]) for r in lives),
            "act_ticks": sum(int(r["act_ticks"]) for r in lives),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
            **merged,
        }

    return {
        "intact": _run_arm("Intact_FullStack_ByteRestart", enable_causal=True, enable_surprise=True, wipe_after_kill=False),
        "wiped": _run_arm("Wiped_BlankSlate", enable_causal=True, enable_surprise=True, wipe_after_kill=True),
        "no_subgoal_no_surprise": _run_arm("NoSubgoalNoSurprise", enable_causal=False, enable_surprise=False, wipe_after_kill=False),
    }


# ---------------------------------------------------------------------------
# ST5: Removable Phase-Coded Proto-Language (`Veteran MOUTH -> Naive EAR` + Severing!)
# ---------------------------------------------------------------------------
def eval_st5_proto_language_transfer(seed: int, base_cfg: D422Config) -> dict[str, Any]:
    w_cfg_vet = D422WorldConfig(
        preset="proto_language_twin_maze",
        initial_viability=1.65,
        act_thrust_cost=0.0036,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=0.0045,
        sigma_gyro=0.011,
    )
    vet_w_seed = seed * 1000 + 501
    world_vet = StrategicMazeWorld(vet_w_seed, w_cfg_vet)
    _require(21 <= world_vet.initial_interior_wall_count <= 25,
             f"ST5 Vet 6x6 wall count out of range: {world_vet.initial_interior_wall_count}")
    shared_perm = world_vet.bank_perm

    cfg_vet = copy.deepcopy(base_cfg)
    cfg_vet.enable_causal_subgoal = True
    cfg_vet.n_sheets = 2
    cfg_vet.mouth_enabled = True
    org_vet = StrategicLivingMind(seed * 1000 + 504, cfg_vet)

    # Train Veteran on Maze_Vet (Life 1 discovery + Life 2 consolidation)
    r_v1 = _run_ticks(org_vet, world_vet, 520, stop_on_goal=True, verify_every_tick=True)
    world_vet.respawn_at_start(jitter_pos=0.02, jitter_ang=0.14, reset_entities=True, reset_viability=True, relock_door=True)
    org_vet.begin_new_life(clear_fatigue=True)
    r_v2 = _run_ticks(org_vet, world_vet, 240, stop_on_goal=True, verify_every_tick=True)
    vet_train_stats = _collect_org_stats(org_vet)

    # Extract STRICTLY 4-channel phase-coded oscillatory broadcast (`64` bytes, zero weight copying!)
    wave_vet = org_vet.mouth_broadcast()
    _require(wave_vet.shape == (N_EAR_CHANNELS,) and wave_vet.nbytes == 64, "Invalid Veteran MOUTH wave shape")

    # Exact amplitude/power-matched Haar-uniform S^1 (`U(0, 2*pi)`, E[cos]=0 exact!)
    # phase-scrambled broadcasts — one independent Haar draw per unseen twin 6x6 maze!
    naive_maze_seeds = (seed * 1000 + 502, seed * 1000 + 503, seed * 1000 + 505)
    rng_scr = np.random.default_rng([20261129, 75501, int(seed)])
    waves_scrambled: list[np.ndarray] = []
    scramble_amp_err = 0.0
    for _ in naive_maze_seeds:
        rand_phases = rng_scr.uniform(0.0, 2.0 * math.pi, size=N_EAR_CHANNELS)
        w_sc = wave_vet * np.exp(1j * rand_phases)
        err_m = float(np.max(np.abs(np.abs(w_sc) - np.abs(wave_vet))))
        if err_m > scramble_amp_err:
            scramble_amp_err = err_m
        waves_scrambled.append(w_sc)
    _require(scramble_amp_err < 1e-14, f"ST5 Haar-scrambled wave amplitude mismatch: {scramble_amp_err}")
    wave_silent = np.zeros(N_EAR_CHANNELS, dtype=np.complex128)

    # --- S7 Removable Language Severing Test on Veteran (`THOUGHT-3`) ---
    # Clone trained Veteran onto identical Life-3 maze with mouth_enabled=True vs mouth_enabled=False (severed!)
    vet_blob = org_vet.serialize_to_bytes()
    vet_eval_steps = 200
    vet_scores: dict[str, float] = {}
    vet_extra_recs: list[dict[str, Any]] = []
    vet_extra_stats: list[dict[str, Any]] = []
    for v_tag, m_en, is_wiped in (
        ("unsevered", True, False),
        ("severed", False, False),
        ("wiped", False, True),
    ):
        w_v3 = StrategicMazeWorld(vet_w_seed, D422WorldConfig(
            preset="proto_language_twin_maze",
            initial_viability=1.60,
            act_thrust_cost=0.0036,
            starvation_enabled=True,
            permute_banks=True,
            sigma_odom=0.0045,
            sigma_gyro=0.011,
        ))
        c_v3 = copy.deepcopy(cfg_vet)
        c_v3.mouth_enabled = bool(m_en)
        c_v3.ear_enabled = bool(m_en)
        o_v3 = StrategicLivingMind(seed * 1000 + 509, c_v3) if is_wiped else StrategicLivingMind.from_bytes(vet_blob, seed * 1000 + 509, c_v3)
        o_v3.begin_new_life(clear_fatigue=True)
        # Call mouth_broadcast() mid-episode on unsevered vs severed to confirm zero side-effect!
        _ = o_v3.mouth_broadcast()
        r_v3 = _run_ticks(o_v3, w_v3, vet_eval_steps, stop_on_goal=True, verify_every_tick=True)
        _ = o_v3.mouth_broadcast()
        sp_v = 0.55 * float(vet_eval_steps - r_v3["first_capture_step"]) / float(vet_eval_steps) if r_v3["goal_captures"] > 0 else 0.0
        vet_scores[v_tag] = round(
            1.60 * float(r_v3["goal_captures"]) + 0.40 * float(r_v3["nutrient_captures"]) - 0.60 * float(r_v3["toxin_hits"]) + sp_v,
            6,
        )
        vet_extra_recs.append(r_v3)
        vet_extra_stats.append(_collect_org_stats(o_v3))

    vet_sever_abs_diff = abs(vet_scores["severed"] - vet_scores["unsevered"])
    _require(vet_sever_abs_diff == 0.0, f"THOUGHT-3 Severing invariance violated: diff={vet_sever_abs_diff}")

    # --- Naive Listeners on 3 UNSEEN Twin 6x6 Rat Labyrinths (Zero Weight Copying!) ---
    naive_steps = 260

    def _run_naive_arm(arm_name: str, waves_per_maze: list[np.ndarray], *, ear_en: bool) -> dict[str, Any]:
        sub_recs: list[dict[str, Any]] = []
        sub_stats: list[dict[str, Any]] = []
        wall_counts: list[int] = []
        tot_score = 0.0

        for idx_m, m_seed in enumerate(naive_maze_seeds):
            wc_n = D422WorldConfig(
                preset="proto_language_twin_maze",
                initial_viability=1.60,
                act_thrust_cost=0.0036,
                starvation_enabled=True,
                permute_banks=False,  # Uses shared hidden permutation from Veteran's world!
                sigma_odom=0.0045,
                sigma_gyro=0.011,
            )
            world_n = StrategicMazeWorld(m_seed, wc_n, shared_bank_perm=shared_perm)
            _require(21 <= world_n.initial_interior_wall_count <= 25,
                     f"ST5 Naive 6x6 wall count out of range: {world_n.initial_interior_wall_count}")
            wall_counts.append(int(world_n.initial_interior_wall_count))
            world_n.set_ear_wave(waves_per_maze[idx_m])

            cfg_n = copy.deepcopy(base_cfg)
            cfg_n.enable_causal_subgoal = True
            cfg_n.n_sheets = 2
            cfg_n.ear_enabled = bool(ear_en)
            # Brand-new blank-slate Naive organism (`body_C = 0`, `C_causal = 0`, `gx = gy = 1`)!
            org_n = StrategicLivingMind(seed * 1000 + 520 + idx_m, cfg_n)

            r_n = _run_ticks(org_n, world_n, naive_steps, stop_on_goal=True, verify_every_tick=True)
            sp_n = 0.45 * float(naive_steps - r_n["first_capture_step"]) / float(naive_steps) if r_n["goal_captures"] > 0 else 0.0
            sc_n = 1.60 * float(r_n["goal_captures"]) + 0.45 * float(r_n["nutrient_captures"]) - 0.65 * float(r_n["toxin_hits"]) + sp_n
            r_n["maze_score"] = round(sc_n, 6)
            tot_score += sc_n
            sub_recs.append(r_n)
            sub_stats.append(_collect_org_stats(org_n))

        merged = _merge_org_stats(sub_stats)
        return {
            "arm": arm_name,
            "interior_walls_unseen": wall_counts,
            "life1_unseen_score": round(tot_score, 6),
            "goals": sum(int(r["goal_captures"]) for r in sub_recs),
            "nutrients": sum(int(r["nutrient_captures"]) for r in sub_recs),
            "toxins": sum(int(r["toxin_hits"]) for r in sub_recs),
            "keys": sum(int(r["key_activations"]) for r in sub_recs),
            "steps_run": sum(int(r["steps_run"]) for r in sub_recs),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in sub_recs),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in sub_recs),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in sub_recs),
            "think_ticks": sum(int(r["think_ticks"]) for r in sub_recs),
            "act_ticks": sum(int(r["act_ticks"]) for r in sub_recs),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in sub_recs),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in sub_recs),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in sub_recs),
            **merged,
        }

    vet_all_recs = [r_v1, r_v2] + vet_extra_recs
    vet_merged = _merge_org_stats([vet_train_stats] + vet_extra_stats)
    vet_summary = {
        "arm": "Veteran_Speaker_And_SeverTest",
        "interior_walls_locked": int(world_vet.initial_interior_wall_count),
        "mouth_broadcast_bytes": int(wave_vet.nbytes),
        "scramble_amp_err": float(f"{scramble_amp_err:.3e}"),
        "veteran_unsevered_score": float(vet_scores["unsevered"]),
        "veteran_severed_score": float(vet_scores["severed"]),
        "veteran_wiped_score": float(vet_scores["wiped"]),
        "veteran_sever_abs_diff": float(vet_sever_abs_diff),
        "steps_run": sum(int(r["steps_run"]) for r in vet_all_recs),
        "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in vet_all_recs),
        "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in vet_all_recs),
        "obs_all_ok": all(bool(r["obs_all_ok"]) for r in vet_all_recs),
        "think_ticks": sum(int(r["think_ticks"]) for r in vet_all_recs),
        "act_ticks": sum(int(r["act_ticks"]) for r in vet_all_recs),
        "wall_crossings": sum(int(r["wall_crossings"]) for r in vet_all_recs),
        "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in vet_all_recs),
        "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in vet_all_recs),
        **vet_merged,
    }

    return {
        "veteran": vet_summary,
        "naive_veteran": _run_naive_arm("Naive_VeteranBroadcast", [wave_vet] * len(naive_maze_seeds), ear_en=True),
        "naive_scrambled": _run_naive_arm("Naive_ScrambledBroadcast", waves_scrambled, ear_en=True),
        "naive_silent": _run_naive_arm("Naive_Silent", [wave_silent] * len(naive_maze_seeds), ear_en=False),
    }


# ---------------------------------------------------------------------------
# Full Single-Seed Evaluation
# ---------------------------------------------------------------------------
def evaluate_single_seed(seed: int, base_cfg: D422Config, *, run_unit_checks: bool = False) -> dict[str, Any]:
    st1 = eval_st1_causal_key_door(seed, base_cfg)
    st2 = eval_st2_periodic_time_cells(seed, base_cfg)
    st3 = eval_st3_nonabelian_active_questioning(seed, base_cfg)
    st4 = eval_st4_grand_rat_maze_7x7(seed, base_cfg)
    st5 = eval_st5_proto_language_transfer(seed, base_cfg)

    arm_recs = [
        st1["intact"], st1["myopic"], st1["wiped"],
        st2["intact_rho2"], st2["no_timecells"], st2["single_band"],
        st3["st3a_su2"], st3["st3a_u1"], st3["st3b_gate"], st3["st3b_always_rush"], st3["st3b_always_detour"],
        st4["intact"], st4["wiped"], st4["no_subgoal_no_surprise"],
        st5["veteran"], st5["naive_veteran"], st5["naive_scrambled"], st5["naive_silent"],
    ]

    steps_total = sum(int(a["steps_run"]) for a in arm_recs)
    obs_checks_total = sum(int(a["obs_checks_passed"]) for a in arm_recs)
    cons_checks_total = sum(int(a["cons_checks_passed"]) for a in arm_recs)
    obs_all_ok = (
        all(bool(a["obs_all_ok"]) for a in arm_recs)
        and (obs_checks_total == steps_total)
        and (cons_checks_total == steps_total)
        and (steps_total > 0)
    )

    lyap_viol = sum(int(a["lyapunov_violations"]) for a in arm_recs)
    lyap_sub = sum(int(a["lyapunov_substeps_checked"]) for a in arm_recs)
    max_ep_res = max(float(a["max_ep_relax_res"]) for a in arm_recs)
    ep_unconv_total = sum(int(a["ep_unconverged_count"]) for a in arm_recs)
    max_ep_k = max(float(a["max_ep_kappa"]) for a in arm_recs)
    max_herm = max(float(a["max_hermiticity_err"]) for a in arm_recs)
    max_cap_sq = max(float(a["max_capital_sq_observed"]) for a in arm_recs)
    wall_cross_total = sum(int(a["wall_crossings"]) for a in arm_recs)
    ticks_ver_total = sum(int(a["ticks_verified_zero_crossings"]) for a in arm_recs)
    legs_ver_total = sum(int(a["legs_verified_zero_crossings"]) for a in arm_recs)

    intact_arms = [
        st1["intact"], st2["intact_rho2"], st3["st3a_su2"], st3["st3b_gate"], st4["intact"], st5["naive_veteran"],
    ]
    intact_think_total = sum(int(a["think_ticks"]) for a in intact_arms)
    intact_act_total = sum(int(a["act_ticks"]) for a in intact_arms)
    intact_min_chiral = min(float(a["min_chiral_current"]) for a in intact_arms)

    st3b_best_fixed = max(
        float(st3["st3b_always_rush"]["mean_value"]),
        float(st3["st3b_always_detour"]["mean_value"]),
    )

    contrasts = {
        "ST1_CausalSubgoal_KeyDoorGoal_Intact_vs_Myopic": round(
            float(st1["intact"]["lives24_score"]) - float(st1["myopic"]["lives24_score"]), 6
        ),
        "ST2_TimeCells_PeriodicForaging_Intact_vs_NoTimeCells": round(
            float(st2["intact_rho2"]["net_foraging_score"]) - float(st2["no_timecells"]["net_foraging_score"]), 6
        ),
        "ST3a_NonAbelian_SU2_OrderPortals_vs_AbelianU1": round(
            float(st3["st3a_su2"]["held_out_value"]) - float(st3["st3a_u1"]["held_out_value"]), 6
        ),
        "ST3b_SpatialActiveQuestioning_Gate_vs_BestFixed": round(
            float(st3["st3b_gate"]["mean_value"]) - st3b_best_fixed, 6
        ),
        "ST4_GrandRatMaze7x7_FullStackByteRestart_vs_Wiped": round(
            float(st4["intact"]["lives24_score"]) - float(st4["wiped"]["lives24_score"]), 6
        ),
        "ST5_ProtoLanguage_VeteranBroadcast_vs_Scrambled": round(
            float(st5["naive_veteran"]["life1_unseen_score"]) - float(st5["naive_scrambled"]["life1_unseen_score"]), 6
        ),
    }

    secondary_contrasts = {
        "S1_ST1_KeyToGoal_Intact_vs_Wiped": round(
            float(st1["intact"]["lives24_score"]) - float(st1["wiped"]["lives24_score"]), 6
        ),
        "S2_ST1_KeyCaptures_Intact_vs_Myopic": round(
            float(st1["intact"]["lives24_keys"]) - float(st1["myopic"]["lives24_keys"]), 6
        ),
        "S3_ST2_Intact_vs_SingleTimescale": round(
            float(st2["intact_rho2"]["net_foraging_score"]) - float(st2["single_band"]["net_foraging_score"]), 6
        ),
        "S4_ST2_HarvestEfficiency_Intact_vs_NoTimeCells": round(
            float(st2["intact_rho2"]["harvest_efficiency"]) - float(st2["no_timecells"]["harvest_efficiency"]), 6
        ),
        "S5_ST4_Intact_vs_NoSubgoalNoSurprise": round(
            float(st4["intact"]["lives24_score"]) - float(st4["no_subgoal_no_surprise"]["lives24_score"]), 6
        ),
        "S7_ST5_RemovableLanguage_VeteranSevered_vs_Wiped": round(
            float(st5["veteran"]["veteran_severed_score"]) - float(st5["veteran"]["veteran_wiped_score"]), 6
        ),
        "S8_ST5_ProtoLanguage_VeteranBroadcast_vs_Silent": round(
            float(st5["naive_veteran"]["life1_unseen_score"]) - float(st5["naive_silent"]["life1_unseen_score"]), 6
        ),
    }

    runtime_activations = {
        "st1_causal_consolidations": int(st1["intact"]["causal_consolidations_count"]),
        "st1_sheet1_ticks": int(st1["intact"]["sheet1_ticks"]),
        "st2_time_cell_ep_updates": int(st2["intact_rho2"]["time_cell_ep_updates"]),
        "st2_time_cell_wait_ticks": int(st2["intact_rho2"]["time_cell_wait_ticks"]),
        "st3a_portal_ep_updates": int(st3["st3a_su2"]["portal_ep_updates"]),
        "st3b_gate_probe_clear": int(st3["st3b_gate"]["probe_detours_clear"]),
        "st3b_gate_probe_masked": int(st3["st3b_gate"]["probe_detours_masked"]),
        "st4_surprise_gate_openings": int(st4["intact"]["surprise_gate_openings"]),
        "st4_w_seq_updates": int(st4["intact"]["w_seq_updates_count"]),
        "st4_sheet1_ticks": int(st4["intact"]["sheet1_ticks"]),
        "st4_byte_roundtrip_err": float(st4["intact"]["byte_roundtrip_err"]),
        "st5_veteran_sever_abs_diff": float(st5["veteran"]["veteran_sever_abs_diff"]),
        "st5_mouth_broadcast_bytes": int(st5["veteran"]["mouth_broadcast_bytes"]),
    }

    invariants = {
        "unique_steps_total": int(steps_total),
        "zero_gps_obs_checks_passed": int(obs_checks_total),
        "sanitized_cons_checks_passed": int(cons_checks_total),
        "zero_gps_obs_all_ok": bool(obs_all_ok),
        "wall_crossings_total": int(wall_cross_total),
        "ticks_verified_zero_crossings": int(ticks_ver_total),
        "legs_verified_zero_crossings": int(legs_ver_total),
        "lyapunov_violations": int(lyap_viol),
        "lyapunov_substeps_checked": int(lyap_sub),
        "max_ep_relax_res": float(f"{max_ep_res:.3e}"),
        "ep_unconverged_count": int(ep_unconv_total),
        "max_ep_kappa": round(float(max_ep_k), 5),
        "max_hermiticity_err": float(f"{max_herm:.3e}"),
        "max_capital_sq_observed": round(float(max_cap_sq), 6),
        "intact_think_ticks": int(intact_think_total),
        "intact_act_ticks": int(intact_act_total),
        "think_and_act_both_active": bool(intact_think_total > 0 and intact_act_total > 0),
        "intact_min_chiral_current": round(float(intact_min_chiral), 6),
        "key_direct_reward_total": float(st1["intact"]["key_direct_reward_total"]),
        "s6_st4_byte_roundtrip_err": float(st4["intact"]["byte_roundtrip_err"]),
        "s7_st5_veteran_sever_abs_diff": float(st5["veteran"]["veteran_sever_abs_diff"]),
        "runtime_activations": runtime_activations,
    }

    return {
        "seed": int(seed),
        "invariants": invariants,
        "bessel_check": verify_bessel_accuracy() if run_unit_checks else None,
        "ep_gradcheck": run_ep_gradcheck(seed) if run_unit_checks else None,
        "pillar_invariants": verify_all_pillar_invariants() if run_unit_checks else None,
        "ST1": st1,
        "ST2": st2,
        "ST3": st3,
        "ST4": st4,
        "ST5": st5,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# ---------------------------------------------------------------------------
# Exact Nonparametric Inference & Multiplicity Control (m = 6 Holm-Bonferroni)
# ---------------------------------------------------------------------------
def exact_wilcoxon_signed_rank_detail(diffs: np.ndarray) -> dict[str, Any]:
    """Exact two-sided 2^m DP Wilcoxon signed-rank test (round 12, zeros dropped)."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return {"n_nz": 0, "num": 1, "den": 1, "p": 1.0}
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
    den = 1 << m
    return {"n_nz": int(m), "num": int(extreme), "den": int(den), "p": float(extreme) / float(den)}


def dp_wilcoxon_unit_check() -> dict[str, Any]:
    """Verify exact DP Wilcoxon against direct 2^m brute-force enumeration with ties & zero."""
    sample = np.array([0.0, 1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    d = exact_wilcoxon_signed_rank_detail(sample)
    nz = np.array([1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    ranks = np.array([1.5, 1.5, 3.0, 4.0, 5.0, 6.5, 6.5, 8.0, 9.0], dtype=np.float64)
    s_tot = float(np.sum(ranks))
    w_obs = float(np.sum(ranks[nz > 0]))
    dist_obs = abs(2.0 * w_obs - s_tot) - 1e-12
    bf_extreme = 0
    for mask in range(1 << len(nz)):
        w_cur = sum(ranks[b] for b in range(len(nz)) if (mask >> b) & 1)
        if abs(2.0 * w_cur - s_tot) >= dist_obs:
            bf_extreme += 1
    ok = bool(
        d["n_nz"] == 9
        and d["num"] == bf_extreme
        and d["den"] == 512
        and abs(d["p"] - float(bf_extreme) / 512.0) <= 1e-15
    )
    _require(ok, f"DP Wilcoxon unit check failed: dp={d}, bf_extreme={bf_extreme}")
    return {"verified": ok, **d}


def exact_sign_flip_perm_p(diffs: np.ndarray) -> float:
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    _require(m <= 22, f"Exact 2^m sign-flip test intended for m <= 22, got {m}")
    obs = abs(float(np.sum(nz))) - 1e-12
    n_perm = 1 << m
    idx = np.arange(n_perm, dtype=np.uint32)[:, None]
    bits = ((idx >> np.arange(m, dtype=np.uint32)) & 1).astype(np.float64)
    signs = 2.0 * bits - 1.0
    sums = np.abs(signs @ nz)
    return float(int(np.sum(sums >= obs))) / float(n_perm)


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

    rng_b = np.random.default_rng(20261129)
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

    wilc = exact_wilcoxon_signed_rank_detail(arr)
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
        "wilcoxon_n_nz": int(wilc["n_nz"]),
        "wilcoxon_num": int(wilc["num"]),
        "wilcoxon_den": int(wilc["den"]),
        "exact_wilcoxon_p_exact": float(wilc["p"]),
        "exact_wilcoxon_p_two_sided": round(float(wilc["p"]), 8),
        "exact_sign_p_two_sided": round(sign_p, 8),
        "exact_sign_flip_perm_p_two_sided": round(perm_p, 8),
        "loo_min_mean": round(min(loo_means), 6),
        "loo_max_mean": round(max(loo_means), 6),
        "loo_all_same_direction": bool(loo_all_dir),
    }


def holm_bonferroni(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict[str, Any]]:
    """Exact Holm-Bonferroni step-down procedure on unrounded exact p-values."""
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    out: dict[str, dict[str, Any]] = {}
    running_max = 0.0
    rejected_so_far = True
    for rank, (name, raw_p) in enumerate(items):
        mult = m - rank
        adj = min(1.0, float(raw_p) * float(mult))
        if adj < running_max:
            adj = running_max
        running_max = adj
        thresh = alpha / float(mult)
        sig = rejected_so_far and (float(raw_p) <= thresh)
        if not sig:
            rejected_so_far = False
        out[name] = {
            "raw_p": float(raw_p),
            "holm_adj_p": float(adj),
            "step_rank": rank + 1,
            "step_alpha_thresh": float(thresh),
            "significant_at_0_05": bool(sig),
        }
    return out


def benjamini_hochberg(p_map: dict[str, float], q: float = 0.05) -> dict[str, dict[str, Any]]:
    """Exact Benjamini-Hochberg FDR procedure on unrounded exact p-values."""
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    q_vals = [0.0] * m
    running_min = 1.0
    for idx in range(m - 1, -1, -1):
        val = min(1.0, float(items[idx][1]) * float(m) / float(idx + 1))
        if val < running_min:
            running_min = val
        q_vals[idx] = running_min
    out: dict[str, dict[str, Any]] = {}
    for idx, (name, raw_p) in enumerate(items):
        out[name] = {
            "raw_p": float(raw_p),
            "bh_q": float(q_vals[idx]),
            "significant_at_0_05": bool(q_vals[idx] <= q),
        }
    return out
