"""
Stage 4B Preregistered Confirmatory Maze Benchmarks & Exact Inference (`d419_maze_tasks.py`).

Implements the 5 preregistered primary confirmatory contrasts (`m = 5`, Holm-Bonferroni `alpha = 0.05`)
paired on identical rotated continuous 2D mazes, identical whisker sensors, identical metabolic
economics (`Think = -0.0025`, `Act = -0.0120`, `Goal = +0.40`, `Nutrient = +0.28`, `Toxin = -0.35`),
and ZERO oracle wall access:
  1. `MZ1_UCup_Intact_vs_Reactive`: U-Cup dead-end trap escape (`Intact_WaveMaze` vs `Reactive_NoWave`)
  2. `MZ2a_Labyrinth_Intact_vs_Reactive`: Multi-turn labyrinth survival (`Intact_WaveMaze` vs `Reactive_NoWave`)
  3. `MZ2b_Labyrinth_Intact_vs_FrozenMap`: Causal whisker bond cutting (`Intact_WaveMaze` vs `FrozenMap_NoWallLearning`)
  4. `MZ3_Shortcut_Intact_vs_NoRegrowth`: Tolman dynamic shortcut insight (`Intact_DynamicMap` vs `NoRegrowth_StaticMap`)
  5. `MZ4_MemoryTMaze_Intact_vs_WCZero`: Delayed-match-to-sample Memory T-Maze (`Intact_WC_Latch` vs `MidCorridor_WCZero`)

Plus secondary mechanistic ablations (`NoFatigue_Wave` on MZ2, `Passive_NoLatch` on MZ4,
capture rates, path lengths, survival ticks, T-maze accuracy), exact `2^n` DP Wilcoxon signed-rank,
exact binomial sign test, exact `2^n` sign-flip permutation, Student-t CI95, deterministic bootstrap
CI95 (`B = 20,000`), leave-one-seed-out (LOO), Holm-Bonferroni (`m = 5`), and BH-FDR (`q = 0.05`).

Zero AI/ML libraries, zero graph-search algorithms, zero bare `assert` statements.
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

from d419_maze_engine import (  # noqa: E402
    D419Config,
    ResonantMazeOrganism,
    run_ep_gradcheck,
    verify_bessel_accuracy,
)
from d419_maze_world import (  # noqa: E402
    D419WorldConfig,
    MazePetriDishWorld,
    _require,
    verify_zero_oracle_obs,
)

DEV_SEEDS: list[int] = [41901, 41902, 41903]
FRESH_SEEDS: list[int] = list(range(41911, 41931))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("MZ1_UCup_Intact_vs_Reactive", "MZ1", "positive"),
    ("MZ2a_Labyrinth_Intact_vs_Reactive", "MZ2a", "positive"),
    ("MZ2b_Labyrinth_Intact_vs_FrozenMap", "MZ2b", "positive"),
    ("MZ3_Shortcut_Intact_vs_NoRegrowth", "MZ3", "positive"),
    ("MZ4_MemoryTMaze_Intact_vs_WCZero", "MZ4", "positive"),
)


def _seed_rotations(seed: int) -> tuple[float, float, float, float]:
    """Deterministic per-seed continuous maze orientations eliminating grid-axis bias."""
    rng = np.random.default_rng([20261129, 55109, int(seed)])
    vals = rng.uniform(0.0, 2.0 * math.pi, size=4)
    return float(vals[0]), float(vals[1]), float(vals[2]), float(vals[3])


def _run_episode(
    org: ResonantMazeOrganism,
    world: MazePetriDishWorld,
    max_steps: int,
    *,
    stop_on_goal: bool = False,
    stop_on_t_choice: bool = False,
    wc_zero_at_stem_v: float | None = None,
    check_obs_once: bool = False,
) -> dict[str, Any]:
    obs_receipt: dict[str, Any] | None = None
    wc_zeroed_flag = False
    for t in range(max_steps):
        if world.starved:
            break
        if stop_on_goal and world.goal_captures >= 1:
            break
        if stop_on_t_choice and world.t_maze_choice is not None:
            break
        if wc_zero_at_stem_v is not None and (not wc_zeroed_flag):
            if world.step_count >= int(world.cfg.t_maze_distractor_end) and world.local_t_maze_stem_v() >= float(wc_zero_at_stem_v):
                org.wc_ablation_zero = True
                org.zero_wc_now()
                wc_zeroed_flag = True
        obs = world.observe()
        if check_obs_once and t == 0:
            obs_receipt = verify_zero_oracle_obs(obs)
        dec = org.step(obs)
        cons = world.apply_action(dec)
        org.observe_consequence(cons)

    mean_cap_path = (
        float(np.mean(world.capture_path_lengths))
        if world.capture_path_lengths
        else float(world.path_length_total)
    )
    return {
        "steps_run": int(world.step_count),
        "terminal_viability": round(float(world.viability), 6),
        "unclamped_net_viability": round(float(world.unclamped_net_viability), 6),
        "goal_captures": int(world.goal_captures),
        "nutrient_captures": int(world.nutrient_captures),
        "toxin_hits": int(world.toxin_hits),
        "starved": bool(world.starved),
        "think_ticks": int(world.think_ticks),
        "act_ticks": int(world.act_ticks),
        "path_length_total": round(float(world.path_length_total), 5),
        "mean_path_per_capture": round(mean_cap_path, 5),
        "first_capture_step": int(world.capture_steps[0]) if world.capture_steps else int(max_steps),
        "t_maze_choice": world.t_maze_choice,
        "t_maze_correct": world.t_maze_correct,
        "wc_zeroed_triggered": bool(wc_zeroed_flag),
        "lyapunov_violations": int(org.lyapunov_violations),
        "lyapunov_substeps_checked": int(org.lyapunov_substeps_checked),
        "max_ep_relax_res": float(org.max_ep_relax_res),
        "max_ep_kappa": float(org.max_ep_kappa),
        "max_hermiticity_err": float(org.max_hermiticity_err),
        "ep_updates_count": int(org.ep_updates_count),
        "bond_cut_l1": round(float(org.total_bond_cut_l1), 4),
        "bond_grow_l1": round(float(org.total_bond_grow_l1), 4),
        "obs_receipt": obs_receipt,
    }


# ---------------------------------------------------------------------------
# MZ1: U-Cup Dead-End Trap Escape & Detour
# ---------------------------------------------------------------------------
def eval_mz1_ucup(seed: int, base_cfg: D419Config, rot: float) -> dict[str, Any]:
    w_cfg = D419WorldConfig(
        preset="u_cup",
        rotation_rad=rot,
        initial_viability=1.0,
        starvation_enabled=True,
        respawn_goal_on_capture=False,
    )
    w_seed = seed * 10 + 1
    max_steps = 180

    cfg_intact = copy.deepcopy(base_cfg)
    org_i = ResonantMazeOrganism(seed * 10 + 1, cfg_intact)
    world_i = MazePetriDishWorld(w_seed, w_cfg)
    res_i = _run_episode(org_i, world_i, max_steps, stop_on_goal=True, check_obs_once=True)

    cfg_react = copy.deepcopy(base_cfg)
    cfg_react.use_wave_map = False
    org_r = ResonantMazeOrganism(seed * 10 + 1, cfg_react)
    world_r = MazePetriDishWorld(w_seed, w_cfg)
    res_r = _run_episode(org_r, world_r, max_steps, stop_on_goal=True)

    return {
        "rotation_rad": round(float(rot), 5),
        "intact": res_i,
        "reactive": res_r,
    }


# ---------------------------------------------------------------------------
# MZ2: Multi-Turn Continuous Labyrinth + Metabolic Survival (MZ2a & MZ2b + NoFatigue)
# ---------------------------------------------------------------------------
def eval_mz2_labyrinth(seed: int, base_cfg: D419Config, rot: float) -> dict[str, Any]:
    w_cfg = D419WorldConfig(
        preset="labyrinth",
        rotation_rad=rot,
        initial_viability=1.15,
        starvation_enabled=True,
        respawn_goal_on_capture=True,
        respawn_nutrients_on_goal=True,
    )
    w_seed = seed * 10 + 2
    max_steps = 360

    def _run_arm(cfg_mod: D419Config, check_obs: bool = False) -> dict[str, Any]:
        org = ResonantMazeOrganism(seed * 10 + 2, cfg_mod)
        world = MazePetriDishWorld(w_seed, w_cfg)
        return _run_episode(org, world, max_steps, check_obs_once=check_obs)

    cfg_intact = copy.deepcopy(base_cfg)
    cfg_react = copy.deepcopy(base_cfg)
    cfg_react.use_wave_map = False

    cfg_frozen = copy.deepcopy(base_cfg)
    cfg_frozen.enable_bond_cutting = False
    cfg_frozen.enable_bond_regrowth = False

    cfg_nofat = copy.deepcopy(base_cfg)
    cfg_nofat.enable_fatigue = False

    return {
        "rotation_rad": round(float(rot), 5),
        "intact": _run_arm(cfg_intact, check_obs=True),
        "reactive": _run_arm(cfg_react),
        "frozen_map": _run_arm(cfg_frozen),
        "no_fatigue": _run_arm(cfg_nofat),
    }


# ---------------------------------------------------------------------------
# MZ3: Tolman Dynamic Wall-Edit & Shortcut Insight (Twin-Fork After Phase 1!)
# ---------------------------------------------------------------------------
def eval_mz3_shortcut(seed: int, base_cfg: D419Config, rot: float) -> dict[str, Any]:
    w_cfg = D419WorldConfig(
        preset="shortcut_arena",
        rotation_rad=rot,
        initial_viability=1.20,
        starvation_enabled=False,  # Phase 1 maps the closed barrier cleanly
        respawn_goal_on_capture=True,
        respawn_nutrients_on_goal=True,
    )
    w_seed = seed * 10 + 3
    p1_max_steps = 180
    p2_steps = 200

    # Shared Phase 1: map closed central gate and complete 2 long-detour captures
    org_p1 = ResonantMazeOrganism(seed * 10 + 3, copy.deepcopy(base_cfg))
    world_p1 = MazePetriDishWorld(w_seed, w_cfg)
    obs_receipt = verify_zero_oracle_obs(world_p1.observe())
    for _ in range(p1_max_steps):
        if world_p1.goal_captures >= 2:
            break
        obs = world_p1.observe()
        dec = org_p1.step(obs)
        cons = world_p1.apply_action(dec)
        org_p1.observe_consequence(cons)

    p1_summary = {
        "steps_run": int(world_p1.step_count),
        "goal_captures": int(world_p1.goal_captures),
        "mean_path_per_capture": round(
            float(np.mean(world_p1.capture_path_lengths)) if world_p1.capture_path_lengths else float(world_p1.path_length_total),
            5,
        ),
        "bond_cut_l1": round(float(org_p1.total_bond_cut_l1), 4),
    }

    # Twin-Fork into Phase 2 with BIT-EXACT identical post-Phase-1 map, state, and RNG!
    def _run_phase2(allow_regrowth: bool) -> dict[str, Any]:
        org2 = copy.deepcopy(org_p1)
        org2.cfg.enable_bond_regrowth = bool(allow_regrowth)
        org2.total_bond_grow_l1 = 0.0

        w2 = copy.deepcopy(world_p1)
        w2.cfg.starvation_enabled = True
        w2.viability = 1.20
        w2.unclamped_net_viability = 0.0
        w2.starved = False
        w2.step_count = 0
        w2.goal_captures = 0
        w2.nutrient_captures = 0
        w2.toxin_hits = 0
        w2.think_ticks = 0
        w2.act_ticks = 0
        w2.path_length_total = 0.0
        w2.path_since_last_goal = 0.0
        w2.capture_path_lengths = []
        w2.capture_steps = []
        # Dynamic physical world edit: open the central shortcut gate with ZERO oracle signal!
        gate_opened = w2.open_shortcut_gate()
        _require(gate_opened, "Shortcut gate failed to open in MZ3 Phase 2")
        return _run_episode(org2, w2, p2_steps)

    return {
        "rotation_rad": round(float(rot), 5),
        "obs_receipt": obs_receipt,
        "phase1": p1_summary,
        "intact_p2": _run_phase2(True),
        "no_regrowth_p2": _run_phase2(False),
    }


# ---------------------------------------------------------------------------
# MZ4: Delayed-Match-to-Sample Memory T-Maze (`wc` Bistable Latch)
# ---------------------------------------------------------------------------
def eval_mz4_memory_tmaze(seed: int, base_cfg: D419Config, rot: float) -> dict[str, Any]:
    # 6 balanced trials per seed (3 Arm A, 3 Arm B) in deterministic per-seed order
    rng_ord = np.random.default_rng([20261129, 61907, int(seed)])
    cued_arms = [0, 0, 0, 1, 1, 1]
    rng_ord.shuffle(cued_arms)
    max_trial_steps = 110

    def _run_arm(cfg_mod: D419Config, *, wc_zero_v: float | None = None, check_obs: bool = False) -> dict[str, Any]:
        total_net_v = 0.0
        n_correct = 0
        n_resolved = 0
        n_wc_zeroed = 0
        lyap_viol = 0
        lyap_sub = 0
        max_ep_res = 0.0
        max_ep_k = 0.0
        max_herm = 0.0
        ep_cnt = 0
        think_sum = 0
        act_sum = 0
        obs_rec: dict[str, Any] | None = None

        for tr_idx, cued in enumerate(cued_arms):
            w_cfg = D419WorldConfig(
                preset="memory_t_maze",
                rotation_rad=rot,
                initial_viability=1.0,
                starvation_enabled=True,
                respawn_goal_on_capture=False,
                t_maze_cued_arm=int(cued),
            )
            org = ResonantMazeOrganism(seed * 100 + 40 + tr_idx, copy.deepcopy(cfg_mod))
            world = MazePetriDishWorld(seed * 100 + 40 + tr_idx, w_cfg)
            r = _run_episode(
                org, world, max_trial_steps,
                stop_on_t_choice=True,
                wc_zero_at_stem_v=wc_zero_v,
                check_obs_once=(check_obs and tr_idx == 0),
            )
            if r["obs_receipt"] is not None:
                obs_rec = r["obs_receipt"]
            total_net_v += float(r["unclamped_net_viability"])
            if r["t_maze_choice"] is not None:
                n_resolved += 1
                if r["t_maze_correct"]:
                    n_correct += 1
            if r["wc_zeroed_triggered"]:
                n_wc_zeroed += 1
            lyap_viol += int(r["lyapunov_violations"])
            lyap_sub += int(r["lyapunov_substeps_checked"])
            max_ep_res = max(max_ep_res, float(r["max_ep_relax_res"]))
            max_ep_k = max(max_ep_k, float(r["max_ep_kappa"]))
            max_herm = max(max_herm, float(r["max_hermiticity_err"]))
            ep_cnt += int(r["ep_updates_count"])
            think_sum += int(r["think_ticks"])
            act_sum += int(r["act_ticks"])

        acc = float(n_correct) / float(len(cued_arms))
        return {
            "n_trials": len(cued_arms),
            "n_resolved": n_resolved,
            "n_correct": n_correct,
            "accuracy": round(acc, 6),
            "total_net_viability": round(total_net_v, 6),
            "n_wc_zeroed": n_wc_zeroed,
            "think_ticks": think_sum,
            "act_ticks": act_sum,
            "lyapunov_violations": lyap_viol,
            "lyapunov_substeps_checked": lyap_sub,
            "max_ep_relax_res": max_ep_res,
            "max_ep_kappa": max_ep_k,
            "max_hermiticity_err": max_herm,
            "ep_updates_count": ep_cnt,
            "obs_receipt": obs_rec,
        }

    cfg_intact = copy.deepcopy(base_cfg)
    cfg_passive = copy.deepcopy(base_cfg)
    cfg_passive.wc_well = 0.0

    return {
        "rotation_rad": round(float(rot), 5),
        "cued_arms": [int(c) for c in cued_arms],
        "intact": _run_arm(cfg_intact, check_obs=True),
        "midcorridor_wczero": _run_arm(cfg_intact, wc_zero_v=-0.35),
        "passive_nolatch": _run_arm(cfg_passive),
    }


# ---------------------------------------------------------------------------
# Full Single-Seed Evaluation
# ---------------------------------------------------------------------------
def evaluate_single_seed(seed: int, base_cfg: D419Config, *, run_gradcheck: bool = False) -> dict[str, Any]:
    rot1, rot2, rot3, rot4 = _seed_rotations(seed)
    mz1 = eval_mz1_ucup(seed, base_cfg, rot1)
    mz2 = eval_mz2_labyrinth(seed, base_cfg, rot2)
    mz3 = eval_mz3_shortcut(seed, base_cfg, rot3)
    mz4 = eval_mz4_memory_tmaze(seed, base_cfg, rot4)

    # Aggregate genuinely measured runtime invariants across all arms of this seed
    arm_recs = [
        mz1["intact"], mz1["reactive"],
        mz2["intact"], mz2["reactive"], mz2["frozen_map"], mz2["no_fatigue"],
        mz3["intact_p2"], mz3["no_regrowth_p2"],
        mz4["intact"], mz4["midcorridor_wczero"], mz4["passive_nolatch"],
    ]
    lyap_viol = sum(int(a["lyapunov_violations"]) for a in arm_recs)
    lyap_sub = sum(int(a["lyapunov_substeps_checked"]) for a in arm_recs)
    max_ep_res = max(float(a["max_ep_relax_res"]) for a in arm_recs)
    max_ep_k = max(float(a["max_ep_kappa"]) for a in arm_recs)
    max_herm = max(float(a["max_hermiticity_err"]) for a in arm_recs)
    ep_updates = sum(int(a["ep_updates_count"]) for a in arm_recs)
    intact_think_total = (
        int(mz1["intact"]["think_ticks"])
        + int(mz2["intact"]["think_ticks"])
        + int(mz3["intact_p2"]["think_ticks"])
        + int(mz4["intact"]["think_ticks"])
    )
    intact_act_total = (
        int(mz1["intact"]["act_ticks"])
        + int(mz2["intact"]["act_ticks"])
        + int(mz3["intact_p2"]["act_ticks"])
        + int(mz4["intact"]["act_ticks"])
    )
    obs_checks = [
        mz1["intact"]["obs_receipt"],
        mz2["intact"]["obs_receipt"],
        mz3["obs_receipt"],
        mz4["intact"]["obs_receipt"],
    ]
    zero_oracle_ok = all(isinstance(r, dict) and bool(r.get("verified")) for r in obs_checks)

    contrasts = {
        "MZ1_UCup_Intact_vs_Reactive": round(
            float(mz1["intact"]["terminal_viability"]) - float(mz1["reactive"]["terminal_viability"]), 6
        ),
        "MZ2a_Labyrinth_Intact_vs_Reactive": round(
            float(mz2["intact"]["unclamped_net_viability"]) - float(mz2["reactive"]["unclamped_net_viability"]), 6
        ),
        "MZ2b_Labyrinth_Intact_vs_FrozenMap": round(
            float(mz2["intact"]["unclamped_net_viability"]) - float(mz2["frozen_map"]["unclamped_net_viability"]), 6
        ),
        "MZ3_Shortcut_Intact_vs_NoRegrowth": round(
            float(mz3["intact_p2"]["unclamped_net_viability"]) - float(mz3["no_regrowth_p2"]["unclamped_net_viability"]), 6
        ),
        "MZ4_MemoryTMaze_Intact_vs_WCZero": round(
            float(mz4["intact"]["total_net_viability"]) - float(mz4["midcorridor_wczero"]["total_net_viability"]), 6
        ),
    }

    secondary_contrasts = {
        "S1_MZ1_CaptureRate_Intact_vs_Reactive": round(
            float(mz1["intact"]["goal_captures"]) - float(mz1["reactive"]["goal_captures"]), 6
        ),
        "S2_MZ1_StepsSaved_Reactive_minus_Intact": round(
            float(mz1["reactive"]["first_capture_step"]) - float(mz1["intact"]["first_capture_step"]), 6
        ),
        "S3_MZ2_GoalCaptures_Intact_vs_Reactive": round(
            float(mz2["intact"]["goal_captures"]) - float(mz2["reactive"]["goal_captures"]), 6
        ),
        "S4_MZ2_GoalCaptures_Intact_vs_FrozenMap": round(
            float(mz2["intact"]["goal_captures"]) - float(mz2["frozen_map"]["goal_captures"]), 6
        ),
        "S5_MZ2_NetV_Intact_vs_NoFatigue": round(
            float(mz2["intact"]["unclamped_net_viability"]) - float(mz2["no_fatigue"]["unclamped_net_viability"]), 6
        ),
        "S6_MZ3_GoalCaptures_Intact_vs_NoRegrowth": round(
            float(mz3["intact_p2"]["goal_captures"]) - float(mz3["no_regrowth_p2"]["goal_captures"]), 6
        ),
        "S7_MZ3_PathReduction_NoRegrowth_minus_Intact": round(
            float(mz3["no_regrowth_p2"]["mean_path_per_capture"]) - float(mz3["intact_p2"]["mean_path_per_capture"]), 6
        ),
        "S8_MZ4_Accuracy_Intact_vs_WCZero": round(
            float(mz4["intact"]["accuracy"]) - float(mz4["midcorridor_wczero"]["accuracy"]), 6
        ),
        "S9_MZ4_NetV_Intact_vs_PassiveNoLatch": round(
            float(mz4["intact"]["total_net_viability"]) - float(mz4["passive_nolatch"]["total_net_viability"]), 6
        ),
        "S10_MZ4_Accuracy_Intact_vs_PassiveNoLatch": round(
            float(mz4["intact"]["accuracy"]) - float(mz4["passive_nolatch"]["accuracy"]), 6
        ),
    }

    invariants = {
        "zero_oracle_obs_ok": bool(zero_oracle_ok),
        "lyapunov_violations": int(lyap_viol),
        "lyapunov_substeps_checked": int(lyap_sub),
        "max_ep_relax_res": float(f"{max_ep_res:.3e}"),
        "max_ep_kappa": round(float(max_ep_k), 5),
        "max_hermiticity_err": float(f"{max_herm:.3e}"),
        "ep_updates_count": int(ep_updates),
        "intact_think_ticks": int(intact_think_total),
        "intact_act_ticks": int(intact_act_total),
        "think_and_act_both_active": bool(intact_think_total > 0 and intact_act_total > 0),
    }

    return {
        "seed": int(seed),
        "invariants": invariants,
        "bessel_check": verify_bessel_accuracy() if run_gradcheck else None,
        "ep_gradcheck": run_ep_gradcheck(seed) if run_gradcheck else None,
        "MZ1": mz1,
        "MZ2": mz2,
        "MZ3": mz3,
        "MZ4": mz4,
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
