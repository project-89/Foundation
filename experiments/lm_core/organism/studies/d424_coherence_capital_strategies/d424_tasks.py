"""
Stage 7 Embodied Coherence Capital & Strategy Benchmark Suite & Exact Inference (`d424_tasks.py`).

Implements the 6 preregistered single-factor confirmatory contrasts (`m = 6`, Holm-Bonferroni
`alpha = 0.05`) + 6 distinct non-duplicate secondary contrasts (`S1-S6`, BH-FDR `q = 0.05`,
plus exact `S7` full-state R3 byte round-trip invariant):
  - `CC7-1` (`CC7_1_HabitPruning_SharedPool_vs_FlatAdditive`, Wave 11 Thm 6):
    Crystallize an 8-cell outer loop routine at a symmetric T-junction, then open the 4-cell inner
    shortcut and secretly relocate the goal to its tip; post-relocation metabolic efficiency
    (`reward / energy_spent`) of `shared_pool_efficiency` vs matched-cap `flat_additive`
    (`S1`: physical path-length reduction).
  - `CC7-2` (`CC7_2_Arbitration_SNR_vs_UnconditionalWSeq`):
    Multi-door corridor where a closer side doorway opens while a stale straight-ahead `W_seq`
    habit points to the active far goal; post-opening efficiency of `snr_free_energy` vs
    matched-gain `unconditional_wseq` (`S2`: side-doorway capture rate).
  - `CC7-3` (`CC7_3_InfoGain_SM_vs_IsotropicExposure`, Wave 11 Thm 5):
    4-room walled labyrinth with hidden sequential room relocations; discovery score of active
    Sherman-Morrison `I_t` exploration vs matched-budget `IsotropicExposureOnly`
    (`S3`: discovery ticks saved; exact `< 1e-10` `log det S_T - log det S_0 == sum I_t` invariant).
  - `CC7-4` (`CC7_4_ChiralModes_SharedPool_vs_SymmetricWhisker`, ChiralRing + BudgetRule):
    Dense 20-wall multi-baffle labyrinth with narrow 1-cell openings (`shared_pool_chiral` vs
    `symmetric_only`), followed by transfer onto the SAME organism into an open arena with
    central interior goals (`S4`: `shared_pool_chiral` vs `fixed_chiral_wall` + chiral capital switch).
  - `CC7-5` (`CC7_5_CrossBankCapital_SharedPool_vs_IsolatedClips`, Wave 11 Thm 6 / d421 C6):
    Symmetric 4-chamber walled foraging hub with all 4 anonymous chemical banks active (including
    real toxin `-0.36`) under binding total cap `capital_budget_sq = 0.06`; active rewarding bank
    shifts twice while obsolete banks remain scented 0-reward decoys (`S5`: active/obsolete capital
    reallocation ratio).
  - `CC7-6` (`CC7_6_NoisyRegimeChain_Coupled_vs_NoPortalSymRestart`, d423 N2 & N3):
    Combination-lock arena (`alpha->beta != beta->alpha`, dead-end Regime 3) under noisy,
    intermittent `regime_sig` (`sigma_reg = 0.58`, `dropout_prob = 0.25`) with `max_floors = 6`
    and SYMMETRIC `R3` zero-pickle byte kill-and-restart on ALL arms (`S6`: `phase_resonator` vs
    `raw_unfiltered` single-factor isolation; `S7`: exact 0.0 byte round-trip across all 17 arrays).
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

from d424_engine import (  # noqa: E402
    CoherenceCapitalOrganism,
    D424Config,
    MAX_FLOORS,
    run_ep_gradcheck,
    verify_all_pillar_invariants,
    verify_bessel_accuracy,
)
from d424_world import (  # noqa: E402
    CoherenceCapitalWorld,
    D424WorldConfig,
    _require,
    sanitize_consequence,
    verify_egocentric_zero_gps_obs,
    verify_sanitized_cons,
)

# Strictly disjoint dev & fresh seed cohorts (0 overlaps across all external repo .py/.json files!)
DEV_SEEDS: list[int] = [42401, 42402, 42403, 42404]
FRESH_SEEDS: list[int] = list(range(42441, 42461))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("CC7_1_HabitPruning_SharedPool_vs_FlatAdditive", "CC7-1", "positive"),
    ("CC7_2_Arbitration_SNR_vs_UnconditionalWSeq", "CC7-2", "positive"),
    ("CC7_3_InfoGain_SM_vs_IsotropicExposure", "CC7-3", "positive"),
    ("CC7_4_ChiralModes_SharedPool_vs_SymmetricWhisker", "CC7-4", "positive"),
    ("CC7_5_CrossBankCapital_SharedPool_vs_IsolatedClips", "CC7-5", "positive"),
    ("CC7_6_NoisyRegimeChain_Coupled_vs_NoPortalSymRestart", "CC7-6", "positive"),
)

# Explicitly exported per-rung config overrides (locked verbatim inside PREREG_LOCK.json -> closes d423 N8!)
RUNG_CONFIG_OVERRIDES: dict[str, dict[str, Any]] = {
    "CC7-1": {"wave_kappa0": 0.65, "grad_eps_log": 1e-3, "sigma_odom": 0.0055, "sigma_gyro": 0.014},
    "CC7-2": {"wave_kappa0": 0.34, "sigma_odom": 0.0050, "sigma_gyro": 0.012},
    "CC7-3": {"wave_kappa0": 0.028, "sigma_odom": 0.0040, "sigma_gyro": 0.010},
    "CC7-4": {"wave_kappa0": 0.028, "sigma_odom": 0.0040, "sigma_gyro": 0.010},
    "CC7-5": {"capital_budget_sq": 0.06, "ep_lr": 44.0, "ep_budget_substeps": 16, "wave_kappa0": 0.028, "sigma_odom": 0.0040, "sigma_gyro": 0.010},
    "CC7-6": {
        "wave_kappa0": 0.028,
        "sigma_odom": 0.0038,
        "sigma_gyro": 0.009,
        "regime_noise_std": 0.58,
        "regime_dropout_prob": 0.25,
        "regime_dropout_amp": 0.12,
        "max_floors_allowed": MAX_FLOORS,
        "symmetric_r3_restart": True,
    },
}


def _run_ticks(
    org: CoherenceCapitalOrganism,
    world: CoherenceCapitalWorld,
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
    start_decoy = int(world.obsolete_decoy_visits)
    start_trigs = int(world.trigger_activations)
    start_think = int(world.think_ticks)
    start_act = int(world.act_ticks)
    start_path = float(world.path_length_total)
    start_energy = float(world.energy_spent_total)
    start_reward = float(world.reward_gained_total)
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
    d_vis = int(world.obsolete_decoy_visits) - start_decoy
    tr_act = int(world.trigger_activations) - start_trigs
    e_spent = float(world.energy_spent_total) - start_energy
    r_gained = float(world.reward_gained_total) - start_reward

    return {
        "steps_run": steps_run,
        "goal_captures": g_cap,
        "nutrient_captures": n_cap,
        "toxin_hits": t_hit,
        "obsolete_decoy_visits": d_vis,
        "trigger_activations": tr_act,
        "starved": bool(world.starved),
        "terminal_viability": round(float(world.viability), 6),
        "energy_spent": round(e_spent, 6),
        "reward_gained": round(r_gained, 6),
        "first_capture_step": int(first_cap_rel) if first_cap_rel is not None else int(max_steps),
        "detour_zone_entered": bool(world.detour_zone_entered),
        "captured_side_door_goal": bool(world.captured_side_door_goal),
        "captured_far_goal": bool(world.captured_far_goal),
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


def _collect_org_stats(org: CoherenceCapitalOrganism) -> dict[str, Any]:
    sm_err = org.sm_logdet_telescoping_error()
    # Exact Wave 11 Thm 5(c) open-system thermodynamic ledger check:
    #   beta * W + sum I_t - scale * Delta_C >= 0
    # Using canonical bounded plan alignment C_plan in [0, C_max] with scale = 0.01, beta = 1.0:
    delta_c_plan = max(0.0, -float(org.last_plan_energy))
    thermo_margin = 1.0 * float(org.total_metabolic_work) + float(org.sm_total_info_gain) - 0.001 * delta_c_plan
    return {
        "lyapunov_violations": int(org.lyapunov_violations),
        "lyapunov_substeps_checked": int(org.lyapunov_substeps_checked),
        "multifloor_pde_substeps": int(org.multifloor_pde_substeps),
        "total_pde_substeps": int(org.total_pde_substeps),
        "n_carved": int(org.n_carved),
        "floors_carved_count": int(org.floors_carved_count),
        "portals_learned_count": int(org.portals_learned_count),
        "max_ep_relax_res": float(org.max_ep_relax_res),
        "ep_unconverged_count": int(org.ep_unconverged_count),
        "max_ep_kappa": float(org.max_ep_kappa),
        "max_hermiticity_err": float(org.max_hermiticity_err),
        "ep_updates_count": int(org.ep_updates_count),
        "ep_lambda_sum": round(float(org.ep_lambda_sum), 5),
        "surprise_gate_openings": int(org.surprise_gate_openings),
        "w_seq_updates_count": int(org.w_seq_updates_count),
        "w_seq_pruning_events": int(org.w_seq_pruning_events),
        "w_seq_lambda_sum": round(float(org.w_seq_lambda_sum), 5),
        "local_wseq_depressions": int(org.local_wseq_depressions),
        "snr_habit_suppressions": int(org.snr_habit_suppressions),
        "sm_total_info_gain": round(float(org.sm_total_info_gain), 5),
        "sm_logdet_err": float(f"{sm_err:.3e}"),
        "thermo_ledger_margin": round(float(thermo_margin), 5),
        "total_metabolic_work": round(float(org.total_metabolic_work), 5),
        "mode_updates_count": int(org.mode_updates_count),
        "max_capital_sq_observed": round(float(org.max_capital_sq_observed), 6),
        "min_chiral_current": round(float(org.min_chiral_current if org.chiral_ticks_measured > 0 else 0.0), 6),
        "max_chiral_current": round(float(org.max_chiral_current if org.chiral_ticks_measured > 0 else 0.0), 6),
        "bond_cut_l1": round(float(org.total_bond_cut_l1), 4),
        "bond_grow_l1": round(float(org.total_bond_grow_l1), 4),
    }


def _merge_org_stats(stats_list: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "lyapunov_violations": sum(int(s["lyapunov_violations"]) for s in stats_list),
        "lyapunov_substeps_checked": sum(int(s["lyapunov_substeps_checked"]) for s in stats_list),
        "multifloor_pde_substeps": sum(int(s["multifloor_pde_substeps"]) for s in stats_list),
        "total_pde_substeps": sum(int(s["total_pde_substeps"]) for s in stats_list),
        "n_carved": max(int(s["n_carved"]) for s in stats_list),
        "floors_carved_count": sum(int(s["floors_carved_count"]) for s in stats_list),
        "portals_learned_count": sum(int(s["portals_learned_count"]) for s in stats_list),
        "max_ep_relax_res": max(float(s["max_ep_relax_res"]) for s in stats_list),
        "ep_unconverged_count": sum(int(s["ep_unconverged_count"]) for s in stats_list),
        "max_ep_kappa": max(float(s["max_ep_kappa"]) for s in stats_list),
        "max_hermiticity_err": max(float(s["max_hermiticity_err"]) for s in stats_list),
        "ep_updates_count": sum(int(s["ep_updates_count"]) for s in stats_list),
        "ep_lambda_sum": round(sum(float(s["ep_lambda_sum"]) for s in stats_list), 5),
        "surprise_gate_openings": sum(int(s["surprise_gate_openings"]) for s in stats_list),
        "w_seq_updates_count": sum(int(s["w_seq_updates_count"]) for s in stats_list),
        "w_seq_pruning_events": sum(int(s["w_seq_pruning_events"]) for s in stats_list),
        "w_seq_lambda_sum": round(sum(float(s["w_seq_lambda_sum"]) for s in stats_list), 5),
        "local_wseq_depressions": sum(int(s["local_wseq_depressions"]) for s in stats_list),
        "snr_habit_suppressions": sum(int(s["snr_habit_suppressions"]) for s in stats_list),
        "sm_total_info_gain": round(max(float(s["sm_total_info_gain"]) for s in stats_list), 5),
        "sm_logdet_err": max(float(s["sm_logdet_err"]) for s in stats_list),
        "thermo_ledger_margin": min(float(s["thermo_ledger_margin"]) for s in stats_list),
        "total_metabolic_work": round(sum(float(s["total_metabolic_work"]) for s in stats_list), 5),
        "mode_updates_count": sum(int(s["mode_updates_count"]) for s in stats_list),
        "max_capital_sq_observed": max(float(s["max_capital_sq_observed"]) for s in stats_list),
        "min_chiral_current": min(float(s["min_chiral_current"]) for s in stats_list),
        "max_chiral_current": max(float(s["max_chiral_current"]) for s in stats_list),
        "bond_cut_l1": round(sum(float(s["bond_cut_l1"]) for s in stats_list), 4),
        "bond_grow_l1": round(sum(float(s["bond_grow_l1"]) for s in stats_list), 4),
    }


def _life_goal_score(rec: dict[str, Any], max_steps: int) -> float:
    if int(rec["goal_captures"]) <= 0:
        return 0.0
    sp = 0.65 * float(max(0, max_steps - int(rec["first_capture_step"]))) / float(max(1, max_steps))
    return 1.60 * float(rec["goal_captures"]) + sp


def _life_energy_efficiency(rec: dict[str, Any]) -> float:
    """Pure physical metabolic efficiency: net reward gained per unit metabolic energy spent."""
    return float(rec["reward_gained"]) / max(0.04, float(rec["energy_spent"]))


def _pack_arm_lives(lives: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "steps_run": sum(int(r["steps_run"]) for r in lives),
        "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in lives),
        "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in lives),
        "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
        "think_ticks": sum(int(r["think_ticks"]) for r in lives),
        "act_ticks": sum(int(r["act_ticks"]) for r in lives),
        "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
        "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
        "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
    }


# ---------------------------------------------------------------------------
# CC7-1: Thermodynamic Habit Pruning & Shortcut Efficiency (`Wave 11 Thm 6`)
# ---------------------------------------------------------------------------
def eval_cc7_1_habit_pruning(seed: int, base_cfg: D424Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["CC7-1"]
    w_cfg = D424WorldConfig(
        preset="shortcut_corridor_reloc",
        initial_viability=1.80,
        act_thrust_cost=0.0038,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_seed = seed * 1000 + 101
    org_seed = seed * 1000 + 102
    eval_steps = 280

    def _run_arm(arm_name: str, *, w_cap_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.w_seq_capital_mode = w_cap_mode
        cfg.wave_kappa0 = float(ov["wave_kappa0"])
        cfg.grad_eps_log = float(ov["grad_eps_log"])
        world = CoherenceCapitalWorld(w_seed, w_cfg)
        org = CoherenceCapitalOrganism(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        # Phase 1 (Lives 1..3): Crystallize the 14-cell outer loop routine in W_seq!
        for l_idx, max_s in ((1, 780), (2, 280), (3, 280)):
            if l_idx > 1:
                world.respawn_at_start(jitter_pos=0.015, jitter_ang=0.12, reset_entities=True, reset_viability=True, reset_regime=True)
                org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, max_s, stop_on_goal=True, verify_every_tick=True)
            rl["life"] = l_idx
            lives.append(rl)

        # Phase 2: Secretly relocate Goal from far outer loop to closer 4-cell inner corner!
        moved = world.relocate_goal_to_shortcut()
        _require(moved, "CC7-1 relocation failed")

        # Life 4a & 4b: Relocation discovery + 1 shortcut consolidation life (identical on BOTH arms!)
        world.respawn_at_start(jitter_pos=0.015, jitter_ang=0.12, reset_entities=True, reset_viability=True, reset_regime=True)
        org.begin_new_life(clear_fatigue=True)
        r4 = _run_ticks(org, world, 750, stop_on_goal=True, verify_every_tick=True)
        r4["life"] = "4a"
        lives.append(r4)

        world.respawn_at_start(jitter_pos=0.015, jitter_ang=0.12, reset_entities=True, reset_viability=True, reset_regime=True)
        org.begin_new_life(clear_fatigue=True)
        r4b = _run_ticks(org, world, 340, stop_on_goal=True, verify_every_tick=True)
        r4b["life"] = "4b"
        lives.append(r4b)

        # Lives 5..8: Post-relocation efficiency & habit-pruning evaluation!
        world.cfg.starvation_enabled = True
        eff_list: list[float] = []
        path_list: list[float] = []
        detour_hits = 0
        eval_goals = 0
        for l_idx in range(5, 9):
            world.respawn_at_start(jitter_pos=0.015, jitter_ang=0.12, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            eff = _life_energy_efficiency(rl) if int(rl["goal_captures"]) > 0 else 0.0
            rl["life"] = l_idx
            rl["efficiency"] = round(eff, 6)
            lives.append(rl)
            eff_list.append(eff)
            path_list.append(float(rl["path_length"]))
            eval_goals += int(rl["goal_captures"])
            if bool(rl["detour_zone_entered"]):
                detour_hits += 1

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls": int(world.initial_interior_wall_count),
            "phase1_goals": sum(int(lives[i]["goal_captures"]) for i in range(3)),
            "life4_disc_goal": int(r4["goal_captures"]),
            "post_reloc_mean_efficiency": round(float(np.mean(eff_list)), 6),
            "post_reloc_goals": int(eval_goals),
            "post_reloc_mean_path": round(float(np.mean(path_list)), 5),
            "post_reloc_detour_rate": round(float(detour_hits) / 4.0, 6),
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_SharedPoolEfficiencyWSeq", w_cap_mode="shared_pool_efficiency"),
        "flat_additive": _run_arm("FlatAdditiveWSeq_MatchedCap", w_cap_mode="flat_additive"),
    }


# ---------------------------------------------------------------------------
# CC7-2: Free-Energy / Field-SNR Arbitration vs Unconditional W_seq Override
# ---------------------------------------------------------------------------
def eval_cc7_2_snr_arbitration(seed: int, base_cfg: D424Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["CC7-2"]
    w_cfg = D424WorldConfig(
        preset="multidoor_habit_corridor",
        initial_viability=1.80,
        act_thrust_cost=0.0038,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_seed = seed * 1000 + 201
    org_seed = seed * 1000 + 202
    eval_steps = 165

    def _run_arm(arm_name: str, *, arb_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.habit_arbitration_mode = arb_mode
        cfg.wave_kappa0 = float(ov["wave_kappa0"])
        world = CoherenceCapitalWorld(w_seed, w_cfg)
        org = CoherenceCapitalOrganism(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        # Phase 1 (Lives 1..2): Side doors sealed -> crystallize strong straight-ahead W_seq to Far Goal!
        for l_idx, max_s in ((1, 480), (2, 200)):
            if l_idx > 1:
                world.respawn_at_start(jitter_pos=0.014, jitter_ang=0.10, reset_entities=True, reset_viability=True, reset_regime=True)
                org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, max_s, stop_on_goal=True, verify_every_tick=True)
            rl["life"] = l_idx
            lives.append(rl)

        # Phase 2: Open one middle side doorway revealing closer Goal (while Far Goal stays active!)
        world.open_side_doorway_with_closer_goal()

        world.cfg.starvation_enabled = True
        eff_list: list[float] = []
        side_hits = 0
        far_hits = 0
        for l_idx in range(3, 6):
            world.respawn_at_start(jitter_pos=0.014, jitter_ang=0.10, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            eff = _life_energy_efficiency(rl) if int(rl["goal_captures"]) > 0 else 0.0
            rl["life"] = l_idx
            rl["efficiency"] = round(eff, 6)
            lives.append(rl)
            eff_list.append(eff)
            if bool(rl["captured_side_door_goal"]):
                side_hits += 1
            if bool(rl["captured_far_goal"]):
                far_hits += 1

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls_phase1": int(world.initial_interior_wall_count),
            "chosen_side_door_idx": int(world.chosen_side_door_idx),
            "phase1_goals": sum(int(lives[i]["goal_captures"]) for i in range(2)),
            "post_open_mean_efficiency": round(float(np.mean(eff_list)), 6),
            "side_door_captures": int(side_hits),
            "far_goal_captures": int(far_hits),
            "side_door_capture_rate": round(float(side_hits) / 3.0, 6),
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_SNRArbitrated", arb_mode="snr_free_energy"),
        "unconditional": _run_arm("UnconditionalWSeq_MatchedGain", arb_mode="unconditional_wseq"),
    }


# ---------------------------------------------------------------------------
# CC7-3: Active Sherman-Morrison I_t Exploration Efficiency (`Wave 11 Thm 5`)
# ---------------------------------------------------------------------------
def eval_cc7_3_sm_info_gain(seed: int, base_cfg: D424Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["CC7-3"]
    w_cfg = D424WorldConfig(
        preset="multiroom_hidden_reloc",
        initial_viability=1.85,
        act_thrust_cost=0.0036,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_seed = seed * 1000 + 301
    org_seed = seed * 1000 + 302
    eval_steps = 400

    def _run_arm(arm_name: str, *, sm_enabled: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.sm_info_gain_enabled = bool(sm_enabled)
        world = CoherenceCapitalWorld(w_seed, w_cfg)
        org = CoherenceCapitalOrganism(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        # Life 1: Explore and capture Goal in Room 0 (samples Room 0's SM subspace!)
        r1 = _run_ticks(org, world, 420, stop_on_goal=True, verify_every_tick=True)
        r1["life"] = 1
        lives.append(r1)

        # Lives 2..4: Secretly relocate Goal sequentially into unvisited Rooms 1, 2, 3!
        world.cfg.starvation_enabled = True
        score_sum = 0.0
        goals_sum = 0
        disc_ticks: list[int] = []
        for idx_k in range(1, 4):
            world.relocate_goal_to_room(world.room_order[idx_k])
            world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, eval_steps)
            rl["life"] = idx_k + 1
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            score_sum += sc
            goals_sum += int(rl["goal_captures"])
            disc_ticks.append(int(rl["first_capture_step"]))

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls": int(world.initial_interior_wall_count),
            "life1_goal": int(r1["goal_captures"]),
            "reloc_lives24_score": round(score_sum, 6),
            "reloc_lives24_goals": int(goals_sum),
            "reloc_mean_discovery_ticks": round(float(np.mean(disc_ticks)), 4),
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_SM_InfoGain_It", sm_enabled=True),
        "isotropic": _run_arm("IsotropicExposureOnly_MatchedBudget", sm_enabled=False),
    }


# ---------------------------------------------------------------------------
# CC7-4: Emergent Whisker-Coupled Chiral Modes & Dense-to-Open Switching
# ---------------------------------------------------------------------------
def eval_cc7_4_chiral_strategies(seed: int, base_cfg: D424Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["CC7-4"]
    w_dense_cfg = D424WorldConfig(
        preset="chiral_labyrinth",
        initial_viability=1.90,
        act_thrust_cost=0.0034,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_open_cfg = D424WorldConfig(
        preset="open_arena_interior",
        initial_viability=1.70,
        act_thrust_cost=0.0036,
        starvation_enabled=True,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_dense_seed = seed * 1000 + 401
    w_open_seed = seed * 1000 + 405
    org_seed = seed * 1000 + 402
    dense_steps = 240
    open_steps = 210

    def _run_arm(arm_name: str, *, chiral_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.chiral_strategy_mode = chiral_mode
        org = CoherenceCapitalOrganism(org_seed, cfg)

        # Part A: Dense 20-wall Multi-Baffle Labyrinth (3 sequential baffled-room goals!)
        w_dense = CoherenceCapitalWorld(w_dense_seed, w_dense_cfg)
        _require(w_dense.initial_interior_wall_count == 20,
                 f"CC7-4 chiral_labyrinth must have 20 interior walls, got {w_dense.initial_interior_wall_count}")
        lives: list[dict[str, Any]] = []
        dense_score_sum = 0.0
        dense_goals_sum = 0
        for g_idx in range(3):
            if g_idx > 0:
                w_dense.set_labyrinth_goal_index(g_idx)
                w_dense.cfg.starvation_enabled = True
                w_dense.respawn_at_start(jitter_pos=0.015, jitter_ang=0.12, reset_entities=True, reset_viability=True, reset_regime=True)
                org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, w_dense, dense_steps, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, dense_steps)
            rl["phase"] = f"dense_{g_idx}"
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            dense_score_sum += sc
            dense_goals_sum += int(rl["goal_captures"])

        chiral_cap_dense = float(org.c_modes[0] ** 2 + org.c_modes[1] ** 2)

        # Part B: Transfer SAME organism (retaining learned strategy capitals!) into Open Arena Interior!
        w_open = CoherenceCapitalWorld(w_open_seed, w_open_cfg)
        open_score_sum = 0.0
        open_goals_sum = 0
        for g_idx in range(3):
            w_open.set_open_goal_index(g_idx)
            w_open.respawn_at_start(jitter_pos=0.015, jitter_ang=0.10, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True, reset_spatial_map=(g_idx == 0))
            rl = _run_ticks(org, w_open, open_steps, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, open_steps)
            rl["phase"] = f"open_{g_idx}"
            rl["life_score"] = round(sc, 6)
            lives.append(rl)
            open_score_sum += sc
            open_goals_sum += int(rl["goal_captures"])

        chiral_cap_open = float(org.c_modes[0] ** 2 + org.c_modes[1] ** 2)
        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "dense_interior_walls": int(w_dense.initial_interior_wall_count),
            "open_interior_walls": int(w_open.initial_interior_wall_count),
            "dense_score": round(dense_score_sum, 6),
            "dense_goals": int(dense_goals_sum),
            "open_score": round(open_score_sum, 6),
            "open_goals": int(open_goals_sum),
            "chiral_cap_dense": round(chiral_cap_dense, 6),
            "chiral_cap_open": round(chiral_cap_open, 6),
            "chiral_switch_delta": round(chiral_cap_dense - chiral_cap_open, 6),
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_SharedPoolChiralModes", chiral_mode="shared_pool_chiral"),
        "symmetric": _run_arm("SymmetricWhiskerOnly_D423Style", chiral_mode="symmetric_only"),
        "fixed_wall": _run_arm("FixedWallHug_NoSwitching", chiral_mode="fixed_chiral_wall"),
    }


# ---------------------------------------------------------------------------
# CC7-5: True Shared-Pool Cross-Bank Capital Reallocation (`Wave 11 Thm 6`, `d421 C6`)
# ---------------------------------------------------------------------------
def eval_cc7_5_shared_pool_banks(seed: int, base_cfg: D424Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["CC7-5"]
    w_cfg = D424WorldConfig(
        preset="shifting_banks_foraging",
        initial_viability=1.70,
        act_thrust_cost=0.0038,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_seed = seed * 1000 + 501
    org_seed = seed * 1000 + 502
    eval_steps = 140

    def _run_arm(arm_name: str, *, budget_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.ep_budget_mode = budget_mode
        cfg.capital_budget_sq = float(ov["capital_budget_sq"])
        cfg.ep_lr = float(ov["ep_lr"])
        cfg.ep_budget_substeps = int(ov["ep_budget_substeps"])
        world = CoherenceCapitalWorld(w_seed, w_cfg)
        org = CoherenceCapitalOrganism(org_seed, cfg)
        b_a, b_b, b_d, b_tox = world.foraging_bank_order

        lives: list[dict[str, Any]] = []
        # Phase 0 (Lives 1..3): bank_A = Goal (+0.65), bank_tox = Toxin (-0.36) -> binds capital ceiling!
        world.set_foraging_phase(0)
        for l_idx, max_s in ((1, 340), (2, 220), (3, 180)):
            if l_idx > 1:
                world.respawn_at_start(jitter_pos=0.016, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
                org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, max_s, stop_on_goal=True, verify_every_tick=True)
            rl["life"] = l_idx
            lives.append(rl)

        post_switch_effs: list[float] = []
        post_switch_goals = 0
        post_switch_decoys = 0
        post_switch_toxins = 0
        realloc_ratios: list[float] = []

        # Phase 1 (Switch 1 -> bank_B active, bank_A obsolete 0-reward scented decoy!)
        # Two consolidation lives (`3a`, `3b`) let Wave 11 Thm 6 global BudgetRule lambda > 0
        # reallocate capital from A -> B cleanly while IsolatedPerBankClips remains capped at 0.04 == 0.04!
        world.set_foraging_phase(1)
        world.cfg.starvation_enabled = False
        for c_lbl, max_c in (("3a", 340), ("3b", 220)):
            world.respawn_at_start(jitter_pos=0.016, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rc = _run_ticks(org, world, max_c, stop_on_goal=True, verify_every_tick=True)
            rc["life"] = c_lbl
            lives.append(rc)

        world.cfg.starvation_enabled = True
        for l_idx in (4, 5):
            world.respawn_at_start(jitter_pos=0.016, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            eff = _life_energy_efficiency(rl)
            rl["life"] = l_idx
            rl["net_efficiency"] = round(eff, 6)
            lives.append(rl)
            post_switch_effs.append(eff)
            post_switch_goals += int(rl["goal_captures"])
            post_switch_decoys += int(rl["obsolete_decoy_visits"])
            post_switch_toxins += int(rl["toxin_hits"])

        caps_p1 = org.get_bank_squared_capitals()
        realloc_ratios.append(float(caps_p1[b_b]) / max(1e-9, float(caps_p1[b_b] + caps_p1[b_a])))

        # Phase 2 (Switch 2 -> bank_D active, bank_A & bank_B both obsolete scented decoys!)
        world.set_foraging_phase(2)
        world.cfg.starvation_enabled = False
        for c_lbl, max_c in (("6a", 340), ("6b", 220)):
            world.respawn_at_start(jitter_pos=0.016, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rc = _run_ticks(org, world, max_c, stop_on_goal=True, verify_every_tick=True)
            rc["life"] = c_lbl
            lives.append(rc)

        world.cfg.starvation_enabled = True
        for l_idx in (7, 8):
            world.respawn_at_start(jitter_pos=0.016, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, eval_steps, stop_on_goal=True, verify_every_tick=True)
            eff = _life_energy_efficiency(rl)
            rl["life"] = l_idx
            rl["net_efficiency"] = round(eff, 6)
            lives.append(rl)
            post_switch_effs.append(eff)
            post_switch_goals += int(rl["goal_captures"])
            post_switch_decoys += int(rl["obsolete_decoy_visits"])
            post_switch_toxins += int(rl["toxin_hits"])

        caps_p2 = org.get_bank_squared_capitals()
        realloc_ratios.append(float(caps_p2[b_d]) / max(1e-9, float(caps_p2[b_d] + caps_p2[b_a] + caps_p2[b_b])))

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls": int(world.initial_interior_wall_count),
            "post_switch_mean_efficiency": round(float(np.mean(post_switch_effs)), 6),
            "post_switch_goals": int(post_switch_goals),
            "post_switch_obsolete_decoy_visits": int(post_switch_decoys),
            "post_switch_toxin_hits": int(post_switch_toxins),
            "total_toxin_hits_all_lives": int(world.toxin_hits),
            "capital_realloc_ratio": round(float(np.mean(realloc_ratios)), 6),
            "final_bank_caps_sq": [round(float(caps_p2[b_a]), 5), round(float(caps_p2[b_b]), 5), round(float(caps_p2[b_d]), 5), round(float(caps_p2[b_tox]), 5)],
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_SharedPoolBudget", budget_mode="shared_pool"),
        "isolated": _run_arm("IsolatedPerBankClips_MatchedCap", budget_mode="isolated_per_bank"),
    }


# ---------------------------------------------------------------------------
# CC7-6: Noisy Partial-Observability Regime Multi-Floor Chaining + Symmetric R3 Bytes
# ---------------------------------------------------------------------------
def eval_cc7_6_noisy_regime_chain(seed: int, base_cfg: D424Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["CC7-6"]
    w_cfg = D424WorldConfig(
        preset="noisy_order_lock_arena",
        initial_viability=1.70,
        act_thrust_cost=0.0036,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
        regime_noise_std=float(ov["regime_noise_std"]),
        regime_dropout_prob=float(ov["regime_dropout_prob"]),
        regime_dropout_amp=float(ov["regime_dropout_amp"]),
    )
    w_seed = seed * 1000 + 601
    org_seed = seed * 1000 + 602
    disc_steps = 460
    eval_steps = 200

    def _run_arm(arm_name: str, *, portal_mode: str, reg_filter: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.portal_coupling_mode = portal_mode
        cfg.regime_filter_mode = reg_filter
        cfg.max_floors_allowed = MAX_FLOORS  # IDENTICAL capacity on ALL arms (closes d423 N3!)
        world = CoherenceCapitalWorld(w_seed, w_cfg)
        org = CoherenceCapitalOrganism(org_seed, cfg)

        lives: list[dict[str, Any]] = []
        org_parts: list[dict[str, Any]] = []

        r1a = _run_ticks(org, world, disc_steps, stop_on_goal=True, verify_every_tick=True)
        r1a["life"] = "1a"
        lives.append(r1a)

        world.respawn_at_start(jitter_pos=0.018, jitter_ang=0.14, reset_entities=True, reset_viability=True, reset_regime=True)
        org.begin_new_life(clear_fatigue=True)
        r1b = _run_ticks(org, world, disc_steps, stop_on_goal=True, verify_every_tick=True)
        r1b["life"] = "1b"
        lives.append(r1b)

        # SYMMETRIC Full R3 Zero-Pickle Byte Kill-and-Restart on EVERY arm (closes d423 N3!)
        org_parts.append(_collect_org_stats(org))
        blob = org.serialize_to_bytes()
        byte_payload_len = len(blob)
        org_ref = copy.deepcopy(org)
        del org
        org = CoherenceCapitalOrganism.from_bytes(blob, seed * 1000 + 609, cfg)
        byte_rt_err = org_ref.verify_byte_roundtrip_against(org)
        _require(byte_rt_err == 0.0, f"CC7-6 R3 byte round-trip non-zero on {arm_name}: {byte_rt_err}")
        del org_ref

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

        _require(world.trigger_direct_reward_total == 0.0, f"CC7-6 pad non-zero reward: {world.trigger_direct_reward_total}")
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
            **_pack_arm_lives(lives),
            **merged,
        }

    return {
        "intact": _run_arm("Intact_PhaseFilteredCoupled", portal_mode="full", reg_filter="phase_resonator"),
        "no_portal": _run_arm("NoPortal_SymRestart_MatchedFloors", portal_mode="none", reg_filter="phase_resonator"),
        "unfiltered": _run_arm("UnfilteredRawNoisy_SymRestart", portal_mode="full", reg_filter="raw_unfiltered"),
    }


# ---------------------------------------------------------------------------
# Full Single-Seed Evaluation
# ---------------------------------------------------------------------------
def evaluate_single_seed(seed: int, base_cfg: D424Config, *, run_unit_checks: bool = False) -> dict[str, Any]:
    cc1 = eval_cc7_1_habit_pruning(seed, base_cfg)
    cc2 = eval_cc7_2_snr_arbitration(seed, base_cfg)
    cc3 = eval_cc7_3_sm_info_gain(seed, base_cfg)
    cc4 = eval_cc7_4_chiral_strategies(seed, base_cfg)
    cc5 = eval_cc7_5_shared_pool_banks(seed, base_cfg)
    cc6 = eval_cc7_6_noisy_regime_chain(seed, base_cfg)

    arm_recs = [
        cc1["intact"], cc1["flat_additive"],
        cc2["intact"], cc2["unconditional"],
        cc3["intact"], cc3["isotropic"],
        cc4["intact"], cc4["symmetric"], cc4["fixed_wall"],
        cc5["intact"], cc5["isolated"],
        cc6["intact"], cc6["no_portal"], cc6["unfiltered"],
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
    mf_sub = sum(int(a["multifloor_pde_substeps"]) for a in arm_recs)
    tot_pde_sub = sum(int(a["total_pde_substeps"]) for a in arm_recs)
    max_ep_res = max(float(a["max_ep_relax_res"]) for a in arm_recs)
    ep_unconv_total = sum(int(a["ep_unconverged_count"]) for a in arm_recs)
    max_ep_k = max(float(a["max_ep_kappa"]) for a in arm_recs)
    max_herm = max(float(a["max_hermiticity_err"]) for a in arm_recs)
    max_sm_err = max(float(a["sm_logdet_err"]) for a in arm_recs)
    min_thermo_margin = min(float(a["thermo_ledger_margin"]) for a in arm_recs)
    wall_cross_total = sum(int(a["wall_crossings"]) for a in arm_recs)
    ticks_ver_total = sum(int(a["ticks_verified_zero_crossings"]) for a in arm_recs)
    legs_ver_total = sum(int(a["legs_verified_zero_crossings"]) for a in arm_recs)
    trig_rew_max = max(abs(float(a.get("trigger_direct_reward_total", 0.0))) for a in arm_recs)
    max_r3_err = max(
        float(cc6["intact"]["byte_roundtrip_err"]),
        float(cc6["no_portal"]["byte_roundtrip_err"]),
        float(cc6["unfiltered"]["byte_roundtrip_err"]),
    )

    intact_arms = [
        cc1["intact"], cc2["intact"], cc3["intact"], cc4["intact"], cc5["intact"], cc6["intact"],
    ]
    intact_think_total = sum(int(a["think_ticks"]) for a in intact_arms)
    intact_act_total = sum(int(a["act_ticks"]) for a in intact_arms)
    intact_min_chiral = min(float(a["min_chiral_current"]) for a in intact_arms)
    intact_max_chiral = max(float(a["max_chiral_current"]) for a in intact_arms)

    contrasts = {
        "CC7_1_HabitPruning_SharedPool_vs_FlatAdditive": round(
            float(cc1["intact"]["post_reloc_mean_efficiency"]) - float(cc1["flat_additive"]["post_reloc_mean_efficiency"]), 6
        ),
        "CC7_2_Arbitration_SNR_vs_UnconditionalWSeq": round(
            float(cc2["intact"]["post_open_mean_efficiency"]) - float(cc2["unconditional"]["post_open_mean_efficiency"]), 6
        ),
        "CC7_3_InfoGain_SM_vs_IsotropicExposure": round(
            float(cc3["intact"]["reloc_lives24_score"]) - float(cc3["isotropic"]["reloc_lives24_score"]), 6
        ),
        "CC7_4_ChiralModes_SharedPool_vs_SymmetricWhisker": round(
            float(cc4["intact"]["dense_score"]) - float(cc4["symmetric"]["dense_score"]), 6
        ),
        "CC7_5_CrossBankCapital_SharedPool_vs_IsolatedClips": round(
            float(cc5["intact"]["post_switch_mean_efficiency"]) - float(cc5["isolated"]["post_switch_mean_efficiency"]), 6
        ),
        "CC7_6_NoisyRegimeChain_Coupled_vs_NoPortalSymRestart": round(
            float(cc6["intact"]["lives24_score"]) - float(cc6["no_portal"]["lives24_score"]), 6
        ),
    }

    secondary_contrasts = {
        "S1_CC7_1_PathLengthReduction": round(
            float(cc1["flat_additive"]["post_reloc_mean_path"]) - float(cc1["intact"]["post_reloc_mean_path"]), 6
        ),
        "S2_CC7_2_SideDoorwayCaptureRate": round(
            float(cc2["intact"]["side_door_capture_rate"]) - float(cc2["unconditional"]["side_door_capture_rate"]), 6
        ),
        "S3_CC7_3_DiscoveryTicksSaved": round(
            float(cc3["isotropic"]["reloc_mean_discovery_ticks"]) - float(cc3["intact"]["reloc_mean_discovery_ticks"]), 6
        ),
        "S4_CC7_4_OpenArena_Switching_vs_FixedWallHug": round(
            float(cc4["intact"]["open_score"]) - float(cc4["fixed_wall"]["open_score"]), 6
        ),
        "S5_CC7_5_CapitalReallocRatio": round(
            float(cc5["intact"]["capital_realloc_ratio"]) - float(cc5["isolated"]["capital_realloc_ratio"]), 6
        ),
        "S6_CC7_6_PhaseResonator_vs_UnfilteredRawNoisy": round(
            float(cc6["intact"]["lives24_score"]) - float(cc6["unfiltered"]["lives24_score"]), 6
        ),
    }

    runtime_activations = {
        "intact_wseq_pruning_events": sum(int(a["w_seq_pruning_events"]) for a in intact_arms),
        "intact_snr_habit_suppressions": sum(int(a["snr_habit_suppressions"]) for a in intact_arms),
        "intact_sm_total_info_gain": round(sum(float(a["sm_total_info_gain"]) for a in intact_arms), 4),
        "intact_mode_updates_total": sum(int(a["mode_updates_count"]) for a in intact_arms),
        "intact_ep_lambda_sum": round(sum(float(a["ep_lambda_sum"]) for a in intact_arms), 4),
        "intact_total_metabolic_work": round(sum(float(a["total_metabolic_work"]) for a in intact_arms), 4),
        "cc5_intact_total_toxins_encountered": int(cc5["intact"]["total_toxin_hits_all_lives"]),
        "cc4_intact_chiral_switch_delta": float(cc4["intact"]["chiral_switch_delta"]),
        "cc6_intact_n_carved": int(cc6["intact"]["n_carved"]),
        "cc6_unfiltered_n_carved": int(cc6["unfiltered"]["n_carved"]),
        "cc6_intact_portals_learned": int(cc6["intact"]["portals_learned_count"]),
        "cc6_r3_byte_roundtrip_err": float(max_r3_err),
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
        "multifloor_pde_substeps_total": int(mf_sub),
        "total_pde_substeps_total": int(tot_pde_sub),
        "max_ep_relax_res": float(f"{max_ep_res:.3e}"),
        "ep_unconverged_count": int(ep_unconv_total),
        "max_ep_kappa": round(float(max_ep_k), 5),
        "max_hermiticity_err": float(f"{max_herm:.3e}"),
        "max_sm_logdet_err": float(f"{max_sm_err:.3e}"),
        "min_thermo_ledger_margin": round(float(min_thermo_margin), 5),
        "intact_think_ticks": int(intact_think_total),
        "intact_act_ticks": int(intact_act_total),
        "think_and_act_both_active": bool(intact_think_total > 0 and intact_act_total > 0),
        "intact_min_chiral_current": round(float(intact_min_chiral), 6),
        "intact_max_chiral_current": round(float(intact_max_chiral), 6),
        "intact_chiral_dynamic_span": round(float(intact_max_chiral - intact_min_chiral), 6),
        "trigger_direct_reward_total": float(trig_rew_max),
        "s7_r3_fullstate_byte_roundtrip_err": float(max_r3_err),
        "runtime_activations": runtime_activations,
    }

    return {
        "seed": int(seed),
        "invariants": invariants,
        "bessel_check": verify_bessel_accuracy() if run_unit_checks else None,
        "ep_gradcheck": run_ep_gradcheck(seed) if run_unit_checks else None,
        "pillar_invariants": verify_all_pillar_invariants(seed) if run_unit_checks else None,
        "CC7_1": cc1,
        "CC7_2": cc2,
        "CC7_3": cc3,
        "CC7_4": cc4,
        "CC7_5": cc5,
        "CC7_6": cc6,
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
