"""
Stage 6B Generalized Multi-Floor Sequential Reasoning Benchmark Suite & Exact Inference (`d423_tasks.py`).

Implements the 6 preregistered primary confirmatory contrasts (`m = 6`, Holm-Bonferroni `alpha = 0.05`)
+ mechanistic secondary contrasts (`S1-S6`, BH-FDR `q = 0.05`, plus exact `S7` R3 multi-floor byte
round-trip invariant), strictly disjoint `DEV_SEEDS = [42301, 42302, 42303]` and
`FRESH_SEEDS = [42311..42330]`, matched init RNG across paired arms, exact unique tick/leg/substep
counting, strict Zero-(x,y)-GPS observation checks AND sanitized consequence checks on EVERY tick,
zero AI/ML, zero graph search, and zero bare `assert`s:
  - `SQ1` (`SQ1_Starfish4Wing_CoupledProduct_vs_Myopic`, Wave 10 Thm 8): B=4 symmetric starfish hub
    (24 walls locked) + sealed Reward chamber (`Intact_CoupledProduct` vs `Myopic_NoPortal`;
    `S1_SQ1_FirstWingHubAccuracy`).
  - `SQ2` (`SQ2_Deep3FloorChain_Coupled_vs_Depth1Truncated`, Wave 10 Thm 6 K=2): True 2-step / 3-floor
    sequential chain `Trigger A [0] -> Chamber 1 (Trigger B [0]) -> Chamber 2 (Goal)` (25 walls locked;
    `Intact_CoupledProduct` vs `Truncated_Depth1_Only`; `S2_SQ2_Deep3Floor_vs_Myopic`).
  - `SQ3` (`SQ3_BridgeRelocationSelfHeal_Coupled_vs_DecoupledMaxPeak`, Wave 10 Thm 4 vs 7): Non-door
    Hazard Chasm neutralization + Secret Goal Relocation to Open Lobby on Floor 0 (`Intact_CoupledProduct`
    vs `Decoupled_MaxPeak_D422Style`; `S3_SQ3_WastedTriggerDetours_Decoupled_minus_Coupled`).
  - `SQ4` (`SQ4_LongCorridor_DirectedWSeq_vs_SymmetrizedWSeq`, Wave 10 Thms 2 & 3): Long multi-turn
    serpentine 6x6 Rat Labyrinth (25 walls, high screening `kappa/D`, elevated odometry drift;
    `Intact_DirectedWSeq` vs norm-matched `Symmetrized_WSeq`; `S4_SQ4_DirectedWSeq_vs_NoWSeq`).
  - `SQ5` (`SQ5_CrossRegimeCredit_Partitioned_vs_TerminalFlush`, Wave 10 Thm 1): Long-corridor 2-stage
    causal maze (25 walls locked, elevated `kappa/D`, identical coupled product-graph wave across both
    arms; `Intact_Partitioned` vs `TerminalFlushOnly_D422Bug`; `S5_SQ5_Floor0_WSeqNorm_Partitioned_vs_Terminal`).
  - `SQ6` (`SQ6_OrderLock_CoupledProduct_vs_OrderBlindSingleFloor`): Generalized order-dependent
    combination lock (`alpha -> beta != beta -> alpha`, dead-end Regime 3 on wrong first pad, true R3
    multi-floor byte kill-and-restart between discovery & eval; `Intact_CoupledProduct` vs
    `OrderBlind_SingleFloor`; `S6_SQ6_CorrectOrderRate`, `S7_R3_MultiFloor_ByteRoundtripExact`).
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

from d423_engine import (  # noqa: E402
    D423Config,
    GeneralizedSequentialMind,
    MAX_FLOORS,
    run_ep_gradcheck,
    verify_all_pillar_invariants,
    verify_bessel_accuracy,
)
from d423_world import (  # noqa: E402
    D423WorldConfig,
    SequentialReasoningWorld,
    _require,
    sanitize_consequence,
    verify_egocentric_zero_gps_obs,
    verify_sanitized_cons,
)

DEV_SEEDS: list[int] = [42301, 42302, 42303]
FRESH_SEEDS: list[int] = list(range(42311, 42331))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("SQ1_Starfish4Wing_CoupledProduct_vs_Myopic", "SQ1", "positive"),
    ("SQ2_Deep3FloorChain_Coupled_vs_Depth1Truncated", "SQ2", "positive"),
    ("SQ3_BridgeRelocationSelfHeal_Coupled_vs_DecoupledMaxPeak", "SQ3", "positive"),
    ("SQ4_LongCorridor_DirectedWSeq_vs_SymmetrizedWSeq", "SQ4", "positive"),
    ("SQ5_CrossRegimeCredit_Partitioned_vs_TerminalFlush", "SQ5", "positive"),
    ("SQ6_OrderLock_CoupledProduct_vs_OrderBlindSingleFloor", "SQ6", "positive"),
)


def _run_ticks(
    org: GeneralizedSequentialMind,
    world: SequentialReasoningWorld,
    max_steps: int,
    *,
    stop_on_goal: bool = False,
    verify_every_tick: bool = True,
) -> dict[str, Any]:
    obs_checks_passed = 0
    cons_checks_passed = 0
    start_step = int(world.step_count)
    start_goals = int(world.goal_captures)
    start_nuts = int(world.nutrient_captures)
    start_tox = int(world.toxin_hits)
    start_trigs = int(world.trigger_activations)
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
    tr_act = int(world.trigger_activations) - start_trigs

    return {
        "steps_run": steps_run,
        "goal_captures": g_cap,
        "nutrient_captures": n_cap,
        "toxin_hits": t_hit,
        "trigger_activations": tr_act,
        "starved": bool(world.starved),
        "terminal_viability": round(float(world.viability), 6),
        "first_capture_step": int(first_cap_rel) if first_cap_rel is not None else int(max_steps),
        "first_wing_entered": int(world.first_wing_entered),
        "order_lock_state": str(world.order_lock_state),
        "terminal_regime": int(world.current_regime),
        "think_ticks": int(world.think_ticks) - start_think,
        "act_ticks": int(world.act_ticks) - start_act,
        "path_length": round(float(world.path_length_total) - start_path, 5),
        "obs_checks_passed": int(obs_checks_passed),
        "cons_checks_passed": int(cons_checks_passed),
        "obs_all_ok": bool(steps_run > 0 and obs_checks_passed == steps_run and cons_checks_passed == steps_run),
        "wall_crossings": int(world.wall_crossings_count) - start_cross,
        "ticks_verified_zero_crossings": int(world.ticks_verified_zero_crossings) - start_ver_ticks,
        "legs_verified_zero_crossings": int(world.legs_verified_zero_crossings) - start_ver_legs,
    }


def _collect_org_stats(org: GeneralizedSequentialMind) -> dict[str, Any]:
    w_asym = float(np.linalg.norm(org.W_seq - np.conj(np.swapaxes(org.W_seq, 1, 2))))
    return {
        "lyapunov_violations": int(org.lyapunov_violations),
        "lyapunov_substeps_checked": int(org.lyapunov_substeps_checked),
        "product_graph_substeps": int(org.product_graph_substeps),
        "n_carved": int(org.n_carved),
        "floors_carved_count": int(org.floors_carved_count),
        "portals_learned_count": int(org.portals_learned_count),
        "max_ep_relax_res": float(org.max_ep_relax_res),
        "ep_unconverged_count": int(org.ep_unconverged_count),
        "max_ep_kappa": float(org.max_ep_kappa),
        "max_hermiticity_err": float(org.max_hermiticity_err),
        "ep_updates_count": int(org.ep_updates_count),
        "surprise_gate_openings": int(org.surprise_gate_openings),
        "w_seq_updates_count": int(org.w_seq_updates_count),
        "w_seq_floor0_updates": int(org.w_seq_floor_updates[0]),
        "w_seq_floor0_fro": round(float(np.linalg.norm(org.W_seq[0])), 6),
        "w_seq_asymmetry_fro": round(w_asym, 5),
        "local_wseq_depressions": int(org.local_wseq_depressions),
        "max_capital_sq_observed": round(float(org.max_capital_sq_observed), 6),
        "min_chiral_current": round(float(org.min_chiral_current if org.chiral_ticks_measured > 0 else 0.0), 6),
        "bond_cut_l1": round(float(org.total_bond_cut_l1), 4),
        "bond_grow_l1": round(float(org.total_bond_grow_l1), 4),
    }


def _merge_org_stats(stats_list: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "lyapunov_violations": sum(int(s["lyapunov_violations"]) for s in stats_list),
        "lyapunov_substeps_checked": sum(int(s["lyapunov_substeps_checked"]) for s in stats_list),
        "product_graph_substeps": sum(int(s["product_graph_substeps"]) for s in stats_list),
        "n_carved": max(int(s["n_carved"]) for s in stats_list),
        "floors_carved_count": sum(int(s["floors_carved_count"]) for s in stats_list),
        "portals_learned_count": sum(int(s["portals_learned_count"]) for s in stats_list),
        "max_ep_relax_res": max(float(s["max_ep_relax_res"]) for s in stats_list),
        "ep_unconverged_count": sum(int(s["ep_unconverged_count"]) for s in stats_list),
        "max_ep_kappa": max(float(s["max_ep_kappa"]) for s in stats_list),
        "max_hermiticity_err": max(float(s["max_hermiticity_err"]) for s in stats_list),
        "ep_updates_count": sum(int(s["ep_updates_count"]) for s in stats_list),
        "surprise_gate_openings": sum(int(s["surprise_gate_openings"]) for s in stats_list),
        "w_seq_updates_count": sum(int(s["w_seq_updates_count"]) for s in stats_list),
        "w_seq_floor0_updates": sum(int(s["w_seq_floor0_updates"]) for s in stats_list),
        "w_seq_floor0_fro": max(float(s["w_seq_floor0_fro"]) for s in stats_list),
        "w_seq_asymmetry_fro": max(float(s["w_seq_asymmetry_fro"]) for s in stats_list),
        "local_wseq_depressions": sum(int(s["local_wseq_depressions"]) for s in stats_list),
        "max_capital_sq_observed": max(float(s["max_capital_sq_observed"]) for s in stats_list),
        "min_chiral_current": min(float(s["min_chiral_current"]) for s in stats_list),
        "bond_cut_l1": round(sum(float(s["bond_cut_l1"]) for s in stats_list), 4),
        "bond_grow_l1": round(sum(float(s["bond_grow_l1"]) for s in stats_list), 4),
    }


def _life_goal_score(rec: dict[str, Any], max_steps: int) -> float:
    if int(rec["goal_captures"]) <= 0:
        return 0.0
    sp = 0.65 * float(max(0, max_steps - int(rec["first_capture_step"]))) / float(max(1, max_steps))
    return 1.60 * float(rec["goal_captures"]) + sp


# ---------------------------------------------------------------------------
# SQ1: B=4 Symmetric Starfish-Hub Causal Subgoal Discovery (`Wave 10 Thm 8`)
# ---------------------------------------------------------------------------
def eval_sq1_starfish4(seed: int, base_cfg: D423Config) -> dict[str, Any]:
    w_cfg = D423WorldConfig(
        preset="starfish4_causal_hub",
        initial_viability=1.60,
        act_thrust_cost=0.0038,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=0.0038,
        sigma_gyro=0.009,
    )
    w_seed = seed * 1000 + 101
    org_seed = seed * 1000 + 102
    life1_steps = 640
    eval_steps = 115

    def _run_arm(arm_name: str, *, portal_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.portal_coupling_mode = portal_mode
        world = SequentialReasoningWorld(w_seed, w_cfg)
        _require(21 <= world.initial_interior_wall_count <= 25,
                 f"SQ1 wall count out of range: {world.initial_interior_wall_count}")
        org = GeneralizedSequentialMind(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        r1 = _run_ticks(org, world, life1_steps, stop_on_goal=True, verify_every_tick=True)
        r1["life"] = 1
        lives.append(r1)

        world.cfg.starvation_enabled = True
        eval_score_sum = 0.0
        eval_goals_sum = 0
        eval_first_wing_hits = 0
        for life_idx in range(2, 5):
            world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, eval_steps)
            rl["life"] = life_idx
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            eval_score_sum += sc
            eval_goals_sum += int(rl["goal_captures"])
            if int(rl["first_wing_entered"]) == int(world.true_causal_wing):
                eval_first_wing_hits += 1

        _require(world.trigger_direct_reward_total == 0.0, f"SQ1 trigger non-zero reward: {world.trigger_direct_reward_total}")
        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls_locked": int(world.initial_interior_wall_count),
            "true_causal_wing": int(world.true_causal_wing),
            "trigger_direct_reward_total": float(world.trigger_direct_reward_total),
            "life1_goal": int(r1["goal_captures"]),
            "lives24_score": round(eval_score_sum, 6),
            "lives24_goals": int(eval_goals_sum),
            "first_wing_hits": int(eval_first_wing_hits),
            "first_wing_acc": round(float(eval_first_wing_hits) / 3.0, 6),
            "steps_run": sum(int(r["steps_run"]) for r in lives),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in lives),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in lives),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
            "think_ticks": sum(int(r["think_ticks"]) for r in lives),
            "act_ticks": sum(int(r["act_ticks"]) for r in lives),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_CoupledProduct", portal_mode="full"),
        "myopic": _run_arm("Myopic_NoPortal", portal_mode="none"),
    }


# ---------------------------------------------------------------------------
# SQ2: True 2-Step / 3-Floor Deep Sequential Chain (`Wave 10 Thm 6 K=2`)
# ---------------------------------------------------------------------------
def eval_sq2_deep3floor(seed: int, base_cfg: D423Config) -> dict[str, Any]:
    w_cfg = D423WorldConfig(
        preset="deep3floor_chain_maze",
        initial_viability=1.70,
        act_thrust_cost=0.0036,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=0.0036,
        sigma_gyro=0.009,
    )
    w_seed = seed * 1000 + 201
    org_seed = seed * 1000 + 202
    life1_steps = 760
    eval_steps = 125

    def _run_arm(arm_name: str, *, portal_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.portal_coupling_mode = portal_mode
        world = SequentialReasoningWorld(w_seed, w_cfg)
        _require(21 <= world.initial_interior_wall_count <= 25,
                 f"SQ2 wall count out of range: {world.initial_interior_wall_count}")
        org = GeneralizedSequentialMind(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        r1 = _run_ticks(org, world, life1_steps, stop_on_goal=True, verify_every_tick=True)
        r1["life"] = 1
        lives.append(r1)

        world.cfg.starvation_enabled = True
        eval_score_sum = 0.0
        eval_goals_sum = 0
        eval_first_wing_hits = 0
        for life_idx in range(2, 5):
            world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, eval_steps)
            rl["life"] = life_idx
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            eval_score_sum += sc
            eval_goals_sum += int(rl["goal_captures"])
            if int(rl["first_wing_entered"]) == int(world.true_causal_wing):
                eval_first_wing_hits += 1

        _require(world.trigger_direct_reward_total == 0.0, f"SQ2 trigger non-zero reward: {world.trigger_direct_reward_total}")
        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls_locked": int(world.initial_interior_wall_count),
            "true_causal_wing": int(world.true_causal_wing),
            "trigger_direct_reward_total": float(world.trigger_direct_reward_total),
            "life1_goal": int(r1["goal_captures"]),
            "lives24_score": round(eval_score_sum, 6),
            "lives24_goals": int(eval_goals_sum),
            "first_wing_hits": int(eval_first_wing_hits),
            "steps_run": sum(int(r["steps_run"]) for r in lives),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in lives),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in lives),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
            "think_ticks": sum(int(r["think_ticks"]) for r in lives),
            "act_ticks": sum(int(r["act_ticks"]) for r in lives),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_CoupledProduct", portal_mode="full"),
        "depth1": _run_arm("Truncated_Depth1_Only", portal_mode="depth1_only"),
        "myopic": _run_arm("Myopic_NoPortal", portal_mode="none"),
    }


# ---------------------------------------------------------------------------
# SQ3: Hazard Chasm Neutralization + Relocation Self-Healing (`Wave 10 Thm 4 vs 7`)
# ---------------------------------------------------------------------------
def eval_sq3_bridge_relocation(seed: int, base_cfg: D423Config) -> dict[str, Any]:
    w_cfg = D423WorldConfig(
        preset="chasm_bridge_relocation",
        initial_viability=1.60,
        act_thrust_cost=0.0038,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=0.0038,
        sigma_gyro=0.009,
    )
    w_seed = seed * 1000 + 301
    org_seed = seed * 1000 + 302
    life1_steps = 520
    life2_reloc_disc_steps = 480
    eval_steps = 30

    def _run_arm(arm_name: str, *, portal_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.portal_coupling_mode = portal_mode
        world = SequentialReasoningWorld(w_seed, w_cfg)
        _require(21 <= world.initial_interior_wall_count <= 25,
                 f"SQ3 wall count out of range: {world.initial_interior_wall_count}")
        org = GeneralizedSequentialMind(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        # Phase 1 (Life 1): Discover Open Lobby (nutrient), Stabilizer (0->1), & Distal Vault Goal!
        r1 = _run_ticks(org, world, life1_steps, stop_on_goal=True, verify_every_tick=True)
        r1["life"] = 1
        lives.append(r1)

        # Phase 2: Secretly relocate Reward from Distal Vault to Open Lobby reachable on Floor 0!
        moved = world.relocate_goal_to_open_lobby()
        _require(moved, "SQ3 secret relocation failed")

        # Life 2: Post-relocation surprise discovery (empty vault -> erase stale vault -> capture open goal)
        world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
        org.begin_new_life(clear_fatigue=True)
        r2 = _run_ticks(org, world, life2_reloc_disc_steps, stop_on_goal=True, verify_every_tick=True)
        r2["life"] = 2
        lives.append(r2)

        # Lives 3..5: Tight post-relocation evaluation (direct Open Lobby vs wasted Stabilizer detour!)
        world.cfg.starvation_enabled = True
        eval_score_sum = 0.0
        eval_goals_sum = 0
        wasted_detours = 0
        for life_idx in range(3, 6):
            world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, eval_steps)
            rl["life"] = life_idx
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            eval_score_sum += sc
            eval_goals_sum += int(rl["goal_captures"])
            wasted_detours += int(rl["trigger_activations"])

        _require(world.trigger_direct_reward_total == 0.0, f"SQ3 stabilizer non-zero reward: {world.trigger_direct_reward_total}")
        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls_locked": int(world.initial_interior_wall_count),
            "trigger_direct_reward_total": float(world.trigger_direct_reward_total),
            "life1_goal": int(r1["goal_captures"]),
            "life2_reloc_disc_goal": int(r2["goal_captures"]),
            "post_reloc_score": round(eval_score_sum, 6),
            "post_reloc_goals": int(eval_goals_sum),
            "post_reloc_wasted_triggers": int(wasted_detours),
            "steps_run": sum(int(r["steps_run"]) for r in lives),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in lives),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in lives),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
            "think_ticks": sum(int(r["think_ticks"]) for r in lives),
            "act_ticks": sum(int(r["act_ticks"]) for r in lives),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_CoupledProduct", portal_mode="full"),
        "decoupled": _run_arm("Decoupled_MaxPeak_D422Style", portal_mode="decoupled_maxpeak"),
    }


# ---------------------------------------------------------------------------
# SQ4: Long-Corridor Directed W_seq vs Symmetrized W+W^dag (`Wave 10 Thms 2 & 3`)
# ---------------------------------------------------------------------------
def eval_sq4_long_corridor_wseq(seed: int, base_cfg: D423Config) -> dict[str, Any]:
    w_cfg = D423WorldConfig(
        preset="serpentine_6x6_corridor",
        initial_viability=1.80,
        act_thrust_cost=0.0035,
        starvation_enabled=False,
        permute_banks=True,
        # Elevated in-trial odometry drift per SQ4 spec!
        sigma_odom=0.0075,
        sigma_gyro=0.018,
    )
    w_seed = seed * 1000 + 401
    org_seed = seed * 1000 + 402
    life1_steps = 1100
    eval_steps = 148

    def _run_arm(arm_name: str, *, w_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.w_seq_mode = w_mode
        # High screening attenuation kappa/D per Wave 10 Theorem 2!
        cfg.wave_kappa0 = 0.42
        world = SequentialReasoningWorld(w_seed, w_cfg)
        _require(world.initial_interior_wall_count == 25,
                 f"SQ4 6x6 serpentine must have 25 interior walls, got {world.initial_interior_wall_count}")
        org = GeneralizedSequentialMind(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        r1 = _run_ticks(org, world, life1_steps, stop_on_goal=True, verify_every_tick=True)
        r1["life"] = 1
        lives.append(r1)

        world.cfg.starvation_enabled = True
        eval_score_sum = 0.0
        eval_goals_sum = 0
        for life_idx in range(2, 5):
            world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, eval_steps)
            rl["life"] = life_idx
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            eval_score_sum += sc
            eval_goals_sum += int(rl["goal_captures"])

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls": int(world.initial_interior_wall_count),
            "life1_goal": int(r1["goal_captures"]),
            "lives24_score": round(eval_score_sum, 6),
            "lives24_goals": int(eval_goals_sum),
            "steps_run": sum(int(r["steps_run"]) for r in lives),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in lives),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in lives),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
            "think_ticks": sum(int(r["think_ticks"]) for r in lives),
            "act_ticks": sum(int(r["act_ticks"]) for r in lives),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_DirectedWSeq", w_mode="directed_partitioned"),
        "symmetrized": _run_arm("Symmetrized_WSeq", w_mode="symmetrized"),
        "no_wseq": _run_arm("NoWSeq", w_mode="off"),
    }


# ---------------------------------------------------------------------------
# SQ5: Cross-Regime Credit Assignment (`Partitioned` vs `TerminalFlushOnly`, Wave 10 Thm 1)
# ---------------------------------------------------------------------------
def eval_sq5_cross_regime_credit(seed: int, base_cfg: D423Config) -> dict[str, Any]:
    w_cfg = D423WorldConfig(
        preset="long_corridor_2stage",
        initial_viability=1.80,
        act_thrust_cost=0.0035,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=0.0060,
        sigma_gyro=0.015,
    )
    w_seed = seed * 1000 + 501
    org_seed = seed * 1000 + 502
    life1_steps = 860
    eval_steps = 175

    def _run_arm(arm_name: str, *, w_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.portal_coupling_mode = "full"  # IDENTICAL coupled product-graph across both arms!
        cfg.w_seq_mode = w_mode
        # Elevated screening attenuation kappa/D so Floor-0 W_seq repeater is load-bearing!
        cfg.wave_kappa0 = 0.42
        world = SequentialReasoningWorld(w_seed, w_cfg)
        _require(world.initial_interior_wall_count == 25,
                 f"SQ5 locked maze must have 25 interior walls, got {world.initial_interior_wall_count}")
        org = GeneralizedSequentialMind(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        r1 = _run_ticks(org, world, life1_steps, stop_on_goal=True, verify_every_tick=True)
        r1["life"] = 1
        lives.append(r1)

        world.cfg.starvation_enabled = True
        eval_score_sum = 0.0
        eval_goals_sum = 0
        for life_idx in range(2, 5):
            world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, eval_steps)
            rl["life"] = life_idx
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            eval_score_sum += sc
            eval_goals_sum += int(rl["goal_captures"])

        _require(world.trigger_direct_reward_total == 0.0, f"SQ5 trigger non-zero reward: {world.trigger_direct_reward_total}")
        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls_locked": int(world.initial_interior_wall_count),
            "trigger_direct_reward_total": float(world.trigger_direct_reward_total),
            "life1_goal": int(r1["goal_captures"]),
            "lives24_score": round(eval_score_sum, 6),
            "lives24_goals": int(eval_goals_sum),
            "floor0_wseq_fro": float(st["w_seq_floor0_fro"]),
            "steps_run": sum(int(r["steps_run"]) for r in lives),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in lives),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in lives),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
            "think_ticks": sum(int(r["think_ticks"]) for r in lives),
            "act_ticks": sum(int(r["act_ticks"]) for r in lives),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_Partitioned", w_mode="directed_partitioned"),
        "terminal": _run_arm("TerminalFlushOnly_D422Bug", w_mode="terminal_only"),
    }


# ---------------------------------------------------------------------------
# SQ6: Generalized Order-Dependent Combination Lock (`alpha -> beta != beta -> alpha`)
#      + Full R3 Zero-Pickle Multi-Floor Byte Kill-and-Restart (`S7`)!
# ---------------------------------------------------------------------------
def eval_sq6_order_lock(seed: int, base_cfg: D423Config) -> dict[str, Any]:
    w_cfg = D423WorldConfig(
        preset="order_lock_arena",
        initial_viability=1.70,
        act_thrust_cost=0.0036,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=0.0038,
        sigma_gyro=0.009,
    )
    w_seed = seed * 1000 + 601
    org_seed = seed * 1000 + 602
    disc_steps = 440
    eval_steps = 155

    def _run_arm(arm_name: str, *, portal_mode: str, max_floors: int, do_byte_restart: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.portal_coupling_mode = portal_mode
        cfg.max_floors_allowed = int(max_floors)
        world = SequentialReasoningWorld(w_seed, w_cfg)
        _require(18 <= world.initial_interior_wall_count <= 25,
                 f"SQ6 wall count out of range: {world.initial_interior_wall_count}")
        org = GeneralizedSequentialMind(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        org_parts: list[dict[str, Any]] = []

        # Discovery Phase (Life 1a + Life 1b): allows carving dead-end Regime 3 if wrong pad hit first,
        # then discovering winning sequence 0 -> 1 -> 2 -> Vault Goal on Life 1b!
        r1a = _run_ticks(org, world, disc_steps, stop_on_goal=True, verify_every_tick=True)
        r1a["life"] = "1a"
        lives.append(r1a)

        world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
        org.begin_new_life(clear_fatigue=True)
        r1b = _run_ticks(org, world, disc_steps, stop_on_goal=True, verify_every_tick=True)
        r1b["life"] = "1b"
        lives.append(r1b)

        # True R3 Zero-Pickle Multi-Floor Byte Kill-and-Restart (`S7_R3_MultiFloor_ByteRoundtripExact`)!
        byte_rt_err = 0.0
        byte_payload_len = 0
        if do_byte_restart:
            org_parts.append(_collect_org_stats(org))
            blob = org.serialize_to_bytes()
            byte_payload_len = len(blob)
            org_ref = copy.deepcopy(org)
            del org
            org = GeneralizedSequentialMind.from_bytes(blob, seed * 1000 + 609, cfg)
            byte_rt_err = org_ref.verify_byte_roundtrip_against(org)
            _require(byte_rt_err == 0.0, f"SQ6 R3 multi-floor byte round-trip error non-zero: {byte_rt_err}")
            del org_ref

        # Lives 2..4: Reset to Regime 0 under tight budget! Wrong first pad traps in dead-end Regime 3!
        world.cfg.starvation_enabled = True
        eval_score_sum = 0.0
        eval_goals_sum = 0
        correct_order_count = 0
        wrong_deadend_count = 0
        for life_idx in range(2, 5):
            world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, eval_steps)
            rl["life"] = life_idx
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            eval_score_sum += sc
            eval_goals_sum += int(rl["goal_captures"])
            if rl["order_lock_state"] == "unlocked":
                correct_order_count += 1
            elif rl["order_lock_state"] == "wrong_deadend":
                wrong_deadend_count += 1

        _require(world.trigger_direct_reward_total == 0.0, f"SQ6 pad non-zero reward: {world.trigger_direct_reward_total}")
        org_parts.append(_collect_org_stats(org))
        merged = _merge_org_stats(org_parts)
        return {
            "arm": arm_name,
            "interior_walls_locked": int(world.initial_interior_wall_count),
            "secret_order": int(world.secret_order),
            "trigger_direct_reward_total": float(world.trigger_direct_reward_total),
            "byte_restart_payload_bytes": int(byte_payload_len),
            "byte_roundtrip_err": float(byte_rt_err),
            "disc_goals": int(r1a["goal_captures"]) + int(r1b["goal_captures"]),
            "lives24_score": round(eval_score_sum, 6),
            "lives24_goals": int(eval_goals_sum),
            "correct_order_count": int(correct_order_count),
            "wrong_deadend_count": int(wrong_deadend_count),
            "correct_order_rate": round(float(correct_order_count) / 3.0, 6),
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
        "intact": _run_arm("Intact_CoupledProduct", portal_mode="full", max_floors=MAX_FLOORS, do_byte_restart=True),
        "order_blind": _run_arm("OrderBlind_SingleFloor", portal_mode="none", max_floors=1, do_byte_restart=False),
    }


# ---------------------------------------------------------------------------
# Full Single-Seed Evaluation
# ---------------------------------------------------------------------------
def evaluate_single_seed(seed: int, base_cfg: D423Config, *, run_unit_checks: bool = False) -> dict[str, Any]:
    sq1 = eval_sq1_starfish4(seed, base_cfg)
    sq2 = eval_sq2_deep3floor(seed, base_cfg)
    sq3 = eval_sq3_bridge_relocation(seed, base_cfg)
    sq4 = eval_sq4_long_corridor_wseq(seed, base_cfg)
    sq5 = eval_sq5_cross_regime_credit(seed, base_cfg)
    sq6 = eval_sq6_order_lock(seed, base_cfg)

    arm_recs = [
        sq1["intact"], sq1["myopic"],
        sq2["intact"], sq2["depth1"], sq2["myopic"],
        sq3["intact"], sq3["decoupled"],
        sq4["intact"], sq4["symmetrized"], sq4["no_wseq"],
        sq5["intact"], sq5["terminal"],
        sq6["intact"], sq6["order_blind"],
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
    prod_sub = sum(int(a["product_graph_substeps"]) for a in arm_recs)
    max_ep_res = max(float(a["max_ep_relax_res"]) for a in arm_recs)
    ep_unconv_total = sum(int(a["ep_unconverged_count"]) for a in arm_recs)
    max_ep_k = max(float(a["max_ep_kappa"]) for a in arm_recs)
    max_herm = max(float(a["max_hermiticity_err"]) for a in arm_recs)
    max_cap_sq = max(float(a["max_capital_sq_observed"]) for a in arm_recs)
    wall_cross_total = sum(int(a["wall_crossings"]) for a in arm_recs)
    ticks_ver_total = sum(int(a["ticks_verified_zero_crossings"]) for a in arm_recs)
    legs_ver_total = sum(int(a["legs_verified_zero_crossings"]) for a in arm_recs)
    trig_rew_max = max(
        abs(float(a.get("trigger_direct_reward_total", 0.0))) for a in arm_recs
    )

    intact_arms = [
        sq1["intact"], sq2["intact"], sq3["intact"], sq4["intact"], sq5["intact"], sq6["intact"],
    ]
    intact_think_total = sum(int(a["think_ticks"]) for a in intact_arms)
    intact_act_total = sum(int(a["act_ticks"]) for a in intact_arms)
    intact_min_chiral = min(float(a["min_chiral_current"]) for a in intact_arms)

    contrasts = {
        "SQ1_Starfish4Wing_CoupledProduct_vs_Myopic": round(
            float(sq1["intact"]["lives24_score"]) - float(sq1["myopic"]["lives24_score"]), 6
        ),
        "SQ2_Deep3FloorChain_Coupled_vs_Depth1Truncated": round(
            float(sq2["intact"]["lives24_score"]) - float(sq2["depth1"]["lives24_score"]), 6
        ),
        "SQ3_BridgeRelocationSelfHeal_Coupled_vs_DecoupledMaxPeak": round(
            float(sq3["intact"]["post_reloc_score"]) - float(sq3["decoupled"]["post_reloc_score"]), 6
        ),
        "SQ4_LongCorridor_DirectedWSeq_vs_SymmetrizedWSeq": round(
            float(sq4["intact"]["lives24_score"]) - float(sq4["symmetrized"]["lives24_score"]), 6
        ),
        "SQ5_CrossRegimeCredit_Partitioned_vs_TerminalFlush": round(
            float(sq5["intact"]["lives24_score"]) - float(sq5["terminal"]["lives24_score"]), 6
        ),
        "SQ6_OrderLock_CoupledProduct_vs_OrderBlindSingleFloor": round(
            float(sq6["intact"]["lives24_score"]) - float(sq6["order_blind"]["lives24_score"]), 6
        ),
    }

    secondary_contrasts = {
        "S1_SQ1_FirstWingHubAccuracy": round(
            float(sq1["intact"]["first_wing_acc"]) - float(sq1["myopic"]["first_wing_acc"]), 6
        ),
        "S2_SQ2_Deep3Floor_vs_Myopic": round(
            float(sq2["intact"]["lives24_score"]) - float(sq2["myopic"]["lives24_score"]), 6
        ),
        "S3_SQ3_WastedTriggerDetours_Decoupled_minus_Coupled": round(
            float(sq3["decoupled"]["post_reloc_wasted_triggers"]) - float(sq3["intact"]["post_reloc_wasted_triggers"]), 6
        ),
        "S4_SQ4_DirectedWSeq_vs_NoWSeq": round(
            float(sq4["intact"]["lives24_score"]) - float(sq4["no_wseq"]["lives24_score"]), 6
        ),
        "S5_SQ5_Floor0_WSeqNorm_Partitioned_vs_Terminal": round(
            float(sq5["intact"]["floor0_wseq_fro"]) - float(sq5["terminal"]["floor0_wseq_fro"]), 6
        ),
        "S6_SQ6_CorrectOrderRate": round(
            float(sq6["intact"]["correct_order_rate"]) - float(sq6["order_blind"]["correct_order_rate"]), 6
        ),
    }

    runtime_activations = {
        "intact_floors_carved_total": sum(int(a["floors_carved_count"]) for a in intact_arms),
        "intact_portals_learned_total": sum(int(a["portals_learned_count"]) for a in intact_arms),
        "intact_product_graph_substeps": sum(int(a["product_graph_substeps"]) for a in intact_arms),
        "sq2_intact_n_carved": int(sq2["intact"]["n_carved"]),
        "sq3_intact_surprise_openings": int(sq3["intact"]["surprise_gate_openings"]),
        "sq3_intact_local_wseq_depressions": int(sq3["intact"]["local_wseq_depressions"]),
        "sq4_intact_wseq_updates": int(sq4["intact"]["w_seq_updates_count"]),
        "sq5_intact_wseq_floor0_updates": int(sq5["intact"]["w_seq_floor0_updates"]),
        "sq5_terminal_wseq_floor0_fro": float(sq5["terminal"]["floor0_wseq_fro"]),
        "sq6_intact_n_carved": int(sq6["intact"]["n_carved"]),
        "sq6_r3_byte_roundtrip_err": float(sq6["intact"]["byte_roundtrip_err"]),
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
        "product_graph_substeps_total": int(prod_sub),
        "max_ep_relax_res": float(f"{max_ep_res:.3e}"),
        "ep_unconverged_count": int(ep_unconv_total),
        "max_ep_kappa": round(float(max_ep_k), 5),
        "max_hermiticity_err": float(f"{max_herm:.3e}"),
        "max_capital_sq_observed": round(float(max_cap_sq), 6),
        "intact_think_ticks": int(intact_think_total),
        "intact_act_ticks": int(intact_act_total),
        "think_and_act_both_active": bool(intact_think_total > 0 and intact_act_total > 0),
        "intact_min_chiral_current": round(float(intact_min_chiral), 6),
        "trigger_direct_reward_total": float(trig_rew_max),
        "s7_r3_multifloor_byte_roundtrip_err": float(sq6["intact"]["byte_roundtrip_err"]),
        "runtime_activations": runtime_activations,
    }

    return {
        "seed": int(seed),
        "invariants": invariants,
        "bessel_check": verify_bessel_accuracy() if run_unit_checks else None,
        "ep_gradcheck": run_ep_gradcheck(seed) if run_unit_checks else None,
        "pillar_invariants": verify_all_pillar_invariants() if run_unit_checks else None,
        "SQ1": sq1,
        "SQ2": sq2,
        "SQ3": sq3,
        "SQ4": sq4,
        "SQ5": sq5,
        "SQ6": sq6,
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
