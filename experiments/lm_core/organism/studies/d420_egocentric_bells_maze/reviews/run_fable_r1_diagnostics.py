"""Read-only exploratory Fable 5.2 Round-1 mechanistic dissection for d420_egocentric_bells_maze.

Zero locked files are modified. Runs matched exploratory dissections on FRESH_SEEDS [42011..42030]
(explicitly labelled exploratory post-audit diagnostics, NOT confirmatory primaries):
1. Note 1 (EG2): Separates pure in-trial odometry drift cancellation (`Intact` vs `DeadReckon_PoseReset`
   given an exact birth-frame start-pose reset on each respawn, and `DeadReckon_ZeroNoise_PoseReset`).
2. Note 2 (EG3): Isolates Two-Sheet Atlas without Slow Bells (`TwoSheet_NoSlowBells`, n_sheets=2,
   enable_slow_bells=False) vs `Intact_BellsAtlas` and `SingleSheet_NoSlowBells`.
3. Note 3 (EG4): Dissects 6-Band Phase Bells (`BellsOnly_NoLatch`, z_wc zeroed) vs Bistable Latch
   (`LatchOnly_NoBells`, bells zeroed) vs `Intact` and `BothZero`.
4. Note 5: Exercises actual organism implementation for StrikeDepression, CenteredReading,
   ContextGain, and non-uniform far-side cut-wall zero-bleed.
"""
from __future__ import annotations

import copy
import json
import math
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor
from typing import Any

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

STUDY_DIR = pathlib.Path(__file__).resolve().parent.parent
if str(STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(STUDY_DIR))

import numpy as np  # noqa: E402

import d420_engine as eng  # noqa: E402
import d420_tasks as tasks  # noqa: E402
import d420_world as world_mod  # noqa: E402


def _eval_eg2_dissect(seed: int, base_cfg: eng.D420Config, rot: float) -> dict[str, Any]:
    w_cfg = world_mod.D420WorldConfig(
        preset="slam_drift_arena",
        rotation_rad=rot,
        initial_viability=1.35,
        starvation_enabled=False,
        respawn_goal_on_capture=False,
        respawn_agent_on_goal=False,
        permute_banks=True,
        sigma_odom=0.020,
        sigma_gyro=0.058,
    )
    w_seed = seed * 10 + 2
    t1_steps = 220
    ret_steps = 110

    def _run_arm(enable_lm: bool, pose_reset_on_respawn: bool, zero_noise: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.n_sheets = 1
        cfg.enable_landmark_coupling = bool(enable_lm)
        wc = copy.deepcopy(w_cfg)
        if zero_noise:
            wc.sigma_odom = 1e-9
            wc.sigma_gyro = 1e-9
        world = world_mod.EgocentricMazeWorld(w_seed, wc)
        org = eng.EgocentricBellsOrganism(seed * 10 + 2, cfg)

        tasks._run_ticks(org, world, t1_steps, stop_on_goal=True, verify_obs_every_tick=False, measure_slam_err=True)

        world.cfg.starvation_enabled = True
        ret_score_sum = 0.0
        ret_caps_sum = 0
        ret_rms_errs: list[float] = []
        for _ in range(2, 5):
            world.respawn_at_start(jitter_pos=0.08, jitter_ang=0.45, reset_entities=True, reset_viability=True)
            org.begin_new_life(clear_fatigue=True)
            if pose_reset_on_respawn:
                bx, by = world.world_to_birth_frame(world.x, world.y)
                dhd = float(world.heading) - float(world.birth_heading)
                org.z_hd = complex(math.cos(dhd), math.sin(dhd))
                org.z_grid = np.array(
                    [
                        complex(math.cos(eng.GRID_K0 * bx), math.sin(eng.GRID_K0 * bx)),
                        complex(math.cos(eng.GRID_K0 * by), math.sin(eng.GRID_K0 * by)),
                        complex(math.cos(eng.GRID_K1 * bx), math.sin(eng.GRID_K1 * bx)),
                        complex(math.cos(eng.GRID_K1 * by), math.sin(eng.GRID_K1 * by)),
                    ],
                    dtype=np.complex128,
                )
                org._decode_grid_pose()
            rt = tasks._run_ticks(org, world, ret_steps, stop_on_goal=True, verify_obs_every_tick=False, measure_slam_err=True)
            sp = 0.40 * float(ret_steps - rt["first_capture_step"]) / float(ret_steps) if rt["goal_captures"] > 0 else 0.0
            ret_score_sum += float(rt["goal_captures"]) + sp
            ret_caps_sum += int(rt["goal_captures"])
            ret_rms_errs.append(float(rt["slam_pose_rms_err"]))
        return {
            "score": float(ret_score_sum),
            "goals": int(ret_caps_sum),
            "mean_slam_rms_err": float(np.mean(ret_rms_errs)),
        }

    return {
        "intact": _run_arm(True, False, False),
        "dead_reckon_orig": _run_arm(False, False, False),
        "dead_reckon_pose_reset": _run_arm(False, True, False),
        "dead_reckon_zero_noise_pose_reset": _run_arm(False, True, True),
    }


def _eval_eg3_dissect(seed: int, base_cfg: eng.D420Config, rot: float) -> dict[str, Any]:
    perm_rng = np.random.default_rng([20261129, 94301, int(seed)])
    perm_t = tuple(int(v) for v in perm_rng.permutation(3))
    tex_rng = np.random.default_rng([20261129, 94307, int(seed)])
    lm_bank = (
        world_mod._make_orthonormal_complex_bank(tex_rng, 24, 8),
        world_mod._make_orthonormal_complex_bank(tex_rng, 24, 8),
    )
    cfg_a = world_mod.D420WorldConfig(preset="two_room_atlas_A", rotation_rad=rot, initial_viability=1.15, starvation_enabled=True, respawn_goal_on_capture=False, respawn_agent_on_goal=False, sigma_odom=0.005, sigma_gyro=0.012)
    cfg_b = world_mod.D420WorldConfig(preset="two_room_atlas_B", rotation_rad=rot, initial_viability=1.15, starvation_enabled=True, respawn_goal_on_capture=False, respawn_agent_on_goal=False, sigma_odom=0.005, sigma_gyro=0.012)
    learn_steps = 220
    return_steps = 58

    def _run_arm(n_sheets: int, enable_slow_bells: bool) -> dict[str, Any]:
        ocfg = copy.deepcopy(base_cfg)
        ocfg.n_sheets = int(n_sheets)
        ocfg.enable_slow_bells = bool(enable_slow_bells)
        org = eng.EgocentricBellsOrganism(seed * 10 + 3, ocfg)
        w_a = world_mod.EgocentricMazeWorld(seed * 10 + 31, cfg_a, shared_bank_perm=perm_t, shared_landmark_bank=lm_bank)
        w_b = world_mod.EgocentricMazeWorld(seed * 10 + 32, cfg_b, shared_bank_perm=perm_t, shared_landmark_bank=lm_bank)

        w_a.cfg.starvation_enabled = False
        for tr in range(2):
            if tr > 0:
                w_a.respawn_at_start(jitter_pos=0.03, jitter_ang=0.15, reset_entities=True, reset_viability=True)
                org.begin_new_life(clear_fatigue=True)
            tasks._run_ticks(org, w_a, learn_steps, stop_on_goal=True, verify_obs_every_tick=False)

        w_b.cfg.starvation_enabled = False
        for _ in range(3):
            w_b.respawn_at_start(jitter_pos=0.03, jitter_ang=0.15, reset_entities=True, reset_viability=True)
            org.begin_new_life(clear_fatigue=True)
            tasks._run_ticks(org, w_b, learn_steps, stop_on_goal=True, verify_obs_every_tick=False)

        w_a.cfg.starvation_enabled = True
        ret_score = 0.0
        ret_caps = 0
        for _ in range(2):
            w_a.respawn_at_start(jitter_pos=0.03, jitter_ang=0.15, reset_entities=True, reset_viability=True)
            org.begin_new_life(clear_fatigue=True)
            r = tasks._run_ticks(org, w_a, return_steps, stop_on_goal=True, verify_obs_every_tick=False)
            sp = 0.50 * float(return_steps - r["first_capture_step"]) / float(return_steps) if r["goal_captures"] > 0 else 0.0
            ret_score += float(r["goal_captures"]) + sp - 0.40 * float(r["toxin_hits"])
            ret_caps += int(r["goal_captures"])
        return {"score": float(ret_score), "caps": int(ret_caps), "switches": int(org.sheet_switch_count)}

    return {
        "intact": _run_arm(2, True),
        "two_sheet_no_slow_bells": _run_arm(2, False),
        "single_sheet": _run_arm(1, False),
    }


def _eval_eg4_dissect(seed: int, base_cfg: eng.D420Config, rot: float) -> dict[str, Any]:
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

    tex_rng = np.random.default_rng([20261129, 94401, int(seed)])
    lm_bank = (
        world_mod._make_orthonormal_complex_bank(tex_rng, 24, 8),
        world_mod._make_orthonormal_complex_bank(tex_rng, 24, 8),
    )
    cue_rng = np.random.default_rng([20261129, 94407, int(seed)])
    cue_bank = world_mod._make_orthonormal_complex_bank(cue_rng, 4, 8)
    max_trial_steps = 85

    def _run_arm(mode: str) -> dict[str, Any]:
        ocfg = copy.deepcopy(base_cfg)
        ocfg.n_sheets = 1
        ocfg.ep_enabled = (mode != "ep_off")
        ocfg.wave_substeps_act = 22
        ocfg.wave_substeps_think = 40
        org = eng.EgocentricBellsOrganism(seed * 10 + 4, ocfg)

        post_acq_correct = 0
        post_rev_correct = 0
        for tr_idx, cue_id in enumerate(cue_seq):
            is_rev = tr_idx >= 12
            correct_arm = (1 - int(cue_id)) if is_rev else int(cue_id)
            w_cfg = world_mod.D420WorldConfig(
                preset="history_t_maze",
                rotation_rad=rot,
                initial_viability=1.00,
                starvation_enabled=True,
                t_maze_cue_id=int(cue_id),
                t_maze_correct_arm=int(correct_arm),
                sigma_odom=0.004,
                sigma_gyro=0.010,
            )
            world = world_mod.EgocentricMazeWorld(
                seed * 100 + 40 + tr_idx,
                w_cfg,
                shared_landmark_bank=lm_bank,
                shared_cue_bank=cue_bank,
            )
            org.begin_new_t_maze_trial()
            org.z_hd = 1.0 + 0.0j
            org.z_grid = np.ones(4, dtype=np.complex128)
            org._decode_grid_pose()

            zeroed_flag = False
            for _ in range(max_trial_steps):
                if world.t_maze_choice is not None or world.starved:
                    break
                if mode == "both_zero" and not zeroed_flag:
                    _, v_loc = world.local_t_maze_coords()
                    if world.step_count >= int(world.cfg.t_maze_distractor_end) and v_loc >= -0.05:
                        org.zero_bells_and_wc_now()
                        zeroed_flag = True
                elif mode == "bells_only_no_latch":
                    org.z_wc.fill(0.0)
                elif mode == "latch_only_no_bells":
                    org.bell_still.fill(0.0)
                    org.bell_phase.fill(0.0)
                obs = world.observe()
                dec = org.step(obs)
                if mode == "bells_only_no_latch":
                    org.z_wc.fill(0.0)
                elif mode == "latch_only_no_bells":
                    org.bell_still.fill(0.0)
                    org.bell_phase.fill(0.0)
                cons = world.apply_action(dec)
                org.observe_consequence(cons)

            if world.t_maze_choice is not None and world.t_maze_correct:
                if 4 <= tr_idx < 12:
                    post_acq_correct += 1
                elif 16 <= tr_idx < 24:
                    post_rev_correct += 1

        return {
            "balanced_acc": float(post_acq_correct + post_rev_correct) / 16.0,
            "post_acq_acc": float(post_acq_correct) / 8.0,
            "post_rev_acc": float(post_rev_correct) / 8.0,
        }

    return {
        "intact": _run_arm("intact"),
        "bells_only_no_latch": _run_arm("bells_only_no_latch"),
        "latch_only_no_bells": _run_arm("latch_only_no_bells"),
        "both_zero": _run_arm("both_zero"),
        "ep_off": _run_arm("ep_off"),
    }


def _worker(seed: int) -> dict[str, Any]:
    cfg = eng.D420Config()
    _, r2, r3, r4, _ = tasks._seed_rotations(seed)
    return {
        "seed": seed,
        "eg2": _eval_eg2_dissect(seed, cfg, r2),
        "eg3": _eval_eg3_dissect(seed, cfg, r3),
        "eg4": _eval_eg4_dissect(seed, cfg, r4),
    }


def _nonvacuous_impl_checks() -> dict[str, Any]:
    cfg = eng.D420Config()
    org = eng.EgocentricBellsOrganism(42011, cfg)
    for step in range(40):
        z_lm = np.zeros(16, dtype=np.complex128)
        cued = np.zeros(8, dtype=np.complex128)
        z_lm[0] = 1.0 + 0.0j
        if step % 10 == 0:
            z_lm[1] = 1.0 + 0.0j
        org._update_phase_bells_and_wc(z_lm, cued)
    dep_freq = float(org.dep_res[0])
    dep_rare = float(org.dep_res[1])

    G = 12
    psi = np.full((G, G), 0.1, dtype=np.float64)
    for i in range(6, G):
        for j in range(G):
            psi[i, j] = 1000.0 * (1.0 + 0.8 * (i - 5))
    fat = np.zeros((G, G), dtype=np.float64)
    gx = np.ones((G - 1, G), dtype=np.float64)
    gy = np.ones((G, G - 1), dtype=np.float64)
    gx[5, :] = 0.0
    dx = 2.0 / float(G)
    px = -1.0 + 5.85 * dx
    py = 0.0
    grad_cut = eng._nb_bond_weighted_grad(psi, fat, gx, gy, 0.0, px, py, 1.0)
    gx_rt = gx.copy()
    gx_rt[5, :] = 1e-6
    grad_rt = eng._nb_bond_weighted_grad(psi, fat, gx_rt, gy, 0.0, px, py, 1.0)
    gx_open = np.ones((G - 1, G), dtype=np.float64)
    grad_open = eng._nb_bond_weighted_grad(psi, fat, gx_open, gy, 0.0, px, py, 1.0)
    return {
        "impl_strike_dep_frequent": round(dep_freq, 6),
        "impl_strike_dep_rare": round(dep_rare, 6),
        "impl_rare_louder_than_freq": bool(dep_rare > dep_freq),
        "nonuniform_far_grad_cut_exact0": [float(grad_cut[0]), float(grad_cut[1])],
        "nonuniform_far_grad_runtime_1e6": [float(grad_rt[0]), float(grad_rt[1])],
        "nonuniform_far_grad_open": [float(grad_open[0]), float(grad_open[1])],
    }


def main() -> None:
    impl_chk = _nonvacuous_impl_checks()
    seeds = list(range(42011, 42031))
    with ProcessPoolExecutor(max_workers=6) as ex:
        rows = list(ex.map(_worker, seeds))

    def _summ(vals: list[float]) -> dict[str, Any]:
        s = tasks.summarize_paired_diffs(vals, "positive")
        return {
            "mean": round(float(s["mean_diff"]), 4),
            "sd": round(float(s["sd_diff_ddof1"]), 4),
            "wins": int(s["wins"]),
            "ties": int(s["ties"]),
            "losses": int(s["losses"]),
            "wilcoxon_p": float(s["exact_wilcoxon_p_exact"]),
        }

    out = {
        "cohort": "exploratory_fable_r1_dissection_on_fresh_seeds_42011_42030",
        "eg2_dissection": {
            "intact_mean_score": round(float(np.mean([r["eg2"]["intact"]["score"] for r in rows])), 4),
            "dead_reckon_orig_mean_score": round(float(np.mean([r["eg2"]["dead_reckon_orig"]["score"] for r in rows])), 4),
            "dead_reckon_pose_reset_mean_score": round(float(np.mean([r["eg2"]["dead_reckon_pose_reset"]["score"] for r in rows])), 4),
            "dead_reckon_zero_noise_pose_reset_mean_score": round(float(np.mean([r["eg2"]["dead_reckon_zero_noise_pose_reset"]["score"] for r in rows])), 4),
            "intact_mean_goals": round(float(np.mean([r["eg2"]["intact"]["goals"] for r in rows])), 3),
            "dead_reckon_pose_reset_mean_goals": round(float(np.mean([r["eg2"]["dead_reckon_pose_reset"]["goals"] for r in rows])), 3),
            "intact_mean_pose_err": round(float(np.mean([r["eg2"]["intact"]["mean_slam_rms_err"] for r in rows])), 4),
            "dead_reckon_pose_reset_mean_pose_err": round(float(np.mean([r["eg2"]["dead_reckon_pose_reset"]["mean_slam_rms_err"] for r in rows])), 4),
            "Intact_vs_DeadReckonPoseReset_score": _summ([r["eg2"]["intact"]["score"] - r["eg2"]["dead_reckon_pose_reset"]["score"] for r in rows]),
            "Intact_vs_DeadReckonPoseReset_pose_err_reduction": _summ([r["eg2"]["dead_reckon_pose_reset"]["mean_slam_rms_err"] - r["eg2"]["intact"]["mean_slam_rms_err"] for r in rows]),
            "Intact_vs_ZeroNoisePoseReset_score": _summ([r["eg2"]["intact"]["score"] - r["eg2"]["dead_reckon_zero_noise_pose_reset"]["score"] for r in rows]),
        },
        "eg3_dissection": {
            "intact_mean_score": round(float(np.mean([r["eg3"]["intact"]["score"] for r in rows])), 4),
            "two_sheet_no_slow_bells_mean_score": round(float(np.mean([r["eg3"]["two_sheet_no_slow_bells"]["score"] for r in rows])), 4),
            "single_sheet_mean_score": round(float(np.mean([r["eg3"]["single_sheet"]["score"] for r in rows])), 4),
            "Intact_vs_TwoSheetNoSlowBells": _summ([r["eg3"]["intact"]["score"] - r["eg3"]["two_sheet_no_slow_bells"]["score"] for r in rows]),
            "TwoSheetNoSlowBells_vs_SingleSheet": _summ([r["eg3"]["two_sheet_no_slow_bells"]["score"] - r["eg3"]["single_sheet"]["score"] for r in rows]),
        },
        "eg4_dissection": {
            "intact_mean_acc": round(float(np.mean([r["eg4"]["intact"]["balanced_acc"] for r in rows])), 4),
            "bells_only_no_latch_mean_acc": round(float(np.mean([r["eg4"]["bells_only_no_latch"]["balanced_acc"] for r in rows])), 4),
            "latch_only_no_bells_mean_acc": round(float(np.mean([r["eg4"]["latch_only_no_bells"]["balanced_acc"] for r in rows])), 4),
            "both_zero_mean_acc": round(float(np.mean([r["eg4"]["both_zero"]["balanced_acc"] for r in rows])), 4),
            "ep_off_mean_acc": round(float(np.mean([r["eg4"]["ep_off"]["balanced_acc"] for r in rows])), 4),
            "BellsOnly_vs_BothZero": _summ([r["eg4"]["bells_only_no_latch"]["balanced_acc"] - r["eg4"]["both_zero"]["balanced_acc"] for r in rows]),
            "LatchOnly_vs_BothZero": _summ([r["eg4"]["latch_only_no_bells"]["balanced_acc"] - r["eg4"]["both_zero"]["balanced_acc"] for r in rows]),
            "Intact_vs_LatchOnly": _summ([r["eg4"]["intact"]["balanced_acc"] - r["eg4"]["latch_only_no_bells"]["balanced_acc"] for r in rows]),
            "Intact_vs_BellsOnly": _summ([r["eg4"]["intact"]["balanced_acc"] - r["eg4"]["bells_only_no_latch"]["balanced_acc"] for r in rows]),
        },
        "nonvacuous_impl_checks": impl_chk,
    }
    out_path = STUDY_DIR / "reviews/fable_r1_diagnostics.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
