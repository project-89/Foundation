"""
Stage 5B Preregistered Confirmatory Benchmarks & Exact Nonparametric Inference (`d421_tasks.py`).

Implements the 6 clean, unconfounded, idle-floor-proof preregistered primary confirmatory
contrasts (`m = 6`, Holm-Bonferroni `alpha = 0.05`) + 9 mechanistic secondary contrasts
(`S1-S9`, BH-FDR `q = 0.05`), strictly disjoint `DEV_SEEDS = [42101, 42102, 42103]` and
`FRESH_SEEDS = [42111..42130]`, non-colliding derived seeds (`seed * 1000 + task_id`),
exact unique tick/leg/substep counting (zero deep-copy double-counting), strict Zero-GPS
observation checks AND strict sanitized consequence checks on EVERY tick, zero AI/ML,
zero graph search, and zero bare asserts:
  - `C1` (`C1_RatMaze6x6_ByteKillRestart_vs_Wiped`): Life-3 foraging in genuine 6x6 Kruskal
    Rat Labyrinth (23 interior walls) AFTER exact `R3` Byte Kill-and-Restart (`serialize_to_bytes`
    -> `from_bytes`) vs `Wiped_FreshStart` (`S1` vs `EP_Off`, `S2` Life-3 goals).
  - `C2` (`C2_SurpriseGate_Relocation_Intact_vs_NoSurprise`): Post-relocation hidden-goal
    captures & discovery score in 6x6 rat maze after moving goal to opposite walled corner
    (`Intact_SurpriseGate` vs `NoSurpriseGate_StubbornMemory`; `S3` lives-to-rediscover).
  - `C3` (`C3_SNRCuriosity_NoisyRatMaze_Intact_vs_BareCuriosity`): Blind Life-1 discovery
    minus toxin hits in 6x6 rat maze with randomly mirrored turbulent decoy wing vs quiet
    goal wing (`Intact_SNRCuriosity` vs `BareCuriosity_NoNoiseCalib`; `S4` vs `RandomExplore`).
  - `C4` (`C4_WSeq_CorridorChain_Intact_vs_NoWSeq`): Multi-landmark serpentine 6x6 rat-corridor
    chain traversal & capture speed score (`Intact_WSeq` vs `NoWSeq_Ablation`, BOTH with
    matched Hermitian landmark SLAM; `S5` pure in-trial drift pose-error suppression vs
    `PoseReset_DeadReckon` cleanly addressing Fable `d420` Note 1!).
  - `C5` (`C5_CompositionalG2_HeldOutZeroShot_Intact_vs_SlotOnly`): Frozen-plasticity zero-shot
    accuracy on held-out unseen `(Color Bank, Context Cue)` combinations inside continuous
    walled dish (`Intact_FactorTriad` vs `SlotOnly_NoTriad`; `S6` vs `EP_Off`, `S7` vs `BellsZero`).
  - `C6` (`C6_CapitalBudget_Endurance1400_Intact_vs_NoBudget`): Post-adaptation endurance foraging score (`t = 651..1400`)
    across a 1,400-tick dynamic 6x6 rat maze with simultaneous mid-life Polarity Flip +
    Goal Relocation + Tolman Wall Opening at `t = 600` (`Intact_Budget_Pacemaker` vs `NoBudget_Unconserved`;
    `S8` max capital squared / ratio, `S9` vs `FrozenPacemaker` + chiral current `I_chiral > 0`).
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

from d421_engine import (  # noqa: E402
    CompleteRatMazeOrganism,
    D421Config,
    run_ep_gradcheck,
    verify_all_pillar_invariants,
    verify_bessel_accuracy,
)
from d421_world import (  # noqa: E402
    D421WorldConfig,
    RatMazeWorld,
    _make_orthonormal_complex_bank,
    _require,
    sanitize_consequence,
    verify_egocentric_zero_gps_obs,
    verify_sanitized_cons,
)

DEV_SEEDS: list[int] = [42101, 42102, 42103]
FRESH_SEEDS: list[int] = list(range(42111, 42131))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("C1_RatMaze6x6_ByteKillRestart_vs_Wiped", "C1", "positive"),
    ("C2_SurpriseGate_Relocation_Intact_vs_NoSurprise", "C2", "positive"),
    ("C3_SNRCuriosity_NoisyRatMaze_Intact_vs_BareCuriosity", "C3", "positive"),
    ("C4_WSeq_CorridorChain_Intact_vs_NoWSeq", "C4", "positive"),
    ("C5_CompositionalG2_HeldOutZeroShot_Intact_vs_SlotOnly", "C5", "positive"),
    ("C6_CapitalBudget_Endurance1400_Intact_vs_NoBudget", "C6", "positive"),
)


def _run_ticks(
    org: CompleteRatMazeOrganism,
    world: RatMazeWorld,
    max_steps: int,
    *,
    stop_on_goal: bool = False,
    stop_on_comp_choice: bool = False,
    zero_bells_after_step: int | None = None,
    verify_every_tick: bool = True,
    measure_slam_err: bool = False,
) -> dict[str, Any]:
    obs_checks_passed = 0
    cons_checks_passed = 0
    pose_sq_errs: list[float] = []
    start_step = int(world.step_count)
    start_goals = int(world.goal_captures)
    start_nuts = int(world.nutrient_captures)
    start_tox = int(world.toxin_hits)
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
        if stop_on_comp_choice and world.comp_choice is not None:
            break

        if zero_bells_after_step is not None and world.step_count >= int(zero_bells_after_step):
            org.zero_bells_now()

        obs = world.observe()
        if verify_every_tick:
            verify_egocentric_zero_gps_obs(obs)
            obs_checks_passed += 1

        dec = org.step(obs)
        if measure_slam_err:
            tx, ty = world.world_to_birth_frame(world.x, world.y)
            pose_sq_errs.append((org.x_hat - tx) ** 2 + (org.y_hat - ty) ** 2)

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
    rms_pose_err = math.sqrt(float(np.mean(pose_sq_errs))) if pose_sq_errs else 0.0

    return {
        "steps_run": steps_run,
        "goal_captures": g_cap,
        "nutrient_captures": n_cap,
        "toxin_hits": t_hit,
        "starved": bool(world.starved),
        "terminal_viability": round(float(world.viability), 6),
        "first_capture_step": int(first_cap_rel) if first_cap_rel is not None else int(max_steps),
        "think_ticks": int(world.think_ticks) - start_think,
        "act_ticks": int(world.act_ticks) - start_act,
        "path_length": round(float(world.path_length_total) - start_path, 5),
        "comp_choice": world.comp_choice,
        "comp_correct": world.comp_correct,
        "obs_checks_passed": int(obs_checks_passed),
        "cons_checks_passed": int(cons_checks_passed),
        "obs_all_ok": bool(steps_run > 0 and obs_checks_passed == steps_run and cons_checks_passed == steps_run),
        "wall_crossings": int(world.wall_crossings_count) - start_cross,
        "ticks_verified_zero_crossings": int(world.ticks_verified_zero_crossings) - start_ver_ticks,
        "legs_verified_zero_crossings": int(world.legs_verified_zero_crossings) - start_ver_legs,
        "slam_pose_rms_err": round(float(rms_pose_err), 5),
    }


def _collect_org_stats(org: CompleteRatMazeOrganism) -> dict[str, Any]:
    return {
        "lyapunov_violations": int(org.lyapunov_violations),
        "lyapunov_substeps_checked": int(org.lyapunov_substeps_checked),
        "max_ep_relax_res": float(org.max_ep_relax_res),
        "ep_unconverged_count": int(org.ep_unconverged_count),
        "max_ep_kappa": float(org.max_ep_kappa),
        "max_hermiticity_err": float(org.max_hermiticity_err),
        "ep_updates_count": int(org.ep_updates_count),
        "comp_ep_updates_count": int(org.comp_ep_updates_count),
        "surprise_gate_openings": int(org.surprise_gate_openings),
        "w_seq_updates_count": int(org.w_seq_updates_count),
        "w_seq_waypoints_projected": int(org.w_seq_waypoints_projected),
        "w_seq_asymmetry_fro": round(float(np.linalg.norm(org.W_seq - np.conj(np.swapaxes(org.W_seq, 1, 2)))), 5),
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
        "comp_ep_updates_count": sum(int(s["comp_ep_updates_count"]) for s in stats_list),
        "surprise_gate_openings": sum(int(s["surprise_gate_openings"]) for s in stats_list),
        "w_seq_updates_count": sum(int(s["w_seq_updates_count"]) for s in stats_list),
        "w_seq_waypoints_projected": sum(int(s["w_seq_waypoints_projected"]) for s in stats_list),
        "w_seq_asymmetry_fro": max(float(s["w_seq_asymmetry_fro"]) for s in stats_list),
        "max_capital_sq_observed": max(float(s["max_capital_sq_observed"]) for s in stats_list),
        "min_chiral_current": min(float(s["min_chiral_current"]) for s in stats_list),
        "bond_cut_l1": round(sum(float(s["bond_cut_l1"]) for s in stats_list), 4),
        "bond_grow_l1": round(sum(float(s["bond_grow_l1"]) for s in stats_list), 4),
    }


# ---------------------------------------------------------------------------
# C1: True 6x6 Rat Labyrinth + Exact R3 Byte Kill-and-Restart (`C1`, `S1`, `S2`)
# ---------------------------------------------------------------------------
def eval_c1_rat_maze_kill_restart(seed: int, base_cfg: D421Config) -> dict[str, Any]:
    w_cfg = D421WorldConfig(
        preset="rat_labyrinth_6x6",
        initial_viability=1.50,
        act_thrust_cost=0.0040,
        starvation_enabled=True,
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=True,
        permute_banks=True,
        sigma_odom=0.005,
        sigma_gyro=0.012,
    )
    w_seed = seed * 1000 + 101
    life_steps_seq = (300, 220, 190)

    def _run_arm(arm_name: str, *, mode_life3: str, ep_enabled: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.n_sheets = 1
        cfg.ep_enabled = bool(ep_enabled)
        world = RatMazeWorld(w_seed, w_cfg)
        _require(21 <= world.interior_wall_count <= 25, f"C1 6x6 wall count out of range: {world.interior_wall_count}")
        org = CompleteRatMazeOrganism(seed * 1000 + 102, cfg)

        lives: list[dict[str, Any]] = []
        org_stat_parts: list[dict[str, Any]] = []
        byte_payload_len = 0

        for life_idx in range(3):
            if life_idx == 1:
                world.respawn_at_start(jitter_pos=0.03, jitter_ang=0.20, reset_entities=True, reset_viability=True)
                if mode_life3 == "wiped":
                    org_stat_parts.append(_collect_org_stats(org))
                    org = CompleteRatMazeOrganism(seed * 1000 + 105, cfg)
                else:
                    org.begin_new_life(clear_fatigue=True)
            elif life_idx == 2:
                world.respawn_at_start(jitter_pos=0.03, jitter_ang=0.20, reset_entities=True, reset_viability=True)
                org_stat_parts.append(_collect_org_stats(org))
                if mode_life3 == "byte_restart":
                    # Exact R3 Byte Kill-and-Restart: serialize learned memory ONLY, kill live org, restore fresh!
                    blob = org.serialize_to_bytes()
                    byte_payload_len = len(blob)
                    del org
                    org = CompleteRatMazeOrganism.from_bytes(blob, seed * 1000 + 109, cfg)
                    org.begin_new_life(clear_fatigue=True)
                else:
                    # Brand-new wiped blank-slate organism!
                    org = CompleteRatMazeOrganism(seed * 1000 + 108, cfg)

            cur_steps = int(life_steps_seq[life_idx])
            rec = _run_ticks(org, world, cur_steps, verify_every_tick=True)
            speed_bonus = (
                0.45 * float(cur_steps - rec["first_capture_step"]) / float(cur_steps)
                if rec["goal_captures"] > 0
                else 0.0
            )
            f_score = (
                1.60 * float(rec["goal_captures"])
                + 0.50 * float(rec["nutrient_captures"])
                - 0.65 * float(rec["toxin_hits"])
                + speed_bonus
            )
            rec["life"] = life_idx + 1
            rec["foraging_score"] = round(f_score, 6)
            lives.append(rec)

        org_stat_parts.append(_collect_org_stats(org))
        merged = _merge_org_stats(org_stat_parts)
        tot_steps = sum(int(r["steps_run"]) for r in lives)
        tot_obs = sum(int(r["obs_checks_passed"]) for r in lives)
        tot_cons = sum(int(r["cons_checks_passed"]) for r in lives)
        return {
            "arm": arm_name,
            "interior_walls": int(world.interior_wall_count),
            "byte_restart_payload_bytes": int(byte_payload_len),
            "lives": lives,
            "life3_score": float(lives[2]["foraging_score"]),
            "life3_goals": int(lives[2]["goal_captures"]),
            "life3_nutrients": int(lives[2]["nutrient_captures"]),
            "life3_toxins": int(lives[2]["toxin_hits"]),
            "learned_bank_valences": [round(float(v), 5) for v in org.read_learned_bank_valences()],
            "steps_run": tot_steps,
            "obs_checks_passed": tot_obs,
            "cons_checks_passed": tot_cons,
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
            "think_ticks": sum(int(r["think_ticks"]) for r in lives),
            "act_ticks": sum(int(r["act_ticks"]) for r in lives),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
            **merged,
        }

    return {
        "intact_byte_restart": _run_arm("Intact_ByteRestart", mode_life3="byte_restart", ep_enabled=True),
        "wiped_fresh": _run_arm("Wiped_FreshStart", mode_life3="wiped", ep_enabled=True),
        "ep_off_byte_restart": _run_arm("EP_Off_ByteRestart", mode_life3="byte_restart", ep_enabled=False),
    }


# ---------------------------------------------------------------------------
# C2: Leaking Surprise Gate under Hidden Goal Relocation (`C2`, `S3`)
# ---------------------------------------------------------------------------
def eval_c2_surprise_gate_relocation(seed: int, base_cfg: D421Config) -> dict[str, Any]:
    w_cfg = D421WorldConfig(
        preset="relocation_rat_maze",
        initial_viability=1.50,
        act_thrust_cost=0.0038,
        starvation_enabled=False,  # Discovery Life 1 maps Corner A cleanly; starvation ON in Lives 2..5!
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=False,
        permute_banks=True,
        sigma_odom=0.005,
        sigma_gyro=0.012,
    )
    w_seed = seed * 1000 + 201
    pre_steps = 280
    post_steps = 155

    def _run_arm(arm_name: str, *, enable_surprise: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.n_sheets = 1
        cfg.enable_surprise_gate = bool(enable_surprise)
        world = RatMazeWorld(w_seed, w_cfg)
        _require(21 <= world.interior_wall_count <= 25, f"C2 6x6 wall count out of range: {world.interior_wall_count}")
        org = CompleteRatMazeOrganism(seed * 1000 + 202, cfg)

        all_recs: list[dict[str, Any]] = []
        # Phase 1 (Lives 1..2): Master original corner A
        for tr in range(2):
            if tr > 0:
                world.cfg.starvation_enabled = True
                world.respawn_at_start(jitter_pos=0.03, jitter_ang=0.18, reset_entities=True, reset_viability=True)
                org.begin_new_life(clear_fatigue=True)
            r = _run_ticks(org, world, pre_steps, stop_on_goal=True, verify_every_tick=True)
            r["phase"] = "pre_relocation"
            all_recs.append(r)

        # Secretly relocate Golden Goal to opposite walled corner!
        moved = world.relocate_goal_to_opposite_corner()
        _require(moved, "C2 goal relocation failed")
        world.cfg.starvation_enabled = True

        # Phase 2 (Lives 3..6): Rediscover & capture relocated goal in opposite walled corner!
        post_score = 0.0
        post_goals = 0
        lives_to_rediscover = 5  # 5 = did not rediscover within 4 post-relocation lives
        for idx_p in range(4):
            world.respawn_at_start(jitter_pos=0.03, jitter_ang=0.18, reset_entities=True, reset_viability=True)
            org.begin_new_life(clear_fatigue=True)
            r = _run_ticks(org, world, post_steps, stop_on_goal=True, verify_every_tick=True)
            sp = 0.55 * float(post_steps - r["first_capture_step"]) / float(post_steps) if r["goal_captures"] > 0 else 0.0
            sc = 1.60 * float(r["goal_captures"]) + 0.30 * float(r["nutrient_captures"]) - 0.50 * float(r["toxin_hits"]) + sp
            r["phase"] = f"post_life_{idx_p + 1}"
            r["post_score"] = round(sc, 6)
            all_recs.append(r)
            post_score += sc
            post_goals += int(r["goal_captures"])
            if r["goal_captures"] > 0 and lives_to_rediscover == 5:
                lives_to_rediscover = idx_p + 1

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls": int(world.interior_wall_count),
            "pre_goals": sum(int(r["goal_captures"]) for r in all_recs[:2]),
            "post_relocation_score": round(post_score, 6),
            "post_relocation_goals": int(post_goals),
            "lives_to_rediscover": int(lives_to_rediscover),
            "steps_run": sum(int(r["steps_run"]) for r in all_recs),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in all_recs),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in all_recs),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in all_recs),
            "think_ticks": sum(int(r["think_ticks"]) for r in all_recs),
            "act_ticks": sum(int(r["act_ticks"]) for r in all_recs),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in all_recs),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in all_recs),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in all_recs),
            **st,
        }

    return {
        "intact": _run_arm("Intact_SurpriseGate", enable_surprise=True),
        "no_surprise": _run_arm("NoSurpriseGate_StubbornMemory", enable_surprise=False),
    }


# ---------------------------------------------------------------------------
# C3: Geometric SNR Frontier Curiosity in Balanced 2-Maze Noisy Decoy 6x6 Pair (`C3`, `S4`)
# ---------------------------------------------------------------------------
def eval_c3_snr_curiosity(seed: int, base_cfg: D421Config) -> dict[str, Any]:
    blind_steps = 300
    # Explicitly balanced Left (-1) and Right (+1) noisy-decoy 6x6 maze pair per seed
    # (zero directional bias, idle-floor-proof above 0.0, non-colliding derived seeds!)
    sub_specs = (
        (-1, seed * 1000 + 301, seed * 1000 + 302),
        (+1, seed * 1000 + 303, seed * 1000 + 304),
    )

    def _run_arm(
        arm_name: str,
        *,
        enable_snr: bool,
        curiosity_gain: float,
        random_mode: bool = False,
    ) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.n_sheets = 1
        cfg.enable_snr_curiosity = bool(enable_snr)
        cfg.curiosity_source_gain = float(curiosity_gain)
        if random_mode:
            cfg.fatigue_beta_grad = 0.05
            cfg.motor_jitter_std = 0.55

        sub_recs: list[dict[str, Any]] = []
        org_stats: list[dict[str, Any]] = []
        tot_score = 0.0
        wall_counts: list[int] = []

        for d_side, ws, os_ in sub_specs:
            w_cfg = D421WorldConfig(
                preset="noisy_decoy_rat_maze",
                initial_viability=1.45,
                act_thrust_cost=0.0030,
                starvation_enabled=True,
                respawn_goal_on_capture=False,
                respawn_agent_on_goal=False,
                permute_banks=True,
                sigma_odom=0.005,
                sigma_gyro=0.012,
                decoy_side_override=int(d_side),
            )
            world = RatMazeWorld(ws, w_cfg)
            _require(21 <= world.interior_wall_count <= 25, f"C3 6x6 wall count out of range: {world.interior_wall_count}")
            wall_counts.append(int(world.interior_wall_count))
            org = CompleteRatMazeOrganism(os_, cfg)

            r = _run_ticks(org, world, blind_steps, stop_on_goal=True, verify_every_tick=True)
            sp = 0.50 * float(blind_steps - r["first_capture_step"]) / float(blind_steps) if r["goal_captures"] > 0 else 0.0
            sc = 1.60 * float(r["goal_captures"]) + 0.45 * float(r["nutrient_captures"]) - 0.65 * float(r["toxin_hits"]) + sp
            r["decoy_side"] = int(world.decoy_side)
            r["sub_score"] = round(sc, 6)
            tot_score += sc
            sub_recs.append(r)
            org_stats.append(_collect_org_stats(org))

        merged = _merge_org_stats(org_stats)
        return {
            "arm": arm_name,
            "interior_walls_pair": wall_counts,
            "decoy_sides": [int(r["decoy_side"]) for r in sub_recs],
            "sub_scores": [float(r["sub_score"]) for r in sub_recs],
            "blind_discovery_score": round(tot_score, 6),
            "goal_captures": sum(int(r["goal_captures"]) for r in sub_recs),
            "nutrient_captures": sum(int(r["nutrient_captures"]) for r in sub_recs),
            "toxin_hits": sum(int(r["toxin_hits"]) for r in sub_recs),
            "first_capture_steps": [int(r["first_capture_step"]) for r in sub_recs],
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

    return {
        "intact": _run_arm("Intact_SNRCuriosity", enable_snr=True, curiosity_gain=float(base_cfg.curiosity_source_gain)),
        "bare_curiosity": _run_arm("BareCuriosity_NoNoiseCalib", enable_snr=False, curiosity_gain=float(base_cfg.curiosity_source_gain)),
        "random_explore": _run_arm("RandomExplore", enable_snr=False, curiosity_gain=0.0, random_mode=True),
    }


# ---------------------------------------------------------------------------
# C4: Directed Complex STDP Sequence Memory `W_seq` (`C4`) + Pure In-Trial Drift (`S5`)
# ---------------------------------------------------------------------------
def eval_c4_wseq_corridor_chain(seed: int, base_cfg: D421Config) -> dict[str, Any]:
    w_cfg = D421WorldConfig(
        preset="corridor_sequence_maze",
        initial_viability=1.65,
        act_thrust_cost=0.0036,
        starvation_enabled=False,  # Trial 1 maps serpentine chain & landmarks; starvation ON in Trials 2..4!
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=False,
        permute_banks=True,
        sigma_odom=0.004,
        sigma_gyro=0.010,
    )
    w_seed = seed * 1000 + 401
    t1_steps = 360
    ret_steps = 155

    def _run_arm(arm_name: str, *, enable_lm: bool, enable_w_seq: bool, pose_reset_oracle: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.n_sheets = 1
        cfg.enable_landmark_coupling = bool(enable_lm)
        cfg.enable_w_seq = bool(enable_w_seq)
        world = RatMazeWorld(w_seed, w_cfg)
        _require(21 <= world.interior_wall_count <= 25, f"C4 6x6 wall count out of range: {world.interior_wall_count}")
        org = CompleteRatMazeOrganism(seed * 1000 + 402, cfg)

        trials: list[dict[str, Any]] = []
        r1 = _run_ticks(org, world, t1_steps, stop_on_goal=True, verify_every_tick=True, measure_slam_err=True)
        r1["trial"] = 1
        trials.append(r1)

        # Elevated physical odometry & gyro drift identically across ALL arms during Trials 2..5
        # so S5 (`PoseReset_DeadReckon` minus `Intact_WSeq`) isolates pure in-trial drift suppression!
        world.cfg.starvation_enabled = True
        world.cfg.sigma_odom = 0.016
        world.cfg.sigma_gyro = 0.048
        ret_score_sum = 0.0
        ret_caps_sum = 0
        ret_rms_errs: list[float] = []
        for tr in range(2, 6):
            world.respawn_at_start(jitter_pos=0.025, jitter_ang=0.18, reset_entities=True, reset_viability=True)
            org.begin_new_life(clear_fatigue=True)
            if pose_reset_oracle:
                # S5 counterfactual control: free exact birth-frame pose reset isolating pure in-trial drift!
                bx, by = world.world_to_birth_frame(world.x, world.y)
                bhd = world.heading_in_birth_frame()
                org.set_pose_oracle_control(bx, by, bhd)
            rt = _run_ticks(org, world, ret_steps, stop_on_goal=True, verify_every_tick=True, measure_slam_err=True)
            rt["trial"] = tr
            sp = 0.85 * float(ret_steps - rt["first_capture_step"]) / float(ret_steps) if rt["goal_captures"] > 0 else 0.0
            sc = 1.40 * float(rt["goal_captures"]) + 0.30 * float(rt["nutrient_captures"]) + sp
            rt["retrieval_score"] = round(sc, 6)
            ret_score_sum += sc
            ret_caps_sum += int(rt["goal_captures"])
            ret_rms_errs.append(float(rt["slam_pose_rms_err"]))
            trials.append(rt)

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls": int(world.interior_wall_count),
            "trial1_goal": int(r1["goal_captures"]),
            "trials25_chain_score": round(ret_score_sum, 6),
            "trials25_goal_captures": int(ret_caps_sum),
            "trials25_mean_slam_rms_err": round(float(np.mean(ret_rms_errs)), 5),
            "steps_run": sum(int(r["steps_run"]) for r in trials),
            "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in trials),
            "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in trials),
            "obs_all_ok": all(bool(r["obs_all_ok"]) for r in trials),
            "think_ticks": sum(int(r["think_ticks"]) for r in trials),
            "act_ticks": sum(int(r["act_ticks"]) for r in trials),
            "wall_crossings": sum(int(r["wall_crossings"]) for r in trials),
            "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in trials),
            "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in trials),
            **st,
        }

    return {
        "intact_wseq": _run_arm("Intact_WSeq", enable_lm=True, enable_w_seq=True, pose_reset_oracle=False),
        "no_wseq": _run_arm("NoWSeq_Ablation", enable_lm=True, enable_w_seq=False, pose_reset_oracle=False),
        "pose_reset_dead_reckon": _run_arm("PoseReset_DeadReckon", enable_lm=False, enable_w_seq=False, pose_reset_oracle=True),
    }


# ---------------------------------------------------------------------------
# C5: Held-Out Zero-Shot Factor Compositional Generalization (`C5`, `S6`, `S7`)
# ---------------------------------------------------------------------------
def eval_c5_compositional_zeroshot(seed: int, base_cfg: D421Config) -> dict[str, Any]:
    rng_c = np.random.default_rng([20261129, 64215, int(seed)])
    # Randomly permute the 3 unlabeled Color Banks: b0 (+), b1 (-), b2 (+) in Context 0
    perm_b = [int(v) for v in rng_c.permutation(3)]
    b0, b1, b2 = perm_b[0], perm_b[1], perm_b[2]
    # Randomly assign which Context ID (0 vs 1) is baseline vs inverted
    ctx_base = int(rng_c.integers(0, 2))
    ctx_inv = 1 - ctx_base

    # Shared unlabeled landmark & cue textures across all trials of this seed
    tex_rng = np.random.default_rng([20261129, 94501, int(seed)])
    lm_bank = (
        _make_orthonormal_complex_bank(tex_rng, 24, 8),
        _make_orthonormal_complex_bank(tex_rng, 24, 8),
    )
    cue_rng = np.random.default_rng([20261129, 94507, int(seed)])
    cue_bank = _make_orthonormal_complex_bank(cue_rng, 4, 8)

    # Training schedule (30 trials covering ONLY the 4 seen combos: (b0,base)+, (b1,base)-, (b2,base)+, (b0,inv)-)
    # NEVER includes held-out (b1, inv)+ or (b2, inv)-!
    b1_trials: list[tuple[int, int, bool, int]] = []
    for _ in range(7):
        b1_trials.append((b0, ctx_base, True, int(rng_c.integers(0, 2))))
        b1_trials.append((b1, ctx_base, False, int(rng_c.integers(0, 2))))
        b1_trials.append((b2, ctx_base, True, int(rng_c.integers(0, 2))))
    rng_c.shuffle(b1_trials)

    b2_trials: list[tuple[int, int, bool, int]] = []
    for _ in range(7):
        b2_trials.append((b0, ctx_inv, False, int(rng_c.integers(0, 2))))
    b2_trials.append((b0, ctx_base, True, int(rng_c.integers(0, 2))))
    b2_trials.append((b0, ctx_base, True, int(rng_c.integers(0, 2))))
    b2_trials.append((b1, ctx_base, False, int(rng_c.integers(0, 2))))
    b2_trials.append((b2, ctx_base, True, int(rng_c.integers(0, 2))))
    rng_c.shuffle(b2_trials)
    train_schedule = b1_trials + b2_trials

    # Balanced HELD-OUT ZERO-SHOT schedule (12 unseen trials: 6x (b1, inv)->+, 6x (b2, inv)->-, balanced sides!)
    test_schedule: list[tuple[int, int, bool, int]] = [
        (b1, ctx_inv, True, 0),
        (b1, ctx_inv, True, 0),
        (b1, ctx_inv, True, 0),
        (b1, ctx_inv, True, 1),
        (b1, ctx_inv, True, 1),
        (b1, ctx_inv, True, 1),
        (b2, ctx_inv, False, 0),
        (b2, ctx_inv, False, 0),
        (b2, ctx_inv, False, 0),
        (b2, ctx_inv, False, 1),
        (b2, ctx_inv, False, 1),
        (b2, ctx_inv, False, 1),
    ]
    rng_c.shuffle(test_schedule)
    max_tr_steps = 32

    def _run_arm(
        arm_name: str,
        *,
        enable_triad: bool,
        ep_enabled: bool,
        zero_bells_step: int | None = None,
    ) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.n_sheets = 1
        cfg.enable_factor_triad = bool(enable_triad)
        cfg.ep_enabled = bool(ep_enabled)
        cfg.wave_substeps_act = 8
        cfg.wave_substeps_think = 16
        org = CompleteRatMazeOrganism(seed * 1000 + 501, cfg)

        tot_steps = 0
        tot_obs = 0
        tot_cons = 0
        all_ok = True
        tot_think = 0
        tot_act = 0
        tot_cross = 0
        tot_ver_t = 0
        tot_ver_l = 0
        train_correct = 0
        test_correct = 0
        test_resolved = 0

        # Training phase
        for idx_t, (cb, cid, is_pos, side) in enumerate(train_schedule):
            wc = D421WorldConfig(
                preset="compositional_arena",
                initial_viability=1.20,
                starvation_enabled=True,
                comp_color_bank=cb,
                comp_context_id=cid,
                comp_orb_side=side,
                comp_orb_is_positive=is_pos,
                sigma_odom=0.004,
                sigma_gyro=0.010,
            )
            world = RatMazeWorld(
                seed * 1000 + 510 + idx_t, wc,
                shared_landmark_bank=lm_bank, shared_cue_bank=cue_bank,
            )
            org.begin_new_comp_trial()
            org.bells_ablation_zero = False
            r = _run_ticks(
                org, world, max_tr_steps,
                stop_on_comp_choice=True,
                zero_bells_after_step=zero_bells_step,
                verify_every_tick=True,
            )
            tot_steps += int(r["steps_run"])
            tot_obs += int(r["obs_checks_passed"])
            tot_cons += int(r["cons_checks_passed"])
            all_ok = all_ok and bool(r["obs_all_ok"])
            tot_think += int(r["think_ticks"])
            tot_act += int(r["act_ticks"])
            tot_cross += int(r["wall_crossings"])
            tot_ver_t += int(r["ticks_verified_zero_crossings"])
            tot_ver_l += int(r["legs_verified_zero_crossings"])
            if r["comp_correct"]:
                train_correct += 1

        # FROZEN PLASTICITY HELD-OUT ZERO-SHOT TEST PHASE!
        org.cfg.ep_enabled = False
        for idx_e, (cb, cid, is_pos, side) in enumerate(test_schedule):
            wc = D421WorldConfig(
                preset="compositional_arena",
                initial_viability=1.20,
                starvation_enabled=True,
                comp_color_bank=cb,
                comp_context_id=cid,
                comp_orb_side=side,
                comp_orb_is_positive=is_pos,
                sigma_odom=0.004,
                sigma_gyro=0.010,
            )
            world = RatMazeWorld(
                seed * 1000 + 560 + idx_e, wc,
                shared_landmark_bank=lm_bank, shared_cue_bank=cue_bank,
            )
            org.begin_new_comp_trial()
            org.bells_ablation_zero = False
            r = _run_ticks(
                org, world, max_tr_steps,
                stop_on_comp_choice=True,
                zero_bells_after_step=zero_bells_step,
                verify_every_tick=True,
            )
            tot_steps += int(r["steps_run"])
            tot_obs += int(r["obs_checks_passed"])
            tot_cons += int(r["cons_checks_passed"])
            all_ok = all_ok and bool(r["obs_all_ok"])
            tot_think += int(r["think_ticks"])
            tot_act += int(r["act_ticks"])
            tot_cross += int(r["wall_crossings"])
            tot_ver_t += int(r["ticks_verified_zero_crossings"])
            tot_ver_l += int(r["legs_verified_zero_crossings"])
            if r["comp_choice"] is not None:
                test_resolved += 1
                if r["comp_correct"]:
                    test_correct += 1

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "train_acc": round(float(train_correct) / float(len(train_schedule)), 6),
            "held_out_acc": round(float(test_correct) / float(len(test_schedule)), 6),
            "held_out_correct": int(test_correct),
            "held_out_resolved": int(test_resolved),
            "n_slots_used": int(np.sum(org.slot_used)),
            "steps_run": tot_steps,
            "obs_checks_passed": tot_obs,
            "cons_checks_passed": tot_cons,
            "obs_all_ok": bool(all_ok),
            "think_ticks": tot_think,
            "act_ticks": tot_act,
            "wall_crossings": tot_cross,
            "ticks_verified_zero_crossings": tot_ver_t,
            "legs_verified_zero_crossings": tot_ver_l,
            **st,
        }

    return {
        "intact_triad": _run_arm("Intact_FactorTriad", enable_triad=True, ep_enabled=True),
        "slot_only": _run_arm("SlotOnly_NoTriad", enable_triad=False, ep_enabled=True),
        "ep_off": _run_arm("EP_Off", enable_triad=True, ep_enabled=False),
        "bells_zero": _run_arm("BellsZero", enable_triad=True, ep_enabled=True, zero_bells_step=4),
    }


# ---------------------------------------------------------------------------
# C6: 1,400-Tick Dynamic Rat-Maze Endurance: Budget + Chiral Pacemaker (`C6`, `S8`, `S9`)
# ---------------------------------------------------------------------------
def eval_c6_endurance_1400(seed: int, base_cfg: D421Config) -> dict[str, Any]:
    w_cfg = D421WorldConfig(
        preset="dynamic_endurance_rat_maze",
        initial_viability=1.60,
        act_thrust_cost=0.0032,
        starvation_enabled=False,  # Continuous 1,400-tick endurance measuring post-adaptation foraging!
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=True,
        periodic_nutrient_regrow=90,
        permute_banks=True,
        sigma_odom=0.005,
        sigma_gyro=0.012,
    )
    w_seed = seed * 1000 + 601

    def _run_arm(arm_name: str, *, enable_budget: bool, enable_pacemaker: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.n_sheets = 1
        cfg.enable_capital_budget = bool(enable_budget)
        cfg.enable_chiral_pacemaker = bool(enable_pacemaker)
        world = RatMazeWorld(w_seed, w_cfg)
        _require(21 <= world.interior_wall_count <= 25, f"C6 6x6 wall count out of range: {world.interior_wall_count}")
        org = CompleteRatMazeOrganism(seed * 1000 + 602, cfg)

        # Phase 1: ticks 1..600 (pre-disruption foraging & mapping with regrow=90 so capital budget activates!)
        r_p1 = _run_ticks(org, world, 600, verify_every_tick=True)

        # Simultaneous mid-life triple disruption at t = 600!
        world.flip_nutrient_toxin_polarity()
        moved = world.relocate_goal_to_opposite_corner()
        opened = world.open_shortcut_gate()
        _require(moved and opened, "C6 triple mid-life disruption failed")

        # Post-flip re-adaptation grace window: ticks 601..650 (50 ticks)
        r_tr = _run_ticks(org, world, 50, verify_every_tick=True)

        # Scored post-adaptation endurance window: ticks 651..1400 (750 ticks)
        r_late = _run_ticks(org, world, 750, verify_every_tick=True)
        late_score = (
            1.60 * float(r_late["goal_captures"])
            + 0.50 * float(r_late["nutrient_captures"])
            - 0.65 * float(r_late["toxin_hits"])
        )

        recs = (r_p1, r_tr, r_late)
        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "phase1_goals": int(r_p1["goal_captures"]),
            "phase1_nutrients": int(r_p1["nutrient_captures"]),
            "late_foraging_score": round(late_score, 6),
            "late_goals": int(r_late["goal_captures"]),
            "late_nutrients": int(r_late["nutrient_captures"]),
            "late_toxins": int(r_late["toxin_hits"]),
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
        "intact": _run_arm("Intact_Budget_Pacemaker", enable_budget=True, enable_pacemaker=True),
        "no_budget": _run_arm("NoBudget_Unconserved", enable_budget=False, enable_pacemaker=True),
        "frozen_pacemaker": _run_arm("FrozenPacemaker", enable_budget=True, enable_pacemaker=False),
    }


# ---------------------------------------------------------------------------
# Full Single-Seed Evaluation
# ---------------------------------------------------------------------------
def evaluate_single_seed(seed: int, base_cfg: D421Config, *, run_unit_checks: bool = False) -> dict[str, Any]:
    c1 = eval_c1_rat_maze_kill_restart(seed, base_cfg)
    c2 = eval_c2_surprise_gate_relocation(seed, base_cfg)
    c3 = eval_c3_snr_curiosity(seed, base_cfg)
    c4 = eval_c4_wseq_corridor_chain(seed, base_cfg)
    c5 = eval_c5_compositional_zeroshot(seed, base_cfg)
    c6 = eval_c6_endurance_1400(seed, base_cfg)

    arm_recs = [
        c1["intact_byte_restart"], c1["wiped_fresh"], c1["ep_off_byte_restart"],
        c2["intact"], c2["no_surprise"],
        c3["intact"], c3["bare_curiosity"], c3["random_explore"],
        c4["intact_wseq"], c4["no_wseq"], c4["pose_reset_dead_reckon"],
        c5["intact_triad"], c5["slot_only"], c5["ep_off"], c5["bells_zero"],
        c6["intact"], c6["no_budget"], c6["frozen_pacemaker"],
    ]

    steps_total = sum(int(a["steps_run"]) for a in arm_recs)
    obs_checks_total = sum(int(a["obs_checks_passed"]) for a in arm_recs)
    cons_checks_total = sum(int(a["cons_checks_passed"]) for a in arm_recs)
    obs_all_ok = all(bool(a["obs_all_ok"]) for a in arm_recs) and (obs_checks_total == steps_total) and (cons_checks_total == steps_total) and (steps_total > 0)

    lyap_viol = sum(int(a["lyapunov_violations"]) for a in arm_recs)
    lyap_sub = sum(int(a["lyapunov_substeps_checked"]) for a in arm_recs)
    max_ep_res = max(float(a["max_ep_relax_res"]) for a in arm_recs)
    ep_unconv_total = sum(int(a["ep_unconverged_count"]) for a in arm_recs)
    max_ep_k = max(float(a["max_ep_kappa"]) for a in arm_recs)
    max_herm = max(float(a["max_hermiticity_err"]) for a in arm_recs)
    wall_cross_total = sum(int(a["wall_crossings"]) for a in arm_recs)
    ticks_ver_total = sum(int(a["ticks_verified_zero_crossings"]) for a in arm_recs)
    legs_ver_total = sum(int(a["legs_verified_zero_crossings"]) for a in arm_recs)

    intact_arms = [
        c1["intact_byte_restart"], c2["intact"], c3["intact"],
        c4["intact_wseq"], c5["intact_triad"], c6["intact"],
    ]
    intact_think_total = sum(int(a["think_ticks"]) for a in intact_arms)
    intact_act_total = sum(int(a["act_ticks"]) for a in intact_arms)
    intact_min_chiral = min(float(a["min_chiral_current"]) for a in intact_arms)
    cap_ratio_c6 = float(c6["no_budget"]["max_capital_sq_observed"]) / max(1e-9, float(c6["intact"]["max_capital_sq_observed"]))

    contrasts = {
        "C1_RatMaze6x6_ByteKillRestart_vs_Wiped": round(
            float(c1["intact_byte_restart"]["life3_score"]) - float(c1["wiped_fresh"]["life3_score"]), 6
        ),
        "C2_SurpriseGate_Relocation_Intact_vs_NoSurprise": round(
            float(c2["intact"]["post_relocation_score"]) - float(c2["no_surprise"]["post_relocation_score"]), 6
        ),
        "C3_SNRCuriosity_NoisyRatMaze_Intact_vs_BareCuriosity": round(
            float(c3["intact"]["blind_discovery_score"]) - float(c3["bare_curiosity"]["blind_discovery_score"]), 6
        ),
        "C4_WSeq_CorridorChain_Intact_vs_NoWSeq": round(
            float(c4["intact_wseq"]["trials25_chain_score"]) - float(c4["no_wseq"]["trials25_chain_score"]), 6
        ),
        "C5_CompositionalG2_HeldOutZeroShot_Intact_vs_SlotOnly": round(
            float(c5["intact_triad"]["held_out_acc"]) - float(c5["slot_only"]["held_out_acc"]), 6
        ),
        "C6_CapitalBudget_Endurance1400_Intact_vs_NoBudget": round(
            float(c6["intact"]["late_foraging_score"]) - float(c6["no_budget"]["late_foraging_score"]), 6
        ),
    }

    secondary_contrasts = {
        "S1_C1_Life3Score_Intact_vs_EPOff": round(
            float(c1["intact_byte_restart"]["life3_score"]) - float(c1["ep_off_byte_restart"]["life3_score"]), 6
        ),
        "S2_C1_Life3Goals_Intact_vs_Wiped": round(
            float(c1["intact_byte_restart"]["life3_goals"]) - float(c1["wiped_fresh"]["life3_goals"]), 6
        ),
        "S3_C2_LivesToRediscover_NoSurprise_minus_Intact": round(
            float(c2["no_surprise"]["lives_to_rediscover"]) - float(c2["intact"]["lives_to_rediscover"]), 6
        ),
        "S4_C3_NoisyRatMaze_Intact_vs_RandomExplore": round(
            float(c3["intact"]["blind_discovery_score"]) - float(c3["random_explore"]["blind_discovery_score"]), 6
        ),
        "S5_C4_PureInTrialDriftPoseErr_PoseResetDeadReckon_minus_Intact": round(
            float(c4["pose_reset_dead_reckon"]["trials25_mean_slam_rms_err"]) - float(c4["intact_wseq"]["trials25_mean_slam_rms_err"]), 6
        ),
        "S6_C5_HeldOutZeroShot_Intact_vs_EPOff": round(
            float(c5["intact_triad"]["held_out_acc"]) - float(c5["ep_off"]["held_out_acc"]), 6
        ),
        "S7_C5_HeldOutZeroShot_Intact_vs_BellsZero": round(
            float(c5["intact_triad"]["held_out_acc"]) - float(c5["bells_zero"]["held_out_acc"]), 6
        ),
        "S8_C6_MaxCapitalSq_NoBudget_minus_Intact": round(
            float(c6["no_budget"]["max_capital_sq_observed"]) - float(c6["intact"]["max_capital_sq_observed"]), 6
        ),
        "S9_C6_Endurance1400_Intact_vs_FrozenPacemaker": round(
            float(c6["intact"]["late_foraging_score"]) - float(c6["frozen_pacemaker"]["late_foraging_score"]), 6
        ),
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
        "intact_think_ticks": int(intact_think_total),
        "intact_act_ticks": int(intact_act_total),
        "think_and_act_both_active": bool(intact_think_total > 0 and intact_act_total > 0),
        "intact_min_chiral_current": round(float(intact_min_chiral), 6),
        "c6_nobudget_to_intact_capital_ratio": round(float(cap_ratio_c6), 4),
        "c4_intact_wseq_asymmetry_fro": float(c4["intact_wseq"]["w_seq_asymmetry_fro"]),
    }

    return {
        "seed": int(seed),
        "invariants": invariants,
        "bessel_check": verify_bessel_accuracy() if run_unit_checks else None,
        "ep_gradcheck": run_ep_gradcheck(seed) if run_unit_checks else None,
        "pillar_invariants": verify_all_pillar_invariants() if run_unit_checks else None,
        "C1": c1,
        "C2": c2,
        "C3": c3,
        "C4": c4,
        "C5": c5,
        "C6": c6,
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
