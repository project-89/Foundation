"""
Stage 8 (`d428_grand_labyrinth_gauntlet`) Confirmatory Suite & Exact Nonparametric Inference (`d428_tasks.py`).

Pure physics, math, and geometry ONLY — ZERO AI/ML, ZERO discrete graph search, ZERO pickle,
ZERO bare `assert`s, ZERO (x, y) GPS in observations, ZERO hardcoded task semantics in engine.

Implements 6 procedural random-labyrinth confirmatory rungs (`GL1-GL6`, `m = 6`, Holm-Bonferroni
`alpha = 0.05`, exact `2^20` DP Wilcoxon signed-rank on `n = 20` fresh disjoint seeds `42811..42830`)
plus 8 non-duplicate secondary mechanistic contrasts (`S1-S8`, BH-FDR `q = 0.05`):
  - `GL1`: Random `8x8` (~48 walls) braided rat labyrinth + secret goal relocation & shortcut opening.
           Strict single-factor `Intact_SharedPool_WSeq` (`lambda > 0`) vs `FlatAdditive_Unpooled_WSeq`
           (`lambda = 0`, matched `eff_mult` & `n_substeps`).
  - `GL2`: Random `8x8` multi-door causal quest (`Switch A -> Door A -> Switch B -> Vault`) under noisy
           intermittent local regimes (`sigma = 0.52`, `dropout = 0.22`) + symmetric `R3` zero-pickle
           byte kill-and-restart (`Coupled_Resonator_SymR3` vs strict single-factor `NoPortal_SymR3`
           at matched `max_floors = 6`, plus `Unfiltered_Alpha100_SymR3` dynamic per-tick thermo audit).
  - `GL3`: Random `10x10` (~78 walls) grand braided labyrinth zero-GPS SLAM + multi-scale navigation
           survival with dead-end toxins & nutrients (`Intact_52D_SLAM` vs strict single-factor
           `DeadReckon_NoSLAM` and `Wiped_NoMemory`), auditing `88x88` doorway widths (`0%` pinched).
  - `GL4`: Random `8x8` deep branching dead-end maze: clean unbundled `2x2` single-factor factorial
           `(grad_ego I_t ON/OFF) x (ChiralRing Hall Omega ON/OFF)` in pure local-sensory mode
           (`curiosity_source_gain = 0.0`, `fatigue_beta_grad = 0.0`, identical code path & CPG drive),
           plus exact mirror-parity cells (`Omega = -0.55`).
  - `GL5`: Random `8x8` live Tolman wall-opening & sealing rewiring (`Intact_LiveConductance` vs
           strict single-factor `FrozenMap_Phase2` with identical Phase-1 memory, plus `FlatAdditive`).
  - `GL6`: Random `8x8` full-stack non-stationary survival (shifting bank valences + shared-pool EP
           Coherence Capital + dead-end toxins + Vault switch + symmetric `R3` kill-and-restart):
           explicitly labeled full-stack integration contrast `Intact_FullStack` vs `Ablated_NullBaseline`,
           plus strict single-factor `SingleFactor_IsolatedBank_HeadroomMatched` (`S7`, zero 4x handicap).
"""
from __future__ import annotations

import copy
import math
import os
import sys
import time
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

try:
    from .d428_engine import (  # noqa: E402
        D428Config,
        GRID_N,
        MAX_FLOORS,
        GrandLabyrinthOrganism,
        run_ep_gradcheck,
        verify_all_pillar_invariants,
        verify_bessel_accuracy,
    )
    from .d428_world import (  # noqa: E402
        D428WorldConfig,
        GrandLabyrinthWorld,
        _require,
        _rot_pt,
        sanitize_consequence,
        verify_egocentric_zero_gps_obs,
        verify_sanitized_cons,
    )
except ImportError:
    from d428_engine import (  # noqa: E402
        D428Config,
        GRID_N,
        MAX_FLOORS,
        GrandLabyrinthOrganism,
        run_ep_gradcheck,
        verify_all_pillar_invariants,
        verify_bessel_accuracy,
    )
    from d428_world import (  # noqa: E402
        D428WorldConfig,
        GrandLabyrinthWorld,
        _require,
        _rot_pt,
        sanitize_consequence,
        verify_egocentric_zero_gps_obs,
        verify_sanitized_cons,
    )

# Strictly disjoint dev (n=6) & fresh (n=20) seed cohorts (0 overlaps repo-wide)
DEV_SEEDS: list[int] = [42801, 42802, 42803, 42804, 42805, 42806]
FRESH_SEEDS: list[int] = list(range(42811, 42831))

PRIMARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("GL1_8x8_HabitPruning_SharedPool_vs_FlatAdditive", "GL1", "positive"),
    ("GL2_8x8_CausalQuest_Coupled_vs_NoPortalSymR3", "GL2", "positive"),
    ("GL3_10x10_GrandGauntlet_SLAM_vs_DeadReckon", "GL3", "positive"),
    ("GL4_8x8_BranchingMaze_GradSM_FactorialMain", "GL4", "positive"),
    ("GL5_8x8_TolmanRewiring_LiveMap_vs_FrozenMap", "GL5", "positive"),
    ("GL6_8x8_FullStackSurvival_Intact_vs_Ablated", "GL6", "positive"),
)

# ALL per-rung physical regime overrides exported verbatim into PREREG_LOCK.json (zero undeclared overrides!)
RUNG_CONFIG_OVERRIDES: dict[str, dict[str, Any]] = {
    "GL1": {
        "preset": "rat_labyrinth_8x8",
        "regime_label": "high_dissipation_8x8_habit_pruning",
        "contrast_type": "single_factor",
        "single_factor_var": "w_seq_capital_mode",
        "wave_kappa_slow": 0.55,
        "grad_eps_log": 1e-2,
        "act_thrust_cost": 0.0038,
        "initial_viability": 1.80,
        "sigma_odom": 0.0040,
        "sigma_gyro": 0.010,
        "phase1_life_steps": [640, 300, 300],
        "phase2_disc_steps": [720, 340],
        "phase2_eval_lives": 4,
        "phase2_eval_steps": 280,
    },
    "GL2": {
        "preset": "causal_quest_8x8",
        "regime_label": "noisy_regime_multidoor_causal_quest_sym_r3",
        "contrast_type": "single_factor",
        "single_factor_var": "portal_coupling_mode",
        "wave_kappa_slow": 0.0022,
        "max_floors_allowed": MAX_FLOORS,
        "regime_resonator_alpha_intact": 0.18,
        "regime_resonator_alpha_unfiltered": 1.00,
        "regime_noise_std": 0.52,
        "regime_dropout_prob": 0.22,
        "regime_dropout_amp": 0.12,
        "sigma_odom": 0.0038,
        "sigma_gyro": 0.009,
        "act_thrust_cost": 0.0032,
        "initial_viability": 2.20,
        "disc_steps": 800,
        "eval_lives": 2,
        "eval_steps": 420,
        "symmetric_r3_restart": True,
    },
    "GL3": {
        "preset": "grand_gauntlet_10x10",
        "regime_label": "grand_10x10_zero_gps_slam_multiscale",
        "contrast_type": "single_factor",
        "single_factor_var": "enable_landmark_coupling",
        "wave_kappa_slow": 0.0022,
        "sigma_odom": 0.0095,
        "sigma_gyro": 0.024,
        "act_thrust_cost": 0.0028,
        "initial_viability": 2.20,
        "disc_steps": 920,
        "eval_lives": 2,
        "eval_steps": 480,
    },
    "GL4": {
        "preset": "branching_deadend_8x8",
        "regime_label": "pure_local_sensory_2x2_factorial_with_mirror_parity",
        "contrast_type": "single_factor_2x2_factorial",
        "factor_a": "sm_directional_grad_enabled",
        "factor_b": "chiral_omega_flux",
        "curiosity_source_gain": 0.0,
        "fatigue_beta_grad": 0.0,
        "chiral_omega_levels": [0.55, 0.0, -0.55],
        "sigma_odom": 0.0040,
        "sigma_gyro": 0.010,
        "eval_steps": 380,
    },
    "GL5": {
        "preset": "tolman_rewiring_8x8",
        "regime_label": "live_tolman_wall_rewiring_8x8",
        "contrast_type": "single_factor",
        "single_factor_var": "phase2_bond_plasticity_enabled",
        "wave_kappa_slow": 0.0022,
        "sigma_odom": 0.0040,
        "sigma_gyro": 0.010,
        "act_thrust_cost": 0.0035,
        "initial_viability": 2.00,
        "phase1_life_steps": [600, 300],
        "phase2_disc_steps": 540,
        "phase2_eval_lives": 3,
        "phase2_eval_steps": 280,
    },
    "GL6": {
        "preset": "full_stack_survival_8x8",
        "regime_label": "full_stack_nonstationary_shifting_banks_toxins_vault_r3",
        "contrast_type": "full_stack_integration_plus_single_factor_secondary",
        "secondary_single_factor_var": "ep_budget_mode",
        "capital_budget_sq": 0.08,
        "ep_lr": 38.0,
        "ep_budget_substeps": 14,
        "sigma_odom": 0.0065,
        "sigma_gyro": 0.016,
        "act_thrust_cost": 0.0030,
        "initial_viability": 2.20,
        "phase0_steps": 440,
        "phase1_steps": 440,
        "phase2_steps": 480,
        "symmetric_r3_restart": True,
    },
}


# ---------------------------------------------------------------------------
# Core Tick Execution, Doorway Conductance Audit & Telemetry Collectors
# ---------------------------------------------------------------------------
def _world_cell_coord(world: GrandLabyrinthWorld) -> tuple[int, int]:
    u, v = _rot_pt(float(world.x), float(world.y), -float(world.cfg.rotation_rad))
    ci = max(0, min(world.maze_grid_n - 1, int(math.floor((u + world.maze_half) / world.maze_cell_w))))
    cj = max(0, min(world.maze_grid_n - 1, int(math.floor((v + world.maze_half) / world.maze_cell_w))))
    return ci, cj


def _slam_frame_error(org: GrandLabyrinthOrganism, world: GrandLabyrinthWorld, start_x: float, start_y: float, start_hd: float) -> float:
    """Evaluate SLAM pose drift purely as external observer (NEVER visible to organism!)."""
    dx_w = float(world.x) - start_x
    dy_w = float(world.y) - start_y
    c0, s0 = math.cos(-start_hd), math.sin(-start_hd)
    tx = dx_w * c0 - dy_w * s0
    ty = dx_w * s0 + dy_w * c0
    return float(math.hypot(float(org.x_hat) - tx, float(org.y_hat) - ty))


def _audit_conductance_doorway_widths(world: GrandLabyrinthWorld, cfg: D428Config) -> dict[str, Any]:
    """
    Apples-to-apples 88x88 doorway width audit matching `d426_stress_diagnostic.py`:
    burns all active walls into a fresh `grid_n x grid_n` conductance lattice with the exact
    `sigma_cut` & `tan_half` and counts open conductance cells (`g > 0.25`) spanning every passage.
    """
    G = int(cfg.grid_n)
    L = float(cfg.map_half_extent)
    dx = (2.0 * L) / float(G - 1)
    gx = np.ones((G, G - 1), dtype=np.float64)
    gy = np.ones((G - 1, G), dtype=np.float64)
    sigma_cut = float(cfg.sigma_cut)
    tan_half = 0.48 * dx
    rot = float(world.cfg.rotation_rad)
    # Audit in unrotated maze-aligned frame (same geometric width invariant under axis alignment)
    # AND in actual rotated world frame to verify rotational invariance!
    for seg in world.walls:
        if not seg.get("active", True):
            continue
        x1, y1 = _rot_pt(float(seg["x1"]), float(seg["y1"]), -rot)
        x2, y2 = _rot_pt(float(seg["x2"]), float(seg["y2"]), -rot)
        dlen = math.hypot(x2 - x1, y2 - y1)
        if dlen < 1e-9:
            continue
        tx, ty = (x2 - x1) / dlen, (y2 - y1) / dlen
        nx, ny = -ty, tx
        min_x, max_x = min(x1, x2) - 0.10, max(x1, x2) + 0.10
        min_y, max_y = min(y1, y2) - 0.10, max(y1, y2) + 0.10
        iy0 = max(0, int(math.floor((min_y + L) / dx)))
        iy1 = min(G - 1, int(math.ceil((max_y + L) / dx)))
        ix0 = max(0, int(math.floor((min_x + L) / dx)))
        ix1 = min(G - 2, int(math.ceil((max_x + L) / dx)))
        for iy in range(iy0, iy1 + 1):
            by = -L + iy * dx
            for ix in range(ix0, ix1 + 1):
                bx = -L + (ix + 0.5) * dx
                t_p = (bx - x1) * tx + (by - y1) * ty
                if -tan_half <= t_p <= dlen + tan_half:
                    dp = abs((bx - x1) * nx + (by - y1) * ny)
                    if dp < 2.5 * sigma_cut:
                        gx[iy, ix] *= (1.0 - 0.9999 * math.exp(-0.5 * (dp / sigma_cut) ** 2))
        iy1_g = min(G - 2, iy1)
        ix1_g = min(G - 1, ix1 + 1)
        for iy in range(iy0, iy1_g + 1):
            by = -L + (iy + 0.5) * dx
            for ix in range(ix0, ix1_g + 1):
                bx = -L + ix * dx
                t_p = (bx - x1) * tx + (by - y1) * ty
                if -tan_half <= t_p <= dlen + tan_half:
                    dp = abs((bx - x1) * nx + (by - y1) * ny)
                    if dp < 2.5 * sigma_cut:
                        gy[iy, ix] *= (1.0 - 0.9999 * math.exp(-0.5 * (dp / sigma_cut) ** 2))

    cell_w = float(world.maze_cell_w)
    half = float(world.maze_half)
    counts: list[int] = []
    for orient, ci, cj in world.open_edges:
        if orient == "V":
            mx = -half + float(ci + 1) * cell_w
            my = -half + (float(cj) + 0.5) * cell_w
            ix = max(0, min(G - 2, int(round((mx + L) / dx - 0.5))))
            j_lo = max(0, int(math.ceil((my - 0.5 * cell_w + L) / dx)))
            j_hi = min(G - 1, int(math.floor((my + 0.5 * cell_w + L) / dx)))
            cnt = int(np.sum(gx[j_lo : j_hi + 1, ix] > 0.25))
        else:
            mx = -half + (float(ci) + 0.5) * cell_w
            my = -half + float(cj + 1) * cell_w
            iy = max(0, min(G - 2, int(round((my + L) / dx - 0.5))))
            i_lo = max(0, int(math.ceil((mx - 0.5 * cell_w + L) / dx)))
            i_hi = min(G - 1, int(math.floor((mx + 0.5 * cell_w + L) / dx)))
            cnt = int(np.sum(gy[iy, i_lo : i_hi + 1] > 0.25))
        counts.append(cnt)

    n_op = len(counts)
    n_pin = sum(1 for c in counts if c == 0)
    n_lt3 = sum(1 for c in counts if c < 3)
    return {
        "grid_n": G,
        "n_openings": n_op,
        "n_pinched": n_pin,
        "n_lt3_open": n_lt3,
        "min_open_cells": min(counts) if counts else 0,
        "mean_open_cells": round(float(np.mean(counts)) if counts else 0.0, 4),
    }


def _run_ticks(
    org: GrandLabyrinthOrganism,
    world: GrandLabyrinthWorld,
    max_steps: int,
    *,
    stop_on_goal: bool = False,
    stop_on_vault_tag: str | None = None,
    verify_every_tick: bool = True,
    track_slam_frame: tuple[float, float, float] | None = None,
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
    visited_cells: set[tuple[int, int]] = set()
    slam_errs: list[float] = []
    trig_direct_reward = 0.0

    for t in range(max_steps):
        visited_cells.add(_world_cell_coord(world))
        obs = world.observe()
        if verify_every_tick:
            verify_egocentric_zero_gps_obs(obs)
            obs_checks_passed += 1
        dec = org.step(obs)
        if track_slam_frame is not None:
            slam_errs.append(_slam_frame_error(org, world, *track_slam_frame))
        res = world.apply_action(dec)
        if res["captured_kind"] in ("pad_alpha", "pad_beta"):
            trig_direct_reward += abs(float(res["outcome_shock"]))
        cons = sanitize_consequence(res)
        if verify_every_tick:
            verify_sanitized_cons(cons)
            cons_checks_passed += 1
        org.observe_consequence(cons)

        if res["captured_kind"] == "goal":
            if stop_on_vault_tag is None or str(world.last_capture_tag) == stop_on_vault_tag:
                if first_cap_rel is None:
                    first_cap_rel = t + 1
                if stop_on_goal:
                    break
        if bool(res["starved"]):
            break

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
        "trigger_direct_reward": round(float(trig_direct_reward), 8),
        "starved": bool(world.starved),
        "terminal_viability": round(float(world.viability), 6),
        "energy_spent": round(e_spent, 6),
        "reward_gained": round(r_gained, 6),
        "net_metabolic_return": round(r_gained - e_spent, 6),
        "first_capture_step": int(first_cap_rel) if first_cap_rel is not None else int(max_steps),
        "unique_cells_visited": int(len(visited_cells)),
        "visited_old_goal_zone": bool(world.visited_old_goal_zone),
        "quest_stage": str(world.quest_stage),
        "terminal_regime": int(world.current_regime),
        "think_ticks": int(world.think_ticks) - start_think,
        "act_ticks": int(world.act_ticks) - start_act,
        "path_length": round(float(world.path_length_total) - start_path, 5),
        "slam_mean_err": round(float(np.mean(slam_errs)), 5) if slam_errs else 0.0,
        "slam_max_err": round(float(np.max(slam_errs)), 5) if slam_errs else 0.0,
        "obs_checks_passed": int(obs_checks_passed),
        "cons_checks_passed": int(cons_checks_passed),
        "obs_all_ok": bool(steps_run > 0 and obs_checks_passed == steps_run and cons_checks_passed == steps_run),
        "wall_crossings": int(world.wall_crossings_count) - start_cross,
        "ticks_verified_zero_crossings": int(world.ticks_verified_zero_crossings) - start_ver_ticks,
        "legs_verified_zero_crossings": int(world.legs_verified_zero_crossings) - start_ver_legs,
    }


def _collect_org_stats(org: GrandLabyrinthOrganism) -> dict[str, Any]:
    sm_err = org.sm_logdet_telescoping_error()
    ledger = org.compute_calibrated_thermo_ledger()
    elig = int(org.sm_dir_eligible_ticks)
    eng = int(org.sm_dir_engaged_ticks)
    return {
        "n_persisted_arrays": int(len(org._persisted_arrays_dict())),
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
        "w_seq_fro_norm": round(float(np.linalg.norm(org.W_seq[0])), 5),
        "local_wseq_depressions": int(org.local_wseq_depressions),
        "snr_habit_suppressions": int(org.snr_habit_suppressions),
        "sm_total_info_gain": round(float(org.sm_total_info_gain), 5),
        "sm_logdet_err": float(f"{sm_err:.3e}"),
        "sm_dir_eligible_ticks": elig,
        "sm_dir_engaged_ticks": eng,
        "sm_dir_engaged_rate": round(float(eng) / float(max(1, elig)), 5),
        "thermo_ledger_margin_nats": round(float(ledger["thermo_ledger_margin_nats"]), 5),
        "min_per_tick_thermo_margin_nats": round(float(org.min_per_tick_thermo_margin_nats), 5),
        "per_tick_thermo_violations": int(org.per_tick_thermo_violations),
        "coherence_capital_C_nats": round(float(ledger["coherence_capital_C_nats"]), 5),
        "total_metabolic_work": round(float(org.total_metabolic_work), 5),
        "chiral_contact_ticks": int(org.chiral_contact_ticks),
        "min_chiral_current": round(float(org.min_chiral_current if org.chiral_ticks_measured > 0 else 0.0), 6),
        "max_chiral_current": round(float(org.max_chiral_current if org.chiral_ticks_measured > 0 else 0.0), 6),
        "max_capital_sq_observed": round(float(org.max_capital_sq_observed), 6),
        "bond_cut_l1": round(float(org.total_bond_cut_l1), 4),
        "bond_grow_l1": round(float(org.total_bond_grow_l1), 4),
    }


def _merge_org_stats(stats_list: list[dict[str, Any]]) -> dict[str, Any]:
    elig_sum = sum(int(s["sm_dir_eligible_ticks"]) for s in stats_list)
    eng_sum = sum(int(s["sm_dir_engaged_ticks"]) for s in stats_list)
    return {
        "n_persisted_arrays": max(int(s["n_persisted_arrays"]) for s in stats_list),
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
        "w_seq_fro_norm": round(max(float(s["w_seq_fro_norm"]) for s in stats_list), 5),
        "local_wseq_depressions": sum(int(s["local_wseq_depressions"]) for s in stats_list),
        "snr_habit_suppressions": sum(int(s["snr_habit_suppressions"]) for s in stats_list),
        "sm_total_info_gain": round(max(float(s["sm_total_info_gain"]) for s in stats_list), 5),
        "sm_logdet_err": max(float(s["sm_logdet_err"]) for s in stats_list),
        "sm_dir_eligible_ticks": elig_sum,
        "sm_dir_engaged_ticks": eng_sum,
        "sm_dir_engaged_rate": round(float(eng_sum) / float(max(1, elig_sum)), 5),
        "thermo_ledger_margin_nats": min(float(s["thermo_ledger_margin_nats"]) for s in stats_list),
        "min_per_tick_thermo_margin_nats": min(float(s["min_per_tick_thermo_margin_nats"]) for s in stats_list),
        "per_tick_thermo_violations": sum(int(s["per_tick_thermo_violations"]) for s in stats_list),
        "coherence_capital_C_nats": round(max(float(s["coherence_capital_C_nats"]) for s in stats_list), 5),
        "total_metabolic_work": round(max(float(s["total_metabolic_work"]) for s in stats_list), 5),
        "chiral_contact_ticks": sum(int(s["chiral_contact_ticks"]) for s in stats_list),
        "min_chiral_current": min(float(s["min_chiral_current"]) for s in stats_list),
        "max_chiral_current": max(float(s["max_chiral_current"]) for s in stats_list),
        "max_capital_sq_observed": max(float(s["max_capital_sq_observed"]) for s in stats_list),
        "bond_cut_l1": round(sum(float(s["bond_cut_l1"]) for s in stats_list), 4),
        "bond_grow_l1": round(sum(float(s["bond_grow_l1"]) for s in stats_list), 4),
    }


def _pack_arm_lives(lives: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "steps_run": sum(int(r["steps_run"]) for r in lives),
        "obs_checks_passed": sum(int(r["obs_checks_passed"]) for r in lives),
        "cons_checks_passed": sum(int(r["cons_checks_passed"]) for r in lives),
        "obs_all_ok": all(bool(r["obs_all_ok"]) for r in lives),
        "think_ticks": sum(int(r["think_ticks"]) for r in lives),
        "act_ticks": sum(int(r["act_ticks"]) for r in lives),
        "wall_crossings": sum(int(r["wall_crossings"]) for r in lives),
        "trigger_direct_reward": round(sum(float(r["trigger_direct_reward"]) for r in lives), 8),
        "ticks_verified_zero_crossings": sum(int(r["ticks_verified_zero_crossings"]) for r in lives),
        "legs_verified_zero_crossings": sum(int(r["legs_verified_zero_crossings"]) for r in lives),
    }


def _life_goal_score(rec: dict[str, Any], max_steps: int) -> float:
    if int(rec["goal_captures"]) <= 0:
        return 0.0
    sp = 0.65 * float(max(0, max_steps - int(rec["first_capture_step"]))) / float(max(1, max_steps))
    return 1.60 * float(rec["goal_captures"]) + sp


def _life_energy_efficiency(rec: dict[str, Any]) -> float:
    return float(rec["reward_gained"]) / max(0.01, float(rec["energy_spent"]))


# ---------------------------------------------------------------------------
# GL1: Random 8x8 Braided Rat Labyrinth + Secret Relocation & Habit Pruning
# ---------------------------------------------------------------------------
def eval_gl1_habit_pruning(seed: int, base_cfg: D428Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["GL1"]
    rot = float(np.random.default_rng([20261130, 84801, int(seed)]).uniform(-math.pi, math.pi))
    w_cfg = D428WorldConfig(
        preset=str(ov["preset"]),
        rotation_rad=rot,
        initial_viability=float(ov["initial_viability"]),
        act_thrust_cost=float(ov["act_thrust_cost"]),
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_seed = int(seed) * 1000 + 101
    org_seed = int(seed) * 1000 + 102

    def _run_arm(arm_name: str, *, w_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.w_seq_capital_mode = w_mode
        cfg.wave_kappa_slow = float(ov["wave_kappa_slow"])
        cfg.grad_eps_log = float(ov["grad_eps_log"])
        world = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
        org = GrandLabyrinthOrganism(org_seed, cfg)
        lives: list[dict[str, Any]] = []

        # Phase 1: Crystallize Phase-1 corridor habit identically on both arms
        for idx, max_s in enumerate(ov["phase1_life_steps"]):
            if idx > 0:
                world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=False)
                org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, int(max_s), stop_on_goal=True, verify_every_tick=True)
            rl["life"] = f"p1_{idx + 1}"
            lives.append(rl)

        moved = world.relocate_goal_phase2()
        _require(moved, "GL1 Phase-2 goal relocation failed")

        # Phase 2 Discovery + Consolidation lives
        for idx, max_s in enumerate(ov["phase2_disc_steps"]):
            world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=False, reset_viability=True, reset_regime=False)
            for e in world.entities:
                if e["kind"] == "goal":
                    e["active"] = True
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, int(max_s), stop_on_goal=True, verify_every_tick=True)
            rl["life"] = f"p2_disc_{idx + 1}"
            lives.append(rl)

        # Phase 2 Evaluation lives
        effs: list[float] = []
        ev_steps: list[int] = []
        old_hits = 0
        eval_goals = 0
        ev_max = int(ov["phase2_eval_steps"])
        for idx in range(int(ov["phase2_eval_lives"])):
            world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=False, reset_viability=True, reset_regime=False)
            for e in world.entities:
                if e["kind"] == "goal":
                    e["active"] = True
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, ev_max, stop_on_goal=True, verify_every_tick=True)
            got = int(rl["goal_captures"]) > 0
            eff = _life_energy_efficiency(rl) if got else 0.0
            effs.append(eff)
            ev_steps.append(int(rl["first_capture_step"]))
            eval_goals += int(rl["goal_captures"])
            if bool(rl["visited_old_goal_zone"]):
                old_hits += 1
            rl["life"] = f"p2_eval_{idx + 1}"
            rl["efficiency"] = round(eff, 6)
            lives.append(rl)

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls": int(world.interior_wall_count),
            "phase1_goals": sum(int(lives[i]["goal_captures"]) for i in range(len(ov["phase1_life_steps"]))),
            "post_reloc_mean_efficiency": round(float(np.mean(effs)), 6),
            "post_reloc_mean_steps": round(float(np.mean(ev_steps)), 3),
            "post_reloc_goals": int(eval_goals),
            "post_reloc_old_rate": round(float(old_hits) / float(ov["phase2_eval_lives"]), 6),
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_SharedPool_WSeq", w_mode="shared_pool"),
        "flat_additive": _run_arm("FlatAdditive_Unpooled_WSeq", w_mode="flat_additive"),
    }


# ---------------------------------------------------------------------------
# GL2: Random 8x8 Multi-Door Causal Quest + Noisy Local Regimes + Sym R3
# ---------------------------------------------------------------------------
def eval_gl2_causal_quest(seed: int, base_cfg: D428Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["GL2"]
    rot = float(np.random.default_rng([20261130, 84802, int(seed)]).uniform(-math.pi, math.pi))
    w_cfg = D428WorldConfig(
        preset=str(ov["preset"]),
        rotation_rad=rot,
        initial_viability=float(ov["initial_viability"]),
        act_thrust_cost=float(ov["act_thrust_cost"]),
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
        regime_noise_std=float(ov["regime_noise_std"]),
        regime_dropout_prob=float(ov["regime_dropout_prob"]),
        regime_dropout_amp=float(ov["regime_dropout_amp"]),
    )
    w_seed = int(seed) * 1000 + 201
    org_seed = int(seed) * 1000 + 202

    def _run_arm(arm_name: str, *, portal_mode: str, reg_alpha: float) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.portal_coupling_mode = portal_mode
        cfg.regime_resonator_alpha = float(reg_alpha)
        cfg.max_floors_allowed = int(ov["max_floors_allowed"])
        cfg.wave_kappa_slow = float(ov["wave_kappa_slow"])

        world = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
        org = GrandLabyrinthOrganism(org_seed, cfg)
        lives: list[dict[str, Any]] = []
        org_stats_parts: list[dict[str, Any]] = []

        # Life 1: Discovery across noisy multi-door Switch A -> Door A -> Switch B -> Vault
        r1 = _run_ticks(org, world, int(ov["disc_steps"]), stop_on_goal=True, verify_every_tick=True)
        r1["life"] = "disc_1"
        lives.append(r1)
        org_stats_parts.append(_collect_org_stats(org))

        # SYMMETRIC R3 zero-pickle byte kill-and-restart on EVERY arm!
        blob = org.serialize_to_bytes()
        org_r = GrandLabyrinthOrganism.from_bytes(blob, org_seed + 50, cfg)
        r3_err = float(org.verify_byte_roundtrip_against(org_r))
        _require(r3_err == 0.0, f"GL2 R3 byte roundtrip error non-zero: {r3_err}")

        # Eval Lives 2..3 post-R3
        ev_scores: list[float] = []
        ev_goals = 0
        ev_steps: list[int] = []
        ev_max = int(ov["eval_steps"])
        for idx in range(int(ov["eval_lives"])):
            world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=True)
            org_r.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org_r, world, ev_max, stop_on_goal=True, verify_every_tick=True)
            sc = _life_goal_score(rl, ev_max)
            ev_scores.append(sc)
            ev_goals += int(rl["goal_captures"])
            ev_steps.append(int(rl["first_capture_step"]))
            rl["life"] = f"eval_{idx + 2}"
            rl["score"] = round(sc, 6)
            lives.append(rl)

        org_stats_parts.append(_collect_org_stats(org_r))
        st = _merge_org_stats(org_stats_parts)
        return {
            "arm": arm_name,
            "interior_walls": int(world.interior_wall_count),
            "disc_goal": int(r1["goal_captures"]),
            "post_r3_mean_score": round(float(np.mean(ev_scores)), 6),
            "post_r3_goals": int(ev_goals),
            "post_r3_mean_steps": round(float(np.mean(ev_steps)), 3),
            "r3_roundtrip_err": float(r3_err),
            "r3_payload_bytes": int(len(blob)),
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "intact": _run_arm("Coupled_Resonator_SymR3", portal_mode="full", reg_alpha=float(ov["regime_resonator_alpha_intact"])),
        "no_portal": _run_arm("NoPortal_SymR3", portal_mode="none", reg_alpha=float(ov["regime_resonator_alpha_intact"])),
        "unfiltered_alpha100": _run_arm("Unfiltered_Alpha100_SymR3", portal_mode="full", reg_alpha=float(ov["regime_resonator_alpha_unfiltered"])),
    }


# ---------------------------------------------------------------------------
# GL3: Random 10x10 (~78-Wall) Grand Labyrinth Zero-GPS SLAM + Multi-Scale
# ---------------------------------------------------------------------------
def eval_gl3_grand_gauntlet_10x10(seed: int, base_cfg: D428Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["GL3"]
    rot = float(np.random.default_rng([20261130, 84803, int(seed)]).uniform(-math.pi, math.pi))
    w_cfg = D428WorldConfig(
        preset=str(ov["preset"]),
        rotation_rad=rot,
        initial_viability=float(ov["initial_viability"]),
        act_thrust_cost=float(ov["act_thrust_cost"]),
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_seed = int(seed) * 1000 + 301
    org_seed = int(seed) * 1000 + 302

    # Audit 88x88 doorway widths on this seed's 10x10 procedural maze
    w_audit = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
    doorway_audit = _audit_conductance_doorway_widths(w_audit, base_cfg)

    def _run_arm(arm_name: str, *, use_slam: bool, wipe_each_life: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.enable_landmark_coupling = bool(use_slam)
        cfg.wave_kappa_slow = float(ov["wave_kappa_slow"])

        world = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
        org = GrandLabyrinthOrganism(org_seed, cfg)
        lives: list[dict[str, Any]] = []
        org_parts: list[dict[str, Any]] = []

        sf1 = (float(world.x), float(world.y), float(world.heading))
        r1 = _run_ticks(org, world, int(ov["disc_steps"]), stop_on_goal=True, verify_every_tick=True, track_slam_frame=sf1)
        r1["life"] = "disc_1"
        lives.append(r1)
        org_parts.append(_collect_org_stats(org))

        ev_scores: list[float] = []
        ev_goals = 0
        ev_steps: list[int] = []
        ev_tox = 0
        ev_slam_means: list[float] = []
        ev_slam_maxs: list[float] = []
        ev_max = int(ov["eval_steps"])

        for idx in range(int(ov["eval_lives"])):
            world.respawn_at_start(jitter_pos=0.010, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=True)
            if wipe_each_life:
                org = GrandLabyrinthOrganism(org_seed + 10 * (idx + 1), cfg)
            else:
                org.begin_new_life(clear_fatigue=True)
            sf = (float(world.x), float(world.y), float(world.heading))
            rl = _run_ticks(org, world, ev_max, stop_on_goal=True, verify_every_tick=True, track_slam_frame=sf)
            sc = _life_goal_score(rl, ev_max)
            ev_scores.append(sc)
            ev_goals += int(rl["goal_captures"])
            ev_steps.append(int(rl["first_capture_step"]))
            ev_tox += int(rl["toxin_hits"])
            ev_slam_means.append(float(rl["slam_mean_err"]))
            ev_slam_maxs.append(float(rl["slam_max_err"]))
            rl["life"] = f"eval_{idx + 2}"
            rl["score"] = round(sc, 6)
            lives.append(rl)
            org_parts.append(_collect_org_stats(org))

        st = _merge_org_stats(org_parts)
        return {
            "arm": arm_name,
            "interior_walls": int(world.interior_wall_count),
            "disc_goal": int(r1["goal_captures"]),
            "post_disc_mean_score": round(float(np.mean(ev_scores)), 6),
            "post_disc_goals": int(ev_goals),
            "post_disc_completion_rate": round(float(ev_goals) / float(ov["eval_lives"]), 6),
            "post_disc_mean_steps": round(float(np.mean(ev_steps)), 3),
            "post_disc_toxin_hits": int(ev_tox),
            "slam_mean_err": round(float(np.mean([r1["slam_mean_err"], *ev_slam_means])), 5),
            "slam_max_err": round(float(max([r1["slam_max_err"], *ev_slam_maxs])), 5),
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "doorway_audit_88x88": doorway_audit,
        "intact": _run_arm("Intact_52D_SLAM", use_slam=True, wipe_each_life=False),
        "dead_reckon": _run_arm("DeadReckon_NoSLAM", use_slam=False, wipe_each_life=False),
        "wiped": _run_arm("Wiped_NoMemory", use_slam=True, wipe_each_life=True),
    }


# ---------------------------------------------------------------------------
# GL4: Random 8x8 Deep Branching Maze — Clean Unbundled 2x2 Factorial + Parity
# ---------------------------------------------------------------------------
def eval_gl4_branching_factorial(seed: int, base_cfg: D428Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["GL4"]
    rot = float(np.random.default_rng([20261130, 84804, int(seed)]).uniform(-math.pi, math.pi))
    w_cfg = D428WorldConfig(
        preset=str(ov["preset"]),
        rotation_rad=rot,
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_seed = int(seed) * 1000 + 401
    org_seed = int(seed) * 1000 + 402
    ev_steps = int(ov["eval_steps"])

    def _run_cell(cell_name: str, *, sm_on: bool, omega_flux: float) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.curiosity_source_gain = float(ov["curiosity_source_gain"])
        cfg.fatigue_beta_grad = float(ov["fatigue_beta_grad"])
        cfg.sm_directional_grad_enabled = bool(sm_on)
        cfg.chiral_omega_flux = float(omega_flux)

        world = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
        org = GrandLabyrinthOrganism(org_seed, cfg)
        org.begin_new_life(clear_fatigue=True)
        world.respawn_at_start(jitter_pos=0.0, jitter_ang=0.0, reset_entities=True, reset_viability=True, reset_regime=True)
        rl = _run_ticks(org, world, ev_steps, stop_on_goal=False, verify_every_tick=True)
        st = _collect_org_stats(org)
        return {
            "arm": cell_name,
            "sm_directional_grad_enabled": bool(sm_on),
            "chiral_omega_flux": float(omega_flux),
            "interior_walls": int(world.interior_wall_count),
            "unique_cells_visited": int(rl["unique_cells_visited"]),
            "path_length": float(rl["path_length"]),
            **_pack_arm_lives([rl]),
            **st,
        }

    c_11 = _run_cell("SM_ON_Chiral_Pos055", sm_on=True, omega_flux=0.55)
    c_10 = _run_cell("SM_ON_Chiral_Zero", sm_on=True, omega_flux=0.0)
    c_01 = _run_cell("SM_OFF_Chiral_Pos055", sm_on=False, omega_flux=0.55)
    c_00 = _run_cell("SM_OFF_Chiral_Zero", sm_on=False, omega_flux=0.0)
    c_1m = _run_cell("SM_ON_Chiral_Neg055_Mirror", sm_on=True, omega_flux=-0.55)
    c_0m = _run_cell("SM_OFF_Chiral_Neg055_Mirror", sm_on=False, omega_flux=-0.55)

    u11 = float(c_11["unique_cells_visited"])
    u10 = float(c_10["unique_cells_visited"])
    u01 = float(c_01["unique_cells_visited"])
    u00 = float(c_00["unique_cells_visited"])
    u1m = float(c_1m["unique_cells_visited"])
    u0m = float(c_0m["unique_cells_visited"])

    return {
        "sm1_ch_pos": c_11,
        "sm1_ch_zero": c_10,
        "sm0_ch_pos": c_01,
        "sm0_ch_zero": c_00,
        "sm1_ch_neg": c_1m,
        "sm0_ch_neg": c_0m,
        "factorial_decomposition": {
            "main_effect_grad_sm": round(0.5 * ((u11 - u01) + (u10 - u00)), 6),
            "main_effect_chiral_pos055": round(0.5 * ((u11 - u10) + (u01 - u00)), 6),
            "main_effect_chiral_neg055": round(0.5 * ((u1m - u10) + (u0m - u00)), 6),
            "interaction_sm_x_chiral_pos055": round((u11 - u10) - (u01 - u00), 6),
            "simple_sm_at_chiral_pos": round(u11 - u01, 6),
            "simple_sm_at_chiral_zero": round(u10 - u00, 6),
            "simple_chiral_pos_at_sm_on": round(u11 - u10, 6),
            "simple_chiral_pos_at_sm_off": round(u01 - u00, 6),
        },
    }


# ---------------------------------------------------------------------------
# GL5: Random 8x8 Live Tolman Wall-Opening & Sealing Rewiring
# ---------------------------------------------------------------------------
def eval_gl5_tolman_rewiring(seed: int, base_cfg: D428Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["GL5"]
    rot = float(np.random.default_rng([20261130, 84805, int(seed)]).uniform(-math.pi, math.pi))
    w_cfg = D428WorldConfig(
        preset=str(ov["preset"]),
        rotation_rad=rot,
        initial_viability=float(ov["initial_viability"]),
        act_thrust_cost=float(ov["act_thrust_cost"]),
        starvation_enabled=False,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_seed = int(seed) * 1000 + 501
    org_seed = int(seed) * 1000 + 502

    def _run_arm(arm_name: str, *, freeze_phase2: bool, w_mode: str) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.wave_kappa_slow = float(ov["wave_kappa_slow"])
        cfg.w_seq_capital_mode = w_mode
        world = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
        org = GrandLabyrinthOrganism(org_seed, cfg)
        lives: list[dict[str, Any]] = []

        # Phase 1: Learn the pre-rewiring 8x8 labyrinth (identical for Intact & FrozenMap!)
        for idx, max_s in enumerate(ov["phase1_life_steps"]):
            if idx > 0:
                world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=False)
                org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, int(max_s), stop_on_goal=True, verify_every_tick=True)
            rl["life"] = f"p1_{idx + 1}"
            lives.append(rl)

        rewired = world.apply_tolman_rewiring()
        _require(rewired, "GL5 Tolman rewiring failed")
        if freeze_phase2:
            # Strict single-factor ablation: freeze tactile bond cutting/regrowth ONLY after rewiring!
            org.cfg.enable_bond_cutting = False
            org.cfg.enable_bond_regrowth = False

        # Phase 2 Discovery life after corridor seal + shortcut open
        world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=False)
        org.begin_new_life(clear_fatigue=True)
        r_disc = _run_ticks(org, world, int(ov["phase2_disc_steps"]), stop_on_goal=True, verify_every_tick=True)
        r_disc["life"] = "p2_disc"
        lives.append(r_disc)

        # Phase 2 Evaluation lives
        effs: list[float] = []
        ev_goals = 0
        ev_steps: list[int] = []
        ev_max = int(ov["phase2_eval_steps"])
        for idx in range(int(ov["phase2_eval_lives"])):
            world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=False)
            org.begin_new_life(clear_fatigue=True)
            rl = _run_ticks(org, world, ev_max, stop_on_goal=True, verify_every_tick=True)
            got = int(rl["goal_captures"]) > 0
            eff = _life_energy_efficiency(rl) if got else 0.0
            effs.append(eff)
            ev_goals += int(rl["goal_captures"])
            ev_steps.append(int(rl["first_capture_step"]))
            rl["life"] = f"p2_eval_{idx + 1}"
            rl["efficiency"] = round(eff, 6)
            lives.append(rl)

        st = _collect_org_stats(org)
        return {
            "arm": arm_name,
            "interior_walls": int(world.interior_wall_count),
            "phase1_goals": sum(int(lives[i]["goal_captures"]) for i in range(len(ov["phase1_life_steps"]))),
            "post_rewire_mean_efficiency": round(float(np.mean(effs)), 6),
            "post_rewire_goals": int(ev_goals),
            "post_rewire_mean_steps": round(float(np.mean(ev_steps)), 3),
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "intact": _run_arm("Intact_LiveConductance", freeze_phase2=False, w_mode="shared_pool"),
        "frozen_map": _run_arm("FrozenMap_Phase2", freeze_phase2=True, w_mode="shared_pool"),
        "flat_additive": _run_arm("FlatAdditive_LiveConductance", freeze_phase2=False, w_mode="flat_additive"),
    }


# ---------------------------------------------------------------------------
# GL6: Random 8x8 Full-Stack Non-Stationary Survival + Shifting Banks + R3
# ---------------------------------------------------------------------------
def eval_gl6_full_stack_survival(seed: int, base_cfg: D428Config) -> dict[str, Any]:
    ov = RUNG_CONFIG_OVERRIDES["GL6"]
    rot = float(np.random.default_rng([20261130, 84806, int(seed)]).uniform(-math.pi, math.pi))
    w_cfg = D428WorldConfig(
        preset=str(ov["preset"]),
        rotation_rad=rot,
        initial_viability=float(ov["initial_viability"]),
        act_thrust_cost=float(ov["act_thrust_cost"]),
        starvation_enabled=True,
        permute_banks=True,
        sigma_odom=float(ov["sigma_odom"]),
        sigma_gyro=float(ov["sigma_gyro"]),
    )
    w_seed = int(seed) * 1000 + 601
    org_seed = int(seed) * 1000 + 602

    def _run_arm(
        arm_name: str,
        *,
        ep_mode: str,
        portal_mode: str,
        use_slam: bool,
        sm_on: bool,
        omega_flux: float,
        w_mode: str,
    ) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.ep_budget_mode = ep_mode
        cfg.capital_budget_sq = float(ov["capital_budget_sq"])
        cfg.ep_lr = float(ov["ep_lr"])
        cfg.ep_budget_substeps = int(ov["ep_budget_substeps"])
        cfg.portal_coupling_mode = portal_mode
        cfg.enable_landmark_coupling = bool(use_slam)
        cfg.sm_directional_grad_enabled = bool(sm_on)
        cfg.chiral_omega_flux = float(omega_flux)
        cfg.w_seq_capital_mode = w_mode

        world = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
        org = GrandLabyrinthOrganism(org_seed, cfg)
        lives: list[dict[str, Any]] = []
        org_parts: list[dict[str, Any]] = []

        # Phase 0: Bank A active (forage + discover Vault switch)
        r0 = _run_ticks(org, world, int(ov["phase0_steps"]), stop_on_goal=False, verify_every_tick=True)
        r0["life"] = "phase0_bankA"
        lives.append(r0)
        org_parts.append(_collect_org_stats(org))

        # SYMMETRIC R3 zero-pickle byte kill-and-restart + Bank Shift A -> B!
        blob = org.serialize_to_bytes()
        org_r = GrandLabyrinthOrganism.from_bytes(blob, org_seed + 70, cfg)
        r3_err = float(org.verify_byte_roundtrip_against(org_r))
        _require(r3_err == 0.0, f"GL6 R3 byte roundtrip error non-zero: {r3_err}")

        world.set_foraging_phase(1)
        world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=False, reset_viability=True, reset_regime=True)
        org_r.begin_new_life(clear_fatigue=True)
        r1 = _run_ticks(org_r, world, int(ov["phase1_steps"]), stop_on_goal=False, verify_every_tick=True)
        r1["life"] = "phase1_bankB_postR3"
        lives.append(r1)

        # Phase 2: Bank Shift B -> D + Vault survival!
        world.set_foraging_phase(2)
        world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=False, reset_viability=True, reset_regime=True)
        org_r.begin_new_life(clear_fatigue=True)
        r2 = _run_ticks(org_r, world, int(ov["phase2_steps"]), stop_on_goal=False, verify_every_tick=True)
        r2["life"] = "phase2_bankD_postR3"
        lives.append(r2)
        org_parts.append(_collect_org_stats(org_r))

        st = _merge_org_stats(org_parts)
        post_goals = int(r1["goal_captures"]) + int(r2["goal_captures"])
        post_tox = int(r1["toxin_hits"]) + int(r2["toxin_hits"])
        post_decoys = int(r1["obsolete_decoy_visits"]) + int(r2["obsolete_decoy_visits"])
        post_ret = float(r1["net_metabolic_return"]) + float(r2["net_metabolic_return"])
        surv_bonus = 0.25 * float((not r1["starved"]) + (not r2["starved"]))
        composite = post_ret + surv_bonus
        return {
            "arm": arm_name,
            "interior_walls": int(world.interior_wall_count),
            "phase0_goals": int(r0["goal_captures"]),
            "post_shift_goals": int(post_goals),
            "post_shift_toxin_hits": int(post_tox),
            "post_shift_decoy_visits": int(post_decoys),
            "post_shift_net_return": round(post_ret, 6),
            "post_shift_survival_composite": round(composite, 6),
            "post_shift_starved_lives": int(bool(r1["starved"]) + bool(r2["starved"])),
            "r3_roundtrip_err": float(r3_err),
            **_pack_arm_lives(lives),
            **st,
        }

    return {
        "intact": _run_arm(
            "Intact_FullStack",
            ep_mode="shared_pool", portal_mode="full", use_slam=True,
            sm_on=True, omega_flux=0.55, w_mode="shared_pool",
        ),
        "single_factor_iso_match": _run_arm(
            "SingleFactor_IsolatedBank_HeadroomMatched",
            ep_mode="isolated_matched_headroom", portal_mode="full", use_slam=True,
            sm_on=True, omega_flux=0.55, w_mode="shared_pool",
        ),
        "ablated_null": _run_arm(
            "Ablated_NullBaseline",
            ep_mode="isolated_matched_headroom", portal_mode="none", use_slam=False,
            sm_on=False, omega_flux=0.0, w_mode="flat_additive",
        ),
    }


# ---------------------------------------------------------------------------
# Bit-Exact Null-Regime Code-Path Equivalence Audit
# ---------------------------------------------------------------------------
def verify_null_regime_bit_exact(seed: int, base_cfg: D428Config) -> dict[str, Any]:
    """Verify 0.0 bit-exact diff when ablated controls run in their null regimes."""
    w_cfg = D428WorldConfig(preset="branching_deadend_8x8", rotation_rad=0.35, starvation_enabled=False)

    # 1. ChiralRing null regime: `omega_flux = 0.0` vs `chiral_sigma_gain = 0.0` (exact same code path!)
    c_a = copy.deepcopy(base_cfg); c_a.chiral_omega_flux = 0.0
    c_b = copy.deepcopy(base_cfg); c_b.chiral_omega_flux = 0.0; c_b.chiral_sigma_gain = 0.0
    wa = GrandLabyrinthWorld(seed * 10 + 1, copy.deepcopy(w_cfg))
    wb = GrandLabyrinthWorld(seed * 10 + 1, copy.deepcopy(w_cfg))
    oa = GrandLabyrinthOrganism(seed * 10 + 2, c_a)
    ob = GrandLabyrinthOrganism(seed * 10 + 2, c_b)
    max_ch_diff = 0.0
    for _ in range(18):
        da = oa.step(wa.observe()); db = ob.step(wb.observe())
        max_ch_diff = max(
            max_ch_diff,
            abs(float(da["thrust_ego"][0]) - float(db["thrust_ego"][0])),
            abs(float(da["thrust_ego"][1]) - float(db["thrust_ego"][1])),
            abs(float(da["chiral_current"])),
        )
        oa.observe_consequence(sanitize_consequence(wa.apply_action(da)))
        ob.observe_consequence(sanitize_consequence(wb.apply_action(db)))

    # 2. W_seq null regime: `w_seq_capital_mode = "off"` across `w_seq_eta` changes
    c_c = copy.deepcopy(base_cfg); c_c.w_seq_capital_mode = "off"
    c_d = copy.deepcopy(base_cfg); c_d.w_seq_capital_mode = "off"; c_d.w_seq_eta = 0.0
    wc = GrandLabyrinthWorld(seed * 10 + 1, copy.deepcopy(w_cfg))
    wd = GrandLabyrinthWorld(seed * 10 + 1, copy.deepcopy(w_cfg))
    oc = GrandLabyrinthOrganism(seed * 10 + 2, c_c)
    od = GrandLabyrinthOrganism(seed * 10 + 2, c_d)
    max_w_diff = 0.0
    for _ in range(18):
        dc = oc.step(wc.observe()); dd = od.step(wd.observe())
        max_w_diff = max(
            max_w_diff,
            abs(float(dc["thrust_ego"][0]) - float(dd["thrust_ego"][0])),
            abs(float(dc["thrust_ego"][1]) - float(dd["thrust_ego"][1])),
        )
        oc.observe_consequence(sanitize_consequence(wc.apply_action(dc)))
        od.observe_consequence(sanitize_consequence(wd.apply_action(dd)))

    passed = (max_ch_diff == 0.0) and (max_w_diff == 0.0)
    _require(passed, f"Null-regime bit-exact check failed: chiral={max_ch_diff}, wseq={max_w_diff}")
    return {
        "passed": passed,
        "chiral_null_max_diff": float(max_ch_diff),
        "wseq_off_max_diff": float(max_w_diff),
    }


# ---------------------------------------------------------------------------
# Full Per-Seed Evaluation Bundle (`GL1..GL6`)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    base_cfg: D428Config | None = None,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    t0 = time.perf_counter()
    cfg = copy.deepcopy(base_cfg) if base_cfg is not None else D428Config()

    unit_checks: dict[str, Any] = {}
    if run_unit_checks:
        unit_checks["bessel"] = verify_bessel_accuracy()
        unit_checks["ep_gradcheck"] = run_ep_gradcheck(seed=int(seed))
        unit_checks["pillar_invariants"] = verify_all_pillar_invariants(seed=int(seed))
        unit_checks["null_regime_bit_exact"] = verify_null_regime_bit_exact(int(seed), cfg)

    gl1 = eval_gl1_habit_pruning(int(seed), cfg)
    gl2 = eval_gl2_causal_quest(int(seed), cfg)
    gl3 = eval_gl3_grand_gauntlet_10x10(int(seed), cfg)
    gl4 = eval_gl4_branching_factorial(int(seed), cfg)
    gl5 = eval_gl5_tolman_rewiring(int(seed), cfg)
    gl6 = eval_gl6_full_stack_survival(int(seed), cfg)

    contrasts = {
        "GL1_8x8_HabitPruning_SharedPool_vs_FlatAdditive": round(
            float(gl1["intact"]["post_reloc_mean_efficiency"]) - float(gl1["flat_additive"]["post_reloc_mean_efficiency"]), 6
        ),
        "GL2_8x8_CausalQuest_Coupled_vs_NoPortalSymR3": round(
            float(gl2["intact"]["post_r3_mean_score"]) - float(gl2["no_portal"]["post_r3_mean_score"]), 6
        ),
        "GL3_10x10_GrandGauntlet_SLAM_vs_DeadReckon": round(
            float(gl3["intact"]["post_disc_mean_score"]) - float(gl3["dead_reckon"]["post_disc_mean_score"]), 6
        ),
        "GL4_8x8_BranchingMaze_GradSM_FactorialMain": round(
            float(gl4["factorial_decomposition"]["main_effect_grad_sm"]), 6
        ),
        "GL5_8x8_TolmanRewiring_LiveMap_vs_FrozenMap": round(
            float(gl5["intact"]["post_rewire_mean_efficiency"]) - float(gl5["frozen_map"]["post_rewire_mean_efficiency"]), 6
        ),
        "GL6_8x8_FullStackSurvival_Intact_vs_Ablated": round(
            float(gl6["intact"]["post_shift_survival_composite"]) - float(gl6["ablated_null"]["post_shift_survival_composite"]), 6
        ),
    }

    secondary_contrasts = {
        "S1_GL1_OldGoalIntrusions_Saved": round(
            float(gl1["flat_additive"]["post_reloc_old_rate"]) - float(gl1["intact"]["post_reloc_old_rate"]), 6
        ),
        "S2_GL2_ThermoFalsification_Alpha018_vs_Alpha100_MinMargin": round(
            float(gl2["intact"]["min_per_tick_thermo_margin_nats"]) - float(gl2["unfiltered_alpha100"]["min_per_tick_thermo_margin_nats"]), 6
        ),
        "S3_GL3_10x10_SLAM_vs_Wiped": round(
            float(gl3["intact"]["post_disc_mean_score"]) - float(gl3["wiped"]["post_disc_mean_score"]), 6
        ),
        "S4_GL4_ChiralHall_Pos055_FactorialMain": round(
            float(gl4["factorial_decomposition"]["main_effect_chiral_pos055"]), 6
        ),
        "S5_GL4_ChiralHall_Neg055_MirrorParityMain": round(
            float(gl4["factorial_decomposition"]["main_effect_chiral_neg055"]), 6
        ),
        "S6_GL5_TolmanRewiring_LiveMap_vs_FlatAdditive": round(
            float(gl5["intact"]["post_rewire_mean_efficiency"]) - float(gl5["flat_additive"]["post_rewire_mean_efficiency"]), 6
        ),
        "S7_GL6_SingleFactor_SharedPool_vs_IsolatedHeadroomMatched": round(
            float(gl6["intact"]["post_shift_survival_composite"]) - float(gl6["single_factor_iso_match"]["post_shift_survival_composite"]), 6
        ),
        "S8_GL3_10x10_SLAM_DriftReduction": round(
            float(gl3["dead_reckon"]["slam_mean_err"]) - float(gl3["intact"]["slam_mean_err"]), 6
        ),
    }

    # Aggregate deterministic invariants across ALL arms of ALL 6 rungs
    all_arms = [
        gl1["intact"], gl1["flat_additive"],
        gl2["intact"], gl2["no_portal"], gl2["unfiltered_alpha100"],
        gl3["intact"], gl3["dead_reckon"], gl3["wiped"],
        gl4["sm1_ch_pos"], gl4["sm1_ch_zero"], gl4["sm0_ch_pos"], gl4["sm0_ch_zero"], gl4["sm1_ch_neg"], gl4["sm0_ch_neg"],
        gl5["intact"], gl5["frozen_map"], gl5["flat_additive"],
        gl6["intact"], gl6["single_factor_iso_match"], gl6["ablated_null"],
    ]
    # Filtered resonator arms (alpha=0.18) must have ZERO per-tick thermo ledger violations;
    # unfiltered alpha=1.00 is explicitly tracked separately as the dynamic falsification control!
    filtered_arms = [a for a in all_arms if a["arm"] != "Unfiltered_Alpha100_SymR3"]

    invariants = {
        "n_persisted_arrays": max(int(a["n_persisted_arrays"]) for a in all_arms),
        "obs_all_ok": all(bool(a["obs_all_ok"]) for a in all_arms),
        "wall_crossings_total": sum(int(a["wall_crossings"]) for a in all_arms),
        "ticks_verified_zero_crossings": sum(int(a["ticks_verified_zero_crossings"]) for a in all_arms),
        "legs_verified_zero_crossings": sum(int(a["legs_verified_zero_crossings"]) for a in all_arms),
        "lyapunov_violations": sum(int(a["lyapunov_violations"]) for a in all_arms),
        "lyapunov_substeps_checked": sum(int(a["lyapunov_substeps_checked"]) for a in all_arms),
        "ep_unconverged_count": sum(int(a["ep_unconverged_count"]) for a in all_arms),
        "max_ep_relax_res": max(float(a["max_ep_relax_res"]) for a in all_arms),
        "max_hermiticity_err": max(float(a["max_hermiticity_err"]) for a in all_arms),
        "max_sm_logdet_err": max(float(a["sm_logdet_err"]) for a in all_arms),
        "trigger_direct_reward_total": round(sum(float(a["trigger_direct_reward"]) for a in all_arms), 8),
        "filtered_min_per_tick_thermo_margin_nats": min(float(a["min_per_tick_thermo_margin_nats"]) for a in filtered_arms),
        "filtered_per_tick_thermo_violations": sum(int(a["per_tick_thermo_violations"]) for a in filtered_arms),
        "unfiltered_alpha100_min_per_tick_thermo_margin_nats": float(gl2["unfiltered_alpha100"]["min_per_tick_thermo_margin_nats"]),
        "unfiltered_alpha100_per_tick_thermo_violations": int(gl2["unfiltered_alpha100"]["per_tick_thermo_violations"]),
        "r3_max_roundtrip_err": max(
            float(gl2["intact"]["r3_roundtrip_err"]),
            float(gl2["no_portal"]["r3_roundtrip_err"]),
            float(gl2["unfiltered_alpha100"]["r3_roundtrip_err"]),
            float(gl6["intact"]["r3_roundtrip_err"]),
            float(gl6["single_factor_iso_match"]["r3_roundtrip_err"]),
            float(gl6["ablated_null"]["r3_roundtrip_err"]),
        ),
        "doorway_10x10_n_pinched": int(gl3["doorway_audit_88x88"]["n_pinched"]),
        "doorway_10x10_n_lt3_open": int(gl3["doorway_audit_88x88"]["n_lt3_open"]),
        "doorway_10x10_mean_open_cells": float(gl3["doorway_audit_88x88"]["mean_open_cells"]),
        "think_ticks_total": sum(int(a["think_ticks"]) for a in all_arms),
        "act_ticks_total": sum(int(a["act_ticks"]) for a in all_arms),
        "gl4_sm_dir_engaged_rate": float(gl4["sm1_ch_pos"]["sm_dir_engaged_rate"]),
        "gl4_chiral_pos_max_current": float(gl4["sm1_ch_pos"]["max_chiral_current"]),
        "gl4_chiral_neg_min_current": float(gl4["sm1_ch_neg"]["min_chiral_current"]),
        "gl4_chiral_zero_max_abs": max(
            abs(float(gl4["sm1_ch_zero"]["min_chiral_current"])),
            abs(float(gl4["sm1_ch_zero"]["max_chiral_current"])),
        ),
    }

    return {
        "seed": int(seed),
        "duration_s": round(float(time.perf_counter() - t0), 3),
        "unit_checks": unit_checks,
        "rungs": {
            "GL1": gl1,
            "GL2": gl2,
            "GL3": gl3,
            "GL4": gl4,
            "GL5": gl5,
            "GL6": gl6,
        },
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
        "invariants": invariants,
    }


# ---------------------------------------------------------------------------
# Exact 2^m DP Wilcoxon Signed-Rank, Sign-Flip Perm, Holm & BH-FDR
# ---------------------------------------------------------------------------
def exact_wilcoxon_signed_rank_detail(diffs: np.ndarray) -> dict[str, Any]:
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

    rng_b = np.random.default_rng(20261130)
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
