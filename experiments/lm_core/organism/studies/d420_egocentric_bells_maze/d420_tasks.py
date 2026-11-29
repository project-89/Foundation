"""
Stage 5A Preregistered Confirmatory Benchmarks & Exact Nonparametric Inference (`d420_tasks.py`).

Implements the 5 idle-floor-proof preregistered primary confirmatory contrasts
(`m = 5`, Holm-Bonferroni `alpha = 0.05`), strictly disjoint `DEV_SEEDS = [42001..42003]`
and `FRESH_SEEDS = [42011..42030]`, zero GPS, zero AI/ML, zero graph search, zero bare asserts:
  1. `EG1a_Foraging_Life3_KeepMemory_vs_Wiped`: Iterative multi-life seeded 4x4 braided
     foraging labyrinth mastery (Life-3 foraging score: `Intact_KeepMemory` vs
     `WipedMemory_FreshEachLife`).
  2. `EG1b_Foraging_EP_KeepMemory_vs_EPOff`: Causal blank-slate `+/-beta` EP necessity in
     walled foraging labyrinth (Lives 2-3 net positive-minus-toxic captures:
     `Intact_KeepMemory` vs `EP_Off_KeepMap`).
  3. `EG2_HermitianSLAM_Intact_vs_DeadReckon`: Pure Hermitian-bond landmark phase-locking
     (`C_grid_lm`, `C_hd_lm`, zero lookup table) defeats noisy odometry/gyro drift
     (Trials 2-4 hidden-goal capture score: `Intact_HermitianSLAM` vs
     `DeadReckon_NoLandmarkCoupling`, plus secondary aligned pose RMS error).
  4. `EG3_BellsAtlas_RoomAReturn_Intact_vs_SingleSheet`: Fast/Slow power-law dual-row phase
     bells + multi-room spatial atlas across `Room A -> Room B -> Room A` (Room-A Return
     hidden-goal score: `Intact_BellsAtlas` vs `SingleSheet_NoSlowBells`, plus secondary
     `NoCentering` & `NoStrikeDepression` ablations).
  5. `EG4_HistoryTMaze_Intact_vs_BellsZero`: Zero-GPS tabula-rasa learned & reversed
     history-fork T-maze (`W_bell_arm(0) = 0`, balanced post-acquisition + post-reversal
     arm accuracy: `Intact_Bells_EP` vs `BellsZero_MidCorridor`, plus secondary `EP_Off`,
     `NoCentering`, `NoStrikeDepression`).

Plus exploratory secondary `S_dyn` (simultaneous Green<->Red polarity flip + Tolman wall
opening), exact 2^n DP Wilcoxon signed-rank, exact binomial sign test, exact 2^n sign-flip
permutation, Student-t CI95, deterministic bootstrap CI95 (B=20,000), LOO, Holm-Bonferroni
(m=5), and BH-FDR (q=0.05).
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

from d420_engine import (  # noqa: E402
    D420Config,
    EgocentricBellsOrganism,
    run_ep_gradcheck,
    verify_bells_and_context_invariants,
    verify_bessel_accuracy,
)
from d420_world import (  # noqa: E402
    D420WorldConfig,
    EgocentricMazeWorld,
    _make_orthonormal_complex_bank,
    _require,
    verify_egocentric_zero_gps_obs,
)

DEV_SEEDS: list[int] = [42001, 42002, 42003]
FRESH_SEEDS: list[int] = list(range(42011, 42031))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("EG1a_Foraging_Life3_KeepMemory_vs_Wiped", "EG1a", "positive"),
    ("EG1b_Foraging_EP_KeepMemory_vs_EPOff", "EG1b", "positive"),
    ("EG2_HermitianSLAM_Intact_vs_DeadReckon", "EG2", "positive"),
    ("EG3_BellsAtlas_RoomAReturn_Intact_vs_SingleSheet", "EG3", "positive"),
    ("EG4_HistoryTMaze_Intact_vs_BellsZero", "EG4", "positive"),
)


def _seed_rotations(seed: int) -> tuple[float, float, float, float, float]:
    """Deterministic per-seed continuous maze orientations eliminating grid-axis bias."""
    rng = np.random.default_rng([20261129, 54209, int(seed)])
    vals = rng.uniform(0.0, 2.0 * math.pi, size=5)
    return float(vals[0]), float(vals[1]), float(vals[2]), float(vals[3]), float(vals[4])


def _run_ticks(
    org: EgocentricBellsOrganism,
    world: EgocentricMazeWorld,
    max_steps: int,
    *,
    stop_on_goal: bool = False,
    stop_on_t_choice: bool = False,
    zero_bells_at_stem_v: float | None = None,
    verify_obs_every_tick: bool = True,
    measure_slam_err: bool = False,
) -> dict[str, Any]:
    obs_checks_passed = 0
    zeroed_flag = False
    pose_sq_errs: list[float] = []
    start_step = int(world.step_count)
    start_goals = int(world.goal_captures)
    start_nuts = int(world.nutrient_captures)
    start_tox = int(world.toxin_hits)
    start_think = int(world.think_ticks)
    start_act = int(world.act_ticks)
    start_path = float(world.path_length_total)
    first_cap_rel: int | None = None

    for t in range(max_steps):
        if world.starved:
            break
        if stop_on_goal and (world.goal_captures - start_goals) >= 1:
            break
        if stop_on_t_choice and world.t_maze_choice is not None:
            break

        if zero_bells_at_stem_v is not None and not zeroed_flag:
            _, v_loc = world.local_t_maze_coords()
            if world.step_count >= int(world.cfg.t_maze_distractor_end) and v_loc >= float(zero_bells_at_stem_v):
                org.zero_bells_and_wc_now()
                zeroed_flag = True

        obs = world.observe()
        if verify_obs_every_tick:
            verify_egocentric_zero_gps_obs(obs)
            obs_checks_passed += 1

        dec = org.step(obs)
        if measure_slam_err:
            tx, ty = world.world_to_birth_frame(world.x, world.y)
            pose_sq_errs.append((org.x_hat - tx) ** 2 + (org.y_hat - ty) ** 2)

        cons = world.apply_action(dec)
        org.observe_consequence(cons)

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
        "t_maze_choice": world.t_maze_choice,
        "t_maze_correct": world.t_maze_correct,
        "bells_zeroed_triggered": bool(zeroed_flag),
        "obs_checks_passed": int(obs_checks_passed),
        "wall_crossings": int(world.wall_crossings_count),
        "ticks_verified_zero_crossings": int(world.ticks_verified_zero_crossings),
        "slam_pose_rms_err": round(float(rms_pose_err), 5),
    }


def _extract_org_invariants(org: EgocentricBellsOrganism, world: EgocentricMazeWorld) -> dict[str, Any]:
    return {
        "lyapunov_violations": int(org.lyapunov_violations),
        "lyapunov_substeps_checked": int(org.lyapunov_substeps_checked),
        "max_ep_relax_res": float(org.max_ep_relax_res),
        "max_ep_kappa": float(org.max_ep_kappa),
        "max_hermiticity_err": float(org.max_hermiticity_err),
        "ep_updates_count": int(org.ep_updates_count),
        "arm_ep_updates_count": int(org.arm_ep_updates_count),
        "wall_crossings": int(world.wall_crossings_count),
        "ticks_verified_zero_crossings": int(world.ticks_verified_zero_crossings),
        "bond_cut_l1": round(float(org.total_bond_cut_l1), 4),
        "bond_grow_l1": round(float(org.total_bond_grow_l1), 4),
        "sheet_switches": int(org.sheet_switch_count),
    }


# ---------------------------------------------------------------------------
# EG1a & EG1b: Iterative Multi-Life Complex Foraging Labyrinth + Blank-Slate EP
# ---------------------------------------------------------------------------
def eval_eg1_foraging(seed: int, base_cfg: D420Config, rot: float) -> dict[str, Any]:
    w_cfg = D420WorldConfig(
        preset="foraging_labyrinth",
        rotation_rad=rot,
        initial_viability=1.35,
        act_thrust_cost=0.0046,
        starvation_enabled=True,
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=True,
        permute_banks=True,
        sigma_odom=0.005,
        sigma_gyro=0.012,
    )
    w_seed = seed * 10 + 1
    life_steps_seq = (260, 260, 180)

    def _run_three_lives(arm_name: str, *, keep_memory: bool, ep_enabled: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.ep_enabled = bool(ep_enabled)
        cfg.n_sheets = 1  # Single labyrinth world
        world = EgocentricMazeWorld(w_seed, w_cfg)
        org = EgocentricBellsOrganism(seed * 10 + 1, cfg)

        lives: list[dict[str, Any]] = []
        tot_obs_ok = 0
        tot_think = 0
        tot_act = 0
        tot_lyap_v = 0
        tot_lyap_s = 0
        max_ep_r = 0.0
        max_ep_k = 0.0
        max_herm = 0.0
        tot_ep_upd = 0

        for life_idx in range(3):
            if life_idx > 0:
                world.respawn_at_start(jitter_pos=0.04, jitter_ang=0.22, reset_entities=True, reset_viability=True)
                if keep_memory:
                    org.begin_new_life(clear_fatigue=True)
                else:
                    # Wiped memory: brand-new blank-slate organism every life!
                    tot_lyap_v += int(org.lyapunov_violations)
                    tot_lyap_s += int(org.lyapunov_substeps_checked)
                    max_ep_r = max(max_ep_r, float(org.max_ep_relax_res))
                    max_ep_k = max(max_ep_k, float(org.max_ep_kappa))
                    max_herm = max(max_herm, float(org.max_hermiticity_err))
                    tot_ep_upd += int(org.ep_updates_count)
                    org = EgocentricBellsOrganism(seed * 100 + 10 + life_idx, cfg)

            cur_steps = int(life_steps_seq[life_idx])
            rec = _run_ticks(org, world, cur_steps, verify_obs_every_tick=True)
            speed_bonus = (
                0.40 * float(cur_steps - rec["first_capture_step"]) / float(cur_steps)
                if rec["goal_captures"] > 0
                else 0.0
            )
            foraging_score = (
                1.50 * float(rec["goal_captures"])
                + 0.45 * float(rec["nutrient_captures"])
                - 0.60 * float(rec["toxin_hits"])
                + speed_bonus
            )
            net_pos_minus_tox = float(rec["goal_captures"] + rec["nutrient_captures"] - rec["toxin_hits"])
            rec["life"] = life_idx + 1
            rec["foraging_score"] = round(foraging_score, 6)
            rec["net_pos_minus_tox"] = round(net_pos_minus_tox, 6)
            lives.append(rec)
            tot_obs_ok += int(rec["obs_checks_passed"])
            tot_think += int(rec["think_ticks"])
            tot_act += int(rec["act_ticks"])

        tot_lyap_v += int(org.lyapunov_violations)
        tot_lyap_s += int(org.lyapunov_substeps_checked)
        max_ep_r = max(max_ep_r, float(org.max_ep_relax_res))
        max_ep_k = max(max_ep_k, float(org.max_ep_kappa))
        max_herm = max(max_herm, float(org.max_hermiticity_err))
        tot_ep_upd += int(org.ep_updates_count)

        life3_score = float(lives[2]["foraging_score"])
        lives23_net = float(lives[1]["net_pos_minus_tox"]) + float(lives[2]["net_pos_minus_tox"])
        v_learned = [round(float(v), 5) for v in org.read_learned_bank_valences()]
        return {
            "arm": arm_name,
            "lives": lives,
            "life3_score": round(life3_score, 6),
            "lives23_net_pos_minus_tox": round(lives23_net, 6),
            "life3_goals": int(lives[2]["goal_captures"]),
            "lives23_goals": int(lives[1]["goal_captures"] + lives[2]["goal_captures"]),
            "lives23_toxins": int(lives[1]["toxin_hits"] + lives[2]["toxin_hits"]),
            "learned_bank_valences": v_learned,
            "role_to_bank": dict(world.role_to_bank),
            "obs_checks_passed": tot_obs_ok,
            "think_ticks": tot_think,
            "act_ticks": tot_act,
            "lyapunov_violations": tot_lyap_v,
            "lyapunov_substeps_checked": tot_lyap_s,
            "max_ep_relax_res": max_ep_r,
            "max_ep_kappa": max_ep_k,
            "max_hermiticity_err": max_herm,
            "ep_updates_count": tot_ep_upd,
            "wall_crossings": int(world.wall_crossings_count),
            "ticks_verified_zero_crossings": int(world.ticks_verified_zero_crossings),
        }

    return {
        "rotation_rad": round(float(rot), 5),
        "intact": _run_three_lives("Intact_KeepMemory", keep_memory=True, ep_enabled=True),
        "wiped": _run_three_lives("WipedMemory_FreshEachLife", keep_memory=False, ep_enabled=True),
        "ep_off": _run_three_lives("EP_Off_KeepMap", keep_memory=True, ep_enabled=False),
    }


# ---------------------------------------------------------------------------
# EG2: Pure Hermitian-Bond Landmark Phase-Locking Defeats Drift (Zero Lookup Table)
# ---------------------------------------------------------------------------
def eval_eg2_hermitian_slam(seed: int, base_cfg: D420Config, rot: float) -> dict[str, Any]:
    w_cfg = D420WorldConfig(
        preset="slam_drift_arena",
        rotation_rad=rot,
        initial_viability=1.35,
        starvation_enabled=False,  # Trial 1 maps the arena cleanly; starvation enabled on Trials 2..4!
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=False,
        permute_banks=True,
        # Elevated physical odometry & gyro drift noise!
        sigma_odom=0.020,
        sigma_gyro=0.058,
    )
    w_seed = seed * 10 + 2
    t1_steps = 220
    ret_steps = 110

    def _run_arm(arm_name: str, *, enable_lm: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.n_sheets = 1
        cfg.enable_landmark_coupling = bool(enable_lm)
        world = EgocentricMazeWorld(w_seed, w_cfg)
        org = EgocentricBellsOrganism(seed * 10 + 2, cfg)

        trials: list[dict[str, Any]] = []
        tot_obs = 0
        tot_think = 0
        tot_act = 0

        # Trial 1: Discovery trial (maps walls, landmarks, and hidden Goal)
        r1 = _run_ticks(org, world, t1_steps, stop_on_goal=True, verify_obs_every_tick=True, measure_slam_err=True)
        r1["trial"] = 1
        trials.append(r1)
        tot_obs += int(r1["obs_checks_passed"])
        tot_think += int(r1["think_ticks"])
        tot_act += int(r1["act_ticks"])

        # Trials 2, 3, 4: Repeated hidden-goal retrieval after respawn jitter + continuous drift!
        world.cfg.starvation_enabled = True
        ret_score_sum = 0.0
        ret_caps_sum = 0
        ret_rms_errs: list[float] = []
        for tr in range(2, 5):
            world.respawn_at_start(jitter_pos=0.08, jitter_ang=0.45, reset_entities=True, reset_viability=True)
            org.begin_new_life(clear_fatigue=True)
            rt = _run_ticks(org, world, ret_steps, stop_on_goal=True, verify_obs_every_tick=True, measure_slam_err=True)
            rt["trial"] = tr
            sp = 0.40 * float(ret_steps - rt["first_capture_step"]) / float(ret_steps) if rt["goal_captures"] > 0 else 0.0
            rt["retrieval_score"] = round(float(rt["goal_captures"]) + sp, 6)
            ret_score_sum += float(rt["retrieval_score"])
            ret_caps_sum += int(rt["goal_captures"])
            ret_rms_errs.append(float(rt["slam_pose_rms_err"]))
            trials.append(rt)
            tot_obs += int(rt["obs_checks_passed"])
            tot_think += int(rt["think_ticks"])
            tot_act += int(rt["act_ticks"])

        inv = _extract_org_invariants(org, world)
        return {
            "arm": arm_name,
            "trials": trials,
            "trials24_retrieval_score": round(ret_score_sum, 6),
            "trials24_goal_captures": int(ret_caps_sum),
            "trials24_mean_slam_rms_err": round(float(np.mean(ret_rms_errs)), 5),
            "obs_checks_passed": tot_obs,
            "think_ticks": tot_think,
            "act_ticks": tot_act,
            **inv,
        }

    return {
        "rotation_rad": round(float(rot), 5),
        "intact": _run_arm("Intact_HermitianSLAM", enable_lm=True),
        "dead_reckon": _run_arm("DeadReckon_NoLandmarkCoupling", enable_lm=False),
    }


# ---------------------------------------------------------------------------
# EG3: Fast/Slow Dual-Row Phase Bells + Multi-Room Atlas (Room A -> Room B -> Room A)
# ---------------------------------------------------------------------------
def eval_eg3_multi_room_atlas(seed: int, base_cfg: D420Config, rot: float) -> dict[str, Any]:
    # Share bank permutation and orthogonal landmark texture bank across Room A and Room B!
    perm_rng = np.random.default_rng([20261129, 94301, int(seed)])
    perm_t = tuple(int(v) for v in perm_rng.permutation(3))
    tex_rng = np.random.default_rng([20261129, 94307, int(seed)])
    lm_bank = (
        _make_orthonormal_complex_bank(tex_rng, 24, 8),
        _make_orthonormal_complex_bank(tex_rng, 24, 8),
    )

    cfg_a = D420WorldConfig(
        preset="two_room_atlas_A",
        rotation_rad=rot,
        initial_viability=1.15,
        starvation_enabled=True,
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=False,
        sigma_odom=0.005,
        sigma_gyro=0.012,
    )
    cfg_b = D420WorldConfig(
        preset="two_room_atlas_B",
        rotation_rad=rot,
        initial_viability=1.15,
        starvation_enabled=True,
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=False,
        sigma_odom=0.005,
        sigma_gyro=0.012,
    )

    learn_steps = 220
    return_steps = 58

    def _run_arm(
        arm_name: str,
        *,
        n_sheets: int,
        enable_slow_bells: bool,
        enable_centering: bool,
        enable_dep: bool,
    ) -> dict[str, Any]:
        ocfg = copy.deepcopy(base_cfg)
        ocfg.n_sheets = int(n_sheets)
        ocfg.enable_slow_bells = bool(enable_slow_bells)
        ocfg.enable_bell_centering = bool(enable_centering)
        ocfg.enable_strike_depression = bool(enable_dep)
        org = EgocentricBellsOrganism(seed * 10 + 3, ocfg)

        w_a = EgocentricMazeWorld(seed * 10 + 31, cfg_a, shared_bank_perm=perm_t, shared_landmark_bank=lm_bank)
        w_b = EgocentricMazeWorld(seed * 10 + 32, cfg_b, shared_bank_perm=perm_t, shared_landmark_bank=lm_bank)

        tot_obs = 0
        tot_think = 0
        tot_act = 0

        # Phase 1: Master Room A (2 trials — discovery phase without starvation)
        w_a.cfg.starvation_enabled = False
        p1_recs: list[dict[str, Any]] = []
        for tr in range(2):
            if tr > 0:
                w_a.respawn_at_start(jitter_pos=0.03, jitter_ang=0.15, reset_entities=True, reset_viability=True)
                org.begin_new_life(clear_fatigue=True)
            r = _run_ticks(org, w_a, learn_steps, stop_on_goal=True, verify_obs_every_tick=True)
            p1_recs.append(r)
            tot_obs += int(r["obs_checks_passed"])
            tot_think += int(r["think_ticks"])
            tot_act += int(r["act_ticks"])

        # Phase 2: Transfer to conflicting Room B (3 trials — ZERO room ID given!)
        w_b.cfg.starvation_enabled = False
        p2_recs: list[dict[str, Any]] = []
        for tr in range(3):
            w_b.respawn_at_start(jitter_pos=0.03, jitter_ang=0.15, reset_entities=True, reset_viability=True)
            org.begin_new_life(clear_fatigue=True)
            r = _run_ticks(org, w_b, learn_steps, stop_on_goal=True, verify_obs_every_tick=True)
            p2_recs.append(r)
            tot_obs += int(r["obs_checks_passed"])
            tot_think += int(r["think_ticks"])
            tot_act += int(r["act_ticks"])

        # Phase 3: Return to Room A (2 test trials with starvation enabled — ZERO room ID given!)
        w_a.cfg.starvation_enabled = True
        p3_recs: list[dict[str, Any]] = []
        ret_score = 0.0
        ret_caps = 0
        ret_steps_sum = 0
        ret_toxins = 0
        for tr in range(2):
            w_a.respawn_at_start(jitter_pos=0.03, jitter_ang=0.15, reset_entities=True, reset_viability=True)
            org.begin_new_life(clear_fatigue=True)
            r = _run_ticks(org, w_a, return_steps, stop_on_goal=True, verify_obs_every_tick=True)
            sp = 0.50 * float(return_steps - r["first_capture_step"]) / float(return_steps) if r["goal_captures"] > 0 else 0.0
            sc = float(r["goal_captures"]) + sp - 0.40 * float(r["toxin_hits"])
            r["return_score"] = round(sc, 6)
            p3_recs.append(r)
            ret_score += sc
            ret_caps += int(r["goal_captures"])
            ret_steps_sum += int(r["first_capture_step"])
            ret_toxins += int(r["toxin_hits"])
            tot_obs += int(r["obs_checks_passed"])
            tot_think += int(r["think_ticks"])
            tot_act += int(r["act_ticks"])

        return {
            "arm": arm_name,
            "phase1_roomA_caps": sum(int(r["goal_captures"]) for r in p1_recs),
            "phase2_roomB_caps": sum(int(r["goal_captures"]) for r in p2_recs),
            "phase3_return_score": round(ret_score, 6),
            "phase3_return_caps": int(ret_caps),
            "phase3_return_steps_sum": int(ret_steps_sum),
            "phase3_return_toxins": int(ret_toxins),
            "obs_checks_passed": tot_obs,
            "think_ticks": tot_think,
            "act_ticks": tot_act,
            "lyapunov_violations": int(org.lyapunov_violations),
            "lyapunov_substeps_checked": int(org.lyapunov_substeps_checked),
            "max_ep_relax_res": float(org.max_ep_relax_res),
            "max_ep_kappa": float(org.max_ep_kappa),
            "max_hermiticity_err": float(org.max_hermiticity_err),
            "ep_updates_count": int(org.ep_updates_count),
            "wall_crossings": int(w_a.wall_crossings_count + w_b.wall_crossings_count),
            "ticks_verified_zero_crossings": int(w_a.ticks_verified_zero_crossings + w_b.ticks_verified_zero_crossings),
            "sheet_switches": int(org.sheet_switch_count),
        }

    return {
        "rotation_rad": round(float(rot), 5),
        "intact": _run_arm("Intact_BellsAtlas", n_sheets=2, enable_slow_bells=True, enable_centering=True, enable_dep=True),
        "single_sheet": _run_arm("SingleSheet_NoSlowBells", n_sheets=1, enable_slow_bells=False, enable_centering=True, enable_dep=True),
        "no_centering": _run_arm("NoCentering_Atlas", n_sheets=2, enable_slow_bells=True, enable_centering=False, enable_dep=True),
        "no_depression": _run_arm("NoStrikeDepression_Atlas", n_sheets=2, enable_slow_bells=True, enable_centering=True, enable_dep=False),
    }


# ---------------------------------------------------------------------------
# EG4: Zero-GPS Tabula-Rasa Learned & Reversed History-Fork Memory T-Maze
# ---------------------------------------------------------------------------
def eval_eg4_history_tmaze(seed: int, base_cfg: D420Config, rot: float) -> dict[str, Any]:
    # 24 balanced trials per seed:
    #   Block 1 (Trials 0..11): Acquisition (6 Cue 0 + 6 Cue 1; Rule: Cue 0 -> Left, Cue 1 -> Right)
    #   Block 2 (Trials 12..23): Reversal   (6 Cue 0 + 6 Cue 1; Rule: Cue 0 -> Right, Cue 1 -> Left)
    rng_ord = np.random.default_rng([20261129, 64207, int(seed)])
    b1_first4 = [0, 1, 0, 1]
    rng_ord.shuffle(b1_first4)
    b1_eval8 = [0, 0, 0, 0, 1, 1, 1, 1]
    rng_ord.shuffle(b1_eval8)
    b2_first4 = [0, 1, 0, 1]
    rng_ord.shuffle(b2_first4)
    b2_eval8 = [0, 0, 0, 0, 1, 1, 1, 1]
    rng_ord.shuffle(b2_eval8)
    cue_seq = b1_first4 + b1_eval8 + b2_first4 + b2_eval8

    # Shared seed-specific unlabeled cue & filler landmark banks across all 24 trials
    tex_rng = np.random.default_rng([20261129, 94401, int(seed)])
    lm_bank = (
        _make_orthonormal_complex_bank(tex_rng, 24, 8),
        _make_orthonormal_complex_bank(tex_rng, 24, 8),
    )
    cue_rng = np.random.default_rng([20261129, 94407, int(seed)])
    cue_bank = _make_orthonormal_complex_bank(cue_rng, 4, 8)
    max_trial_steps = 85

    def _run_arm(
        arm_name: str,
        *,
        ep_enabled: bool = True,
        zero_bells_v: float | None = None,
        enable_centering: bool = True,
        enable_dep: bool = True,
    ) -> dict[str, Any]:
        ocfg = copy.deepcopy(base_cfg)
        ocfg.n_sheets = 1
        ocfg.ep_enabled = bool(ep_enabled)
        ocfg.enable_bell_centering = bool(enable_centering)
        ocfg.enable_strike_depression = bool(enable_dep)
        # Lighter wave substeps inside simple T-maze stem keeps 24 trials lightning fast
        ocfg.wave_substeps_act = 22
        ocfg.wave_substeps_think = 40
        org = EgocentricBellsOrganism(seed * 10 + 4, ocfg)

        post_acq_correct = 0
        post_rev_correct = 0
        total_resolved = 0
        total_zeroed = 0
        tot_obs = 0
        tot_think = 0
        tot_act = 0
        tot_cross = 0
        tot_ver_ticks = 0

        for tr_idx, cue_id in enumerate(cue_seq):
            is_rev = tr_idx >= 12
            correct_arm = (1 - int(cue_id)) if is_rev else int(cue_id)
            w_cfg = D420WorldConfig(
                preset="history_t_maze",
                rotation_rad=rot,
                initial_viability=1.00,
                starvation_enabled=True,
                t_maze_cue_id=int(cue_id),
                t_maze_correct_arm=int(correct_arm),
                sigma_odom=0.004,
                sigma_gyro=0.010,
            )
            world = EgocentricMazeWorld(
                seed * 100 + 40 + tr_idx,
                w_cfg,
                shared_landmark_bank=lm_bank,
                shared_cue_bank=cue_bank,
            )
            org.begin_new_t_maze_trial()
            # Keep subjective pose fresh at stem entrance while preserving W_bell_arm & bells!
            org.z_hd = 1.0 + 0.0j
            org.z_grid = np.ones(4, dtype=np.complex128)
            org._decode_grid_pose()

            r = _run_ticks(
                org,
                world,
                max_trial_steps,
                stop_on_t_choice=True,
                zero_bells_at_stem_v=zero_bells_v,
                verify_obs_every_tick=True,
            )
            tot_obs += int(r["obs_checks_passed"])
            tot_think += int(r["think_ticks"])
            tot_act += int(r["act_ticks"])
            tot_cross += int(r["wall_crossings"])
            tot_ver_ticks += int(r["ticks_verified_zero_crossings"])
            if r["bells_zeroed_triggered"]:
                total_zeroed += 1
            if r["t_maze_choice"] is not None:
                total_resolved += 1
                if r["t_maze_correct"]:
                    if 4 <= tr_idx < 12:
                        post_acq_correct += 1
                    elif 16 <= tr_idx < 24:
                        post_rev_correct += 1

        post_acq_acc = float(post_acq_correct) / 8.0
        post_rev_acc = float(post_rev_correct) / 8.0
        balanced_acc = float(post_acq_correct + post_rev_correct) / 16.0
        return {
            "arm": arm_name,
            "n_trials": 24,
            "n_resolved": int(total_resolved),
            "n_bells_zeroed": int(total_zeroed),
            "post_acq_acc": round(post_acq_acc, 6),
            "post_rev_acc": round(post_rev_acc, 6),
            "balanced_acc": round(balanced_acc, 6),
            "w_bell_arm_fro": round(float(np.linalg.norm(org.W_bell_arm)), 5),
            "arm_ep_updates_count": int(org.arm_ep_updates_count),
            "obs_checks_passed": tot_obs,
            "think_ticks": tot_think,
            "act_ticks": tot_act,
            "lyapunov_violations": int(org.lyapunov_violations),
            "lyapunov_substeps_checked": int(org.lyapunov_substeps_checked),
            "max_ep_relax_res": float(org.max_ep_relax_res),
            "max_ep_kappa": float(org.max_ep_kappa),
            "max_hermiticity_err": float(org.max_hermiticity_err),
            "ep_updates_count": int(org.ep_updates_count),
            "wall_crossings": int(tot_cross),
            "ticks_verified_zero_crossings": int(tot_ver_ticks),
        }

    return {
        "rotation_rad": round(float(rot), 5),
        "intact": _run_arm("Intact_Bells_EP", ep_enabled=True),
        "bells_zero": _run_arm("BellsZero_MidCorridor", ep_enabled=True, zero_bells_v=-0.12),
        "ep_off": _run_arm("EP_Off", ep_enabled=False),
        "no_centering": _run_arm("NoCentering", ep_enabled=True, enable_centering=False),
        "no_depression": _run_arm("NoStrikeDepression", ep_enabled=True, enable_dep=False),
    }


# ---------------------------------------------------------------------------
# Exploratory S_dyn: Simultaneous Green<->Red Polarity Flip + Tolman Shortcut Opening
# ---------------------------------------------------------------------------
def eval_s_dyn_shortcut_flip(seed: int, base_cfg: D420Config, rot: float) -> dict[str, Any]:
    w_cfg = D420WorldConfig(
        preset="dynamic_shortcut_maze",
        rotation_rad=rot,
        initial_viability=1.20,
        starvation_enabled=False,
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=True,
        permute_banks=True,
        sigma_odom=0.005,
        sigma_gyro=0.012,
    )
    w_seed = seed * 10 + 5
    p1_steps = 180
    p2_steps = 180

    # Shared Phase 1: map closed shortcut wall & learn initial chemical bank polarities
    cfg1 = copy.deepcopy(base_cfg)
    cfg1.n_sheets = 1
    org_p1 = EgocentricBellsOrganism(seed * 10 + 5, cfg1)
    world_p1 = EgocentricMazeWorld(w_seed, w_cfg)
    r_p1 = _run_ticks(org_p1, world_p1, p1_steps, verify_obs_every_tick=True)

    # Twin-fork into Phase 2: simultaneously open shortcut gate + flip Green<->Red polarity!
    def _run_p2(allow_adapt: bool) -> dict[str, Any]:
        org2 = copy.deepcopy(org_p1)
        org2.cfg.enable_bond_regrowth = bool(allow_adapt)
        org2.cfg.ep_enabled = bool(allow_adapt)
        org2.total_bond_grow_l1 = 0.0
        org2.begin_new_life(clear_fatigue=True)

        w2 = copy.deepcopy(world_p1)
        w2.cfg.starvation_enabled = True
        opened = w2.open_shortcut_gate()
        _require(opened, "Shortcut gate failed to open in S_dyn Phase 2")
        w2.flip_nutrient_toxin_polarity()
        w2.respawn_at_start(jitter_pos=0.03, jitter_ang=0.15, reset_entities=True, reset_viability=True)
        r2 = _run_ticks(org2, w2, p2_steps, verify_obs_every_tick=True)
        score = float(r2["goal_captures"]) + 0.5 * float(r2["nutrient_captures"]) - 0.5 * float(r2["toxin_hits"])
        return {
            "p2_score": round(score, 6),
            "goal_captures": int(r2["goal_captures"]),
            "nutrient_captures": int(r2["nutrient_captures"]),
            "toxin_hits": int(r2["toxin_hits"]),
            "bond_grow_l1": round(float(org2.total_bond_grow_l1), 4),
            "obs_checks_passed": int(r2["obs_checks_passed"]),
            "think_ticks": int(r2["think_ticks"]),
            "act_ticks": int(r2["act_ticks"]),
            "lyapunov_violations": int(org2.lyapunov_violations),
            "lyapunov_substeps_checked": int(org2.lyapunov_substeps_checked),
            "max_ep_relax_res": float(org2.max_ep_relax_res),
            "max_ep_kappa": float(org2.max_ep_kappa),
            "max_hermiticity_err": float(org2.max_hermiticity_err),
            "ep_updates_count": int(org2.ep_updates_count),
            "wall_crossings": int(w2.wall_crossings_count),
            "ticks_verified_zero_crossings": int(w2.ticks_verified_zero_crossings),
        }

    return {
        "rotation_rad": round(float(rot), 5),
        "phase1_goals": int(r_p1["goal_captures"]),
        "intact_p2": _run_p2(True),
        "static_no_adapt_p2": _run_p2(False),
    }


# ---------------------------------------------------------------------------
# Full Single-Seed Evaluation
# ---------------------------------------------------------------------------
def evaluate_single_seed(seed: int, base_cfg: D420Config, *, run_unit_checks: bool = False) -> dict[str, Any]:
    rot1, rot2, rot3, rot4, rot5 = _seed_rotations(seed)
    eg1 = eval_eg1_foraging(seed, base_cfg, rot1)
    eg2 = eval_eg2_hermitian_slam(seed, base_cfg, rot2)
    eg3 = eval_eg3_multi_room_atlas(seed, base_cfg, rot3)
    eg4 = eval_eg4_history_tmaze(seed, base_cfg, rot4)
    sdyn = eval_s_dyn_shortcut_flip(seed, base_cfg, rot5)

    arm_recs = [
        eg1["intact"], eg1["wiped"], eg1["ep_off"],
        eg2["intact"], eg2["dead_reckon"],
        eg3["intact"], eg3["single_sheet"], eg3["no_centering"], eg3["no_depression"],
        eg4["intact"], eg4["bells_zero"], eg4["ep_off"], eg4["no_centering"], eg4["no_depression"],
        sdyn["intact_p2"], sdyn["static_no_adapt_p2"],
    ]

    lyap_viol = sum(int(a["lyapunov_violations"]) for a in arm_recs)
    lyap_sub = sum(int(a["lyapunov_substeps_checked"]) for a in arm_recs)
    max_ep_res = max(float(a["max_ep_relax_res"]) for a in arm_recs)
    max_ep_k = max(float(a["max_ep_kappa"]) for a in arm_recs)
    max_herm = max(float(a["max_hermiticity_err"]) for a in arm_recs)
    wall_cross_total = sum(int(a["wall_crossings"]) for a in arm_recs)
    ticks_ver_total = sum(int(a["ticks_verified_zero_crossings"]) for a in arm_recs)
    obs_checks_total = sum(int(a["obs_checks_passed"]) for a in arm_recs)

    intact_think_total = (
        int(eg1["intact"]["think_ticks"])
        + int(eg2["intact"]["think_ticks"])
        + int(eg3["intact"]["think_ticks"])
        + int(eg4["intact"]["think_ticks"])
    )
    intact_act_total = (
        int(eg1["intact"]["act_ticks"])
        + int(eg2["intact"]["act_ticks"])
        + int(eg3["intact"]["act_ticks"])
        + int(eg4["intact"]["act_ticks"])
    )

    contrasts = {
        "EG1a_Foraging_Life3_KeepMemory_vs_Wiped": round(
            float(eg1["intact"]["life3_score"]) - float(eg1["wiped"]["life3_score"]), 6
        ),
        "EG1b_Foraging_EP_KeepMemory_vs_EPOff": round(
            float(eg1["intact"]["lives23_net_pos_minus_tox"]) - float(eg1["ep_off"]["lives23_net_pos_minus_tox"]), 6
        ),
        "EG2_HermitianSLAM_Intact_vs_DeadReckon": round(
            float(eg2["intact"]["trials24_retrieval_score"]) - float(eg2["dead_reckon"]["trials24_retrieval_score"]), 6
        ),
        "EG3_BellsAtlas_RoomAReturn_Intact_vs_SingleSheet": round(
            float(eg3["intact"]["phase3_return_score"]) - float(eg3["single_sheet"]["phase3_return_score"]), 6
        ),
        "EG4_HistoryTMaze_Intact_vs_BellsZero": round(
            float(eg4["intact"]["balanced_acc"]) - float(eg4["bells_zero"]["balanced_acc"]), 6
        ),
    }

    secondary_contrasts = {
        "S1_EG1a_Life3Goals_KeepMemory_vs_Wiped": round(
            float(eg1["intact"]["life3_goals"]) - float(eg1["wiped"]["life3_goals"]), 6
        ),
        "S2_EG1b_Lives23Goals_Intact_vs_EPOff": round(
            float(eg1["intact"]["lives23_goals"]) - float(eg1["ep_off"]["lives23_goals"]), 6
        ),
        "S3_EG2_Trials24Goals_Intact_vs_DeadReckon": round(
            float(eg2["intact"]["trials24_goal_captures"]) - float(eg2["dead_reckon"]["trials24_goal_captures"]), 6
        ),
        "S4_EG2_SLAMPoseErrReduction_DeadReckon_minus_Intact": round(
            float(eg2["dead_reckon"]["trials24_mean_slam_rms_err"]) - float(eg2["intact"]["trials24_mean_slam_rms_err"]), 6
        ),
        "S5_EG3_RoomAReturnGoals_Intact_vs_SingleSheet": round(
            float(eg3["intact"]["phase3_return_caps"]) - float(eg3["single_sheet"]["phase3_return_caps"]), 6
        ),
        "S6_EG3_RoomAReturn_Intact_vs_NoCentering": round(
            float(eg3["intact"]["phase3_return_score"]) - float(eg3["no_centering"]["phase3_return_score"]), 6
        ),
        "S7_EG3_RoomAReturn_Intact_vs_NoDepression": round(
            float(eg3["intact"]["phase3_return_score"]) - float(eg3["no_depression"]["phase3_return_score"]), 6
        ),
        "S8_EG4_BalancedAcc_Intact_vs_EPOff": round(
            float(eg4["intact"]["balanced_acc"]) - float(eg4["ep_off"]["balanced_acc"]), 6
        ),
        "S9_EG4_BalancedAcc_Intact_vs_NoCentering": round(
            float(eg4["intact"]["balanced_acc"]) - float(eg4["no_centering"]["balanced_acc"]), 6
        ),
        "S10_EG4_BalancedAcc_Intact_vs_NoDepression": round(
            float(eg4["intact"]["balanced_acc"]) - float(eg4["no_depression"]["balanced_acc"]), 6
        ),
        "S11_Sdyn_ShortcutPolarityFlip_Intact_vs_Static": round(
            float(sdyn["intact_p2"]["p2_score"]) - float(sdyn["static_no_adapt_p2"]["p2_score"]), 6
        ),
    }

    invariants = {
        "zero_gps_obs_checks_passed": int(obs_checks_total),
        "zero_gps_obs_all_ok": bool(obs_checks_total > 0),
        "wall_crossings_total": int(wall_cross_total),
        "ticks_verified_zero_crossings": int(ticks_ver_total),
        "lyapunov_violations": int(lyap_viol),
        "lyapunov_substeps_checked": int(lyap_sub),
        "max_ep_relax_res": float(f"{max_ep_res:.3e}"),
        "max_ep_kappa": round(float(max_ep_k), 5),
        "max_hermiticity_err": float(f"{max_herm:.3e}"),
        "intact_think_ticks": int(intact_think_total),
        "intact_act_ticks": int(intact_act_total),
        "think_and_act_both_active": bool(intact_think_total > 0 and intact_act_total > 0),
    }

    return {
        "seed": int(seed),
        "invariants": invariants,
        "bessel_check": verify_bessel_accuracy() if run_unit_checks else None,
        "ep_gradcheck": run_ep_gradcheck(seed) if run_unit_checks else None,
        "bells_invariants": verify_bells_and_context_invariants() if run_unit_checks else None,
        "EG1": eg1,
        "EG2": eg2,
        "EG3": eg3,
        "EG4": eg4,
        "S_dyn": sdyn,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# ---------------------------------------------------------------------------
# Exact Nonparametric Inference & Multiplicity Control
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
            "raw_p": round(float(raw_p), 8),
            "holm_adj_p": round(float(adj), 8),
            "step_rank": rank + 1,
            "step_alpha_thresh": round(float(thresh), 8),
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
            "raw_p": round(float(raw_p), 8),
            "bh_q": round(float(q_vals[idx]), 8),
            "significant_at_0_05": bool(q_vals[idx] <= q),
        }
    return out
