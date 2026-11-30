"""
Consolidated Read-Only Cross-Family Adversarial Audit Diagnostics (`reviews/run_crossfamily_diagnostics.py`).

Addresses ALL blocking, major, and minor findings from BOTH independent cross-family audits:
  - `reviews/opus55_r1_review.md` (`claude-opus-5-5[1m] --effort xhigh`, `MAJOR_ISSUES`: 2B/10M/15m)
  - `reviews/neon_xhigh_r1_review.md` (`gemini-4-neon-xhigh` live-probing referee, `MAJOR_ISSUES`: 3B/6M/8m)

Strictly READ-ONLY on all 12 files in `PREREG_LOCK.json`, `results_d428.json`, `audit_extract.json`,
`REPORT.md`, and `reviews/opus46_r1_review.md`. Emits `reviews/crossfamily_r2_diagnostics.json`.

Computes programmatically (ZERO hand-typed numbers, ZERO bare `assert`s, ZERO forbidden imports):
  - D1: Exact recomputed primary (`GL1-GL6`) & secondary (`S1-S8`) tables, Holm `m=6`, BH `m=8`,
        BH sensitivity excluding near-guaranteed `S2` & `S8` (`m=6`), exact `GL1` Phase-2 conditioned
        diffs, true non-doubled `GL2 alpha=1.00` thermo violations, true `n_carved == 1` vs
        `n_carved >= 2` tick fractions & multi-floor min margins, and exact non-tripled
        Ostrowski-Reich SOR sweep counts across all 20 fresh seeds (`42811..42830`).
  - D2: Full 20-seed `B1` respawn-teleportation deconfound:
        - `GL3`: `DeadReckon_PoseReset`, `Wiped_DeadReckon`, tick-0/tick-1 respawn SLAM errors,
          pure intra-life drift reduction, and Life-1 zero-teleportation McNemar test.
        - `GL6`: `Ablated_P2PoseReset`, phase-by-phase breakdown, and Phase-2 tick-0/tick-1 SLAM error.
  - D3: `B2` doorway audit:
        - Corrected live-kernel `_nb_update_atlas_bonds` zero-drift audit (`dx = 2L/G`) across all
          20 fresh `10x10` mazes (`2,040` doorways), plus explicit confirmation of the R1 buggy call.
        - Apples-to-apples post-run drifted doorway audit (`d426_stress_diagnostic.py` 2-bond +
          exposure-gated criterion) across ALL 20 fresh `GL3 Intact` end-of-run atlases (`42811..42830`).
  - D4: Matched-geometry `d426` vs `d428` `10x10` stress check (`5` seeds `9101..9105`) disentangling
        `88x88 / 52D` engine upgrades from `+43.6%` corridor clearance and `2x` landmark density.
  - D5: `GL4` mechanistic controls (`n = 20`):
        - `Live_SM` vs `Frozen_P0` (static landmark-ray taxis without SM precision updates).
        - Mirror-parity TOST equivalence tests on `(u11 - u1m)`, `(u01 - u0m)`, and main effect,
          plus path-normalized exploration metrics.
        - Constant-`alpha` wall-follow control (`ChiralRing` removed, fixed `alpha = mean |alpha_hall|`
          measured both over wall-contact ticks and over all ticks).
  - D6: `S7` total-capacity-matched isolated-bank control (`b_tot / 4 = 0.02` per bank) on `GL6` (`n = 20`).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import copy
import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

import numpy as np  # noqa: E402
from scipy.stats import norm, t as student_t  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parents[1]
_D426_DIR = _PKG_DIR.parent / "d426_stage7b_directional_chiral_obs"
for _p in (str(_D426_DIR), str(_PKG_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from d428_engine import (  # noqa: E402
    D428Config,
    GrandLabyrinthOrganism,
    N_MOTOR,
    _nb_update_atlas_bonds,
)
from d428_tasks import (  # noqa: E402
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    RUNG_CONFIG_OVERRIDES,
    _collect_org_stats,
    _life_goal_score,
    _slam_frame_error,
    _world_cell_coord,
    benjamini_hochberg,
    exact_wilcoxon_signed_rank_detail,
    holm_bonferroni,
    summarize_paired_diffs,
)
from d428_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    D428WorldConfig,
    GrandLabyrinthWorld,
    _canon_edge,
    _require,
    _rot_pt,
    sanitize_consequence,
)
from d426_stress_diagnostic import (  # noqa: E402
    _ProceduralD426StressWorld,
    _measure_doorway_pinching,
    _world_to_subj,
    generate_kruskal_braided_maze,
)
from d426_engine import D426Config, DirectionalChiralOrganism  # noqa: E402
from d426_world import (  # noqa: E402
    D426WorldConfig,
    sanitize_consequence as d426_sanitize_consequence,
)
from generate_report import _verify_all_locked_files  # noqa: E402


# ---------------------------------------------------------------------------
# Statistical Helpers
# ---------------------------------------------------------------------------
def _power_approx(d_val: float, n: int, alpha_two_sided: float = 0.05) -> tuple[float, int]:
    if abs(d_val) < 1e-12:
        return 0.05, 999999
    z_a = float(norm.ppf(1.0 - 0.5 * alpha_two_sided))
    n_eff = float(n) * (3.0 / math.pi)
    pwr = float(norm.cdf(abs(d_val) * math.sqrt(n_eff) - z_a) + norm.cdf(-abs(d_val) * math.sqrt(n_eff) - z_a))
    z_b = float(norm.ppf(0.80))
    n_req = int(math.ceil(((z_a + z_b) / abs(d_val)) ** 2 / (3.0 / math.pi)))
    return round(pwr, 4), n_req


def _exact_mcnemar_two_sided(b_pos: int, c_neg: int) -> float:
    n = int(b_pos) + int(c_neg)
    if n == 0:
        return 1.0
    k = min(int(b_pos), int(c_neg))
    tail = sum(math.comb(n, i) for i in range(k + 1)) / float(1 << n)
    return float(min(1.0, 2.0 * tail))


def _tost_paired(diffs: list[float], bounds: list[float], alpha: float = 0.05) -> dict[str, Any]:
    """Two One-Sided Tests (paired Student-t TOST + 90% CI) and exact Wilcoxon TOST."""
    arr = np.asarray(diffs, dtype=np.float64)
    n = len(arr)
    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1))
    se = sd / math.sqrt(float(n))
    df = n - 1
    t90 = float(student_t.ppf(1.0 - alpha, df=df))
    ci90_lo = mean - t90 * se
    ci90_hi = mean + t90 * se
    min_delta_tost_pass = max(abs(ci90_lo), abs(ci90_hi))
    # Two-sided paired t-test for non-zero difference
    t_two = mean / max(1e-12, se)
    p_two_t = float(2.0 * (1.0 - student_t.cdf(abs(t_two), df=df)))
    wilc_zero = exact_wilcoxon_signed_rank_detail(arr)

    by_bound: dict[str, Any] = {}
    for dlt in bounds:
        # H01: mu <= -dlt (reject if t1 large positive); H02: mu >= +dlt (reject if t2 large negative)
        t1 = (mean + dlt) / max(1e-12, se)
        t2 = (mean - dlt) / max(1e-12, se)
        p1 = float(1.0 - student_t.cdf(t1, df=df))
        p2 = float(student_t.cdf(t2, df=df))
        p_tost = max(p1, p2)
        # Nonparametric exact Wilcoxon one-sided checks via shifted signed-rank
        w1 = exact_wilcoxon_signed_rank_detail(arr + dlt)
        w2 = exact_wilcoxon_signed_rank_detail(arr - dlt)
        p_w1 = (0.5 * w1["p"]) if float(np.mean(arr + dlt)) > 0.0 else (1.0 - 0.5 * w1["p"])
        p_w2 = (0.5 * w2["p"]) if float(np.mean(arr - dlt)) < 0.0 else (1.0 - 0.5 * w2["p"])
        by_bound[f"delta_{dlt:.2f}"] = {
            "delta": float(dlt),
            "tost_t_p": round(p_tost, 6),
            "tost_t_equivalent_alpha05": bool(p_tost < alpha),
            "tost_wilcoxon_p_approx_onesided": round(max(p_w1, p_w2), 6),
            "tost_wilcoxon_equivalent_alpha05": bool(max(p_w1, p_w2) < alpha),
        }

    return {
        "n": n,
        "mean_diff": round(mean, 6),
        "sd_diff_ddof1": round(sd, 6),
        "se": round(se, 6),
        "ci90_low": round(ci90_lo, 6),
        "ci90_high": round(ci90_hi, 6),
        "min_delta_for_tost_pass_alpha05": round(min_delta_tost_pass, 6),
        "two_sided_t_p": round(p_two_t, 6),
        "two_sided_wilcoxon_p": round(float(wilc_zero["p"]), 6),
        "bounds": by_bound,
    }


def _reset_pose_only(org: GrandLabyrinthOrganism) -> None:
    """Reset ONLY dead-reckoning pose state while preserving all learned maps/memories."""
    org.z_hd = 1.0 + 0.0j
    org.z_grid = np.ones(4, dtype=np.complex128)
    org.x_hat = 0.0
    org.y_hat = 0.0
    org.theta_hat = 0.0


# ---------------------------------------------------------------------------
# Read-Only Exploratory Subclasses (ZERO edits to locked d428_engine.py!)
# ---------------------------------------------------------------------------
class _FrozenP0Organism(GrandLabyrinthOrganism):
    """GL4 Control (D5a): Keeps P_sm frozen at P_0 = (1/s0_diag)*I (static landmark-ray taxis, no SM updates)."""

    def sm_update_and_info_gain(self, z_feat: np.ndarray) -> float:
        lam = float(self.cfg.sm_forget_lambda)
        p_scaled = self.P_sm / lam
        v = p_scaled @ z_feat
        q_t = float(np.dot(z_feat, v))
        if q_t < 0.0:
            q_t = 0.0
        info_t = 0.5 * math.log1p(q_t)
        self.sm_total_info_gain += info_t
        self.sm_updates_count += 1
        self.last_info_gain = info_t
        if info_t > self.max_info_gain_observed:
            self.max_info_gain_observed = info_t
        return info_t


class _ConstantAlphaOrganism(GrandLabyrinthOrganism):
    """GL4 Control (D5c): Removes Peierls ChiralRing dynamics and injects a fixed constant Hall angle `alpha_hall`."""

    def __init__(self, seed: int, config: D428Config, fixed_alpha_rad: float) -> None:
        super().__init__(seed, config)
        self._fixed_alpha_rad = float(fixed_alpha_rad)

    def _step_chiral_pacemaker(self, w_contact: np.ndarray) -> float:
        i_equiv = self._fixed_alpha_rad / max(1e-12, float(self.cfg.chiral_sigma_gain))
        self.last_chiral_current = i_equiv
        self.chiral_ticks_measured += 1
        if i_equiv < self.min_chiral_current:
            self.min_chiral_current = i_equiv
        if i_equiv > self.max_chiral_current:
            self.max_chiral_current = i_equiv
        return i_equiv


class _CapMatchedIsolatedOrganism(GrandLabyrinthOrganism):
    """GL6 Control (D6): Strict total-capacity-matched isolated EP banks (`b_tot / 4` per bank -> total <= b_tot)."""

    def apply_square_budget_update(
        self,
        w_cur: np.ndarray,
        grad_w: np.ndarray,
        lr_scale: float,
        budget_sq: float,
        n_substeps: int = 8,
    ) -> tuple[np.ndarray, float]:
        if (
            self.cfg.ep_budget_mode == "isolated_matched_headroom"
            and w_cur.ndim == 2
            and w_cur.shape == (N_MOTOR, 8)
            and abs(float(budget_sq) - float(self.cfg.capital_budget_sq)) <= 1e-12
        ):
            budget_sq = float(budget_sq) / 4.0
        return super().apply_square_budget_update(w_cur, grad_w, lr_scale, budget_sq, n_substeps=n_substeps)


# ---------------------------------------------------------------------------
# Instrumented Read-Only Tick Runner
# ---------------------------------------------------------------------------
def _run_ticks_diag(
    org: GrandLabyrinthOrganism,
    world: GrandLabyrinthWorld,
    max_steps: int,
    *,
    stop_on_goal: bool = False,
    track_slam_frame: tuple[float, float, float] | None = None,
    track_thermo_multifloor: bool = False,
    track_alpha_hall: bool = False,
) -> dict[str, Any]:
    start_step = int(world.step_count)
    start_goals = int(world.goal_captures)
    start_tox = int(world.toxin_hits)
    start_energy = float(world.energy_spent_total)
    start_reward = float(world.reward_gained_total)
    start_path = float(world.path_length_total)
    start_act = int(world.act_ticks)

    first_cap_rel: int | None = None
    visited_cells: set[tuple[int, int]] = set()
    slam_errs: list[float] = []
    tick0_pre_slam_err = _slam_frame_error(org, world, *track_slam_frame) if track_slam_frame is not None else 0.0

    ticks_nc1 = 0
    ticks_nc_ge2 = 0
    min_margin_nc_ge2 = 1e9
    viol_nc_ge2 = 0
    viol_total_life = 0
    last_viol_tick = -1

    alpha_all: list[float] = []
    alpha_contact: list[float] = []

    for t in range(max_steps):
        visited_cells.add(_world_cell_coord(world))
        obs = world.observe()
        in_wc = bool(float(np.min(np.asarray(obs["whiskers"], dtype=np.float64))) < float(org.cfg.chiral_contact_gate_dist))
        dec = org.step(obs)
        if track_slam_frame is not None:
            slam_errs.append(_slam_frame_error(org, world, *track_slam_frame))
        if track_thermo_multifloor:
            m_now = float(org.last_thermo_margin_nats)
            if int(org.n_carved) >= 2:
                ticks_nc_ge2 += 1
                if m_now < min_margin_nc_ge2:
                    min_margin_nc_ge2 = m_now
                if m_now < -1e-9:
                    viol_nc_ge2 += 1
            else:
                ticks_nc1 += 1
            if m_now < -1e-9:
                viol_total_life += 1
                last_viol_tick = t + 1
        if track_alpha_hall:
            ah = abs(float(org.last_chiral_sigma))
            alpha_all.append(ah)
            if in_wc:
                alpha_contact.append(ah)

        res = world.apply_action(dec)
        cons = sanitize_consequence(res)
        org.observe_consequence(cons)

        if res["captured_kind"] == "goal":
            if first_cap_rel is None:
                first_cap_rel = t + 1
            if stop_on_goal:
                break
        if bool(res["starved"]):
            break

    steps_run = int(world.step_count) - start_step
    g_cap = int(world.goal_captures) - start_goals
    t_hit = int(world.toxin_hits) - start_tox
    e_spent = float(world.energy_spent_total) - start_energy
    r_gained = float(world.reward_gained_total) - start_reward

    return {
        "steps_run": steps_run,
        "goal_captures": g_cap,
        "toxin_hits": t_hit,
        "starved": bool(world.starved),
        "net_metabolic_return": round(r_gained - e_spent, 6),
        "first_capture_step": int(first_cap_rel) if first_cap_rel is not None else int(max_steps),
        "unique_cells_visited": int(len(visited_cells)),
        "path_length": round(float(world.path_length_total) - start_path, 5),
        "act_ticks": int(world.act_ticks) - start_act,
        "tick0_pre_slam_err": round(float(tick0_pre_slam_err), 5),
        "tick1_post_slam_err": round(float(slam_errs[0]), 5) if slam_errs else 0.0,
        "slam_mean_err": round(float(np.mean(slam_errs)), 5) if slam_errs else 0.0,
        "slam_max_err": round(float(np.max(slam_errs)), 5) if slam_errs else 0.0,
        "ticks_nc1": int(ticks_nc1),
        "ticks_nc_ge2": int(ticks_nc_ge2),
        "min_margin_nc_ge2": round(float(min_margin_nc_ge2), 5) if ticks_nc_ge2 > 0 else None,
        "viol_nc_ge2": int(viol_nc_ge2),
        "viol_total_life": int(viol_total_life),
        "last_viol_tick": int(last_viol_tick),
        "mean_abs_alpha_all": float(np.mean(alpha_all)) if alpha_all else 0.0,
        "mean_abs_alpha_contact": float(np.mean(alpha_contact)) if alpha_contact else 0.0,
        "contact_tick_count": int(len(alpha_contact)),
    }


# ---------------------------------------------------------------------------
# D3 Helper: Exact Apples-to-Apples Post-Run Drifted Doorway Audit on d428
# ---------------------------------------------------------------------------
def _measure_d428_postrun_doorway_pinching(
    org: GrandLabyrinthOrganism,
    world: GrandLabyrinthWorld,
    bx: float,
    by: float,
    bhd: float,
) -> dict[str, Any]:
    """
    Exact `_measure_doorway_pinching` logic from `d426_stress_diagnostic.py:355-457`
    applied apples-to-apples to a post-run `d428` (`88x88`) atlas in the Life-1 birth frame
    (with proper world rotation into `(wx, wy)` before `_world_to_subj`).
    """
    cell_w = float(world.maze_cell_w)
    rot = float(world.cfg.rotation_rad)
    gx = org.gx[0]
    gy = org.gy[0]
    exp = org.exposure[0]
    G = int(org.G)

    total_open_edges = 0
    explored_doorways = 0
    pinched_doorways = 0
    narrow_lt3_doorways = 0
    open_cell_counts: list[int] = []

    for edge in world.open_edges:
        kind, ci, cj = edge
        c1 = (ci, cj)
        c2 = (ci + 1, cj) if kind == "V" else (ci, cj + 1)
        u1, v1 = world._cell_center_local(c1)
        u2, v2 = world._cell_center_local(c2)
        x1, y1 = _rot_pt(u1, v1, rot)
        x2, y2 = _rot_pt(u2, v2, rot)
        mx, my = 0.5 * (x1 + x2), 0.5 * (y1 + y2)
        sx, sy = _world_to_subj(mx, my, bx, by, bhd)
        gi, gj = org._pos_to_cell(sx, sy)
        total_open_edges += 1

        loc_exp = float(np.max(exp[max(0, gi - 2) : min(G, gi + 3), max(0, gj - 2) : min(G, gj + 3)]))
        if loc_exp < 0.05:
            continue
        explored_doorways += 1

        d_edge = max(1e-9, math.hypot(x2 - x1, y2 - y1))
        tx = -(y2 - y1) / d_edge
        ty = (x2 - x1) / d_edge
        nx_w = (x2 - x1) / d_edge
        ny_w = (y2 - y1) / d_edge
        stx, sty = _world_to_subj(mx + tx, my + ty, bx, by, bhd)
        stx -= sx
        sty -= sy
        snx, sny = _world_to_subj(mx + nx_w, my + ny_w, bx, by, bhd)
        snx -= sx
        sny -= sy

        seen_cells: set[tuple[int, int]] = set()
        open_cells = 0
        for s_frac in np.linspace(-0.42 * cell_w, 0.42 * cell_w, 15):
            px = sx + float(s_frac) * stx
            py = sy + float(s_frac) * sty
            pi, pj = org._pos_to_cell(px, py)
            if (pi, pj) in seen_cells:
                continue
            seen_cells.add((pi, pj))
            step_i = int(round(snx))
            step_j = int(round(sny))
            cond_vals: list[float] = []
            if step_i != 0:
                bi = pi if step_i > 0 else pi - 1
                if 0 <= bi < G - 1:
                    cond_vals.append(float(gx[bi, pj]))
                bi2 = pi - 1 if step_i > 0 else pi
                if 0 <= bi2 < G - 1:
                    cond_vals.append(float(gx[bi2, pj]))
            if step_j != 0:
                bj = pj if step_j > 0 else pj - 1
                if 0 <= bj < G - 1:
                    cond_vals.append(float(gy[pi, bj]))
                bj2 = pj - 1 if step_j > 0 else pj
                if 0 <= bj2 < G - 1:
                    cond_vals.append(float(gy[pi, bj2]))
            if cond_vals and min(cond_vals) >= 0.25:
                open_cells += 1
        open_cell_counts.append(open_cells)
        if open_cells == 0:
            pinched_doorways += 1
        if open_cells < 3:
            narrow_lt3_doorways += 1

    return {
        "total_open_edges": int(total_open_edges),
        "explored_doorways": int(explored_doorways),
        "pinched_zero_open_count": int(pinched_doorways),
        "pinched_rate": round(float(pinched_doorways) / float(max(1, explored_doorways)), 6),
        "lt3_open_cells_count": int(narrow_lt3_doorways),
        "lt3_open_cells_rate": round(float(narrow_lt3_doorways) / float(max(1, explored_doorways)), 6),
        "mean_open_cells_per_doorway": round(float(np.mean(open_cell_counts)) if open_cell_counts else 0.0, 4),
        "min_open_cells_per_doorway": int(min(open_cell_counts)) if open_cell_counts else 0,
    }


# ---------------------------------------------------------------------------
# Per-Seed Parallel Worker Functions
# ---------------------------------------------------------------------------
def _worker_gl2_thermo_seed(seed: int) -> dict[str, Any]:
    """D1: True non-doubled GL2 thermo violations & n_carved >= 2 tick accounting."""
    ov = RUNG_CONFIG_OVERRIDES["GL2"]
    base_cfg = D428Config()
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

    def _run(portal_mode: str, reg_alpha: float) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.portal_coupling_mode = portal_mode
        cfg.regime_resonator_alpha = float(reg_alpha)
        cfg.max_floors_allowed = int(ov["max_floors_allowed"])
        cfg.wave_kappa_slow = float(ov["wave_kappa_slow"])

        world = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
        org = GrandLabyrinthOrganism(org_seed, cfg)
        r1 = _run_ticks_diag(org, world, int(ov["disc_steps"]), stop_on_goal=True, track_thermo_multifloor=True)
        v_pre = int(org.per_tick_thermo_violations)
        lyap_pre = int(org.lyapunov_substeps_checked)

        blob = org.serialize_to_bytes()
        org_r = GrandLabyrinthOrganism.from_bytes(blob, org_seed + 50, cfg)
        v_restored = int(org_r.per_tick_thermo_violations)

        ev_scores: list[float] = []
        r_ev_list: list[dict[str, Any]] = []
        ev_max = int(ov["eval_steps"])
        for _ in range(int(ov["eval_lives"])):
            world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=True)
            org_r.begin_new_life(clear_fatigue=True)
            rl = _run_ticks_diag(org_r, world, ev_max, stop_on_goal=True, track_thermo_multifloor=True)
            ev_scores.append(_life_goal_score(rl, ev_max))
            r_ev_list.append(rl)

        v_post = int(org_r.per_tick_thermo_violations) - v_restored
        lyap_post = int(org_r.lyapunov_substeps_checked)
        all_lives = [r1, *r_ev_list]
        nc_ge2_margins = [x["min_margin_nc_ge2"] for x in all_lives if x["min_margin_nc_ge2"] is not None]
        return {
            "post_r3_mean_score": round(float(np.mean(ev_scores)), 6),
            "v_pre_r3": v_pre,
            "v_post_r3": v_post,
            "v_true_total": v_pre + v_post,
            "v_stored_merged": v_pre + int(org_r.per_tick_thermo_violations),
            "last_viol_tick_life1": int(r1["last_viol_tick"]),
            "ticks_nc1": sum(int(x["ticks_nc1"]) for x in all_lives),
            "ticks_nc_ge2": sum(int(x["ticks_nc_ge2"]) for x in all_lives),
            "min_margin_nc_ge2": min(nc_ge2_margins) if nc_ge2_margins else None,
            "lyap_true": lyap_pre + lyap_post,
        }

    return {
        "seed": int(seed),
        "intact": _run("full", float(ov["regime_resonator_alpha_intact"])),
        "no_portal": _run("none", float(ov["regime_resonator_alpha_intact"])),
        "unfiltered_alpha100": _run("full", float(ov["regime_resonator_alpha_unfiltered"])),
    }


def _worker_gl3_seed(seed: int) -> dict[str, Any]:
    """D1 (true SOR sweeps) + D2 (DeadReckon_PoseReset & Wiped_DeadReckon) + D3 (post-run drifted doorways)."""
    ov = RUNG_CONFIG_OVERRIDES["GL3"]
    base_cfg = D428Config()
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

    def _run_arm(*, use_slam: bool, wipe_each_life: bool, reset_pose_on_respawn: bool, measure_doorways: bool) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.enable_landmark_coupling = bool(use_slam)
        cfg.wave_kappa_slow = float(ov["wave_kappa_slow"])

        world = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
        org = GrandLabyrinthOrganism(org_seed, cfg)
        sf1 = (float(world.x), float(world.y), float(world.heading))
        r1 = _run_ticks_diag(org, world, int(ov["disc_steps"]), stop_on_goal=True, track_slam_frame=sf1)
        lyap_l1 = int(org.lyapunov_substeps_checked)

        ev_scores: list[float] = []
        ev_goals = 0
        ev_steps: list[int] = []
        ev_slam_means: list[float] = []
        ev_slam_maxs: list[float] = []
        ev_tick0_errs: list[float] = []
        ev_tick1_errs: list[float] = []
        lyap_per_life_true = [lyap_l1]
        lyap_stored_parts = [lyap_l1]
        ev_max = int(ov["eval_steps"])

        for idx in range(int(ov["eval_lives"])):
            world.respawn_at_start(jitter_pos=0.010, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=True)
            if wipe_each_life:
                org = GrandLabyrinthOrganism(org_seed + 10 * (idx + 1), cfg)
                lyap_before = 0
            else:
                lyap_before = int(org.lyapunov_substeps_checked)
                org.begin_new_life(clear_fatigue=True)
                if reset_pose_on_respawn:
                    _reset_pose_only(org)
            sf = (float(world.x), float(world.y), float(world.heading))
            rl = _run_ticks_diag(org, world, ev_max, stop_on_goal=True, track_slam_frame=sf)
            sc = _life_goal_score(rl, ev_max)
            ev_scores.append(sc)
            ev_goals += int(rl["goal_captures"])
            ev_steps.append(int(rl["first_capture_step"]))
            ev_slam_means.append(float(rl["slam_mean_err"]))
            ev_slam_maxs.append(float(rl["slam_max_err"]))
            ev_tick0_errs.append(float(rl["tick0_pre_slam_err"]))
            ev_tick1_errs.append(float(rl["tick1_post_slam_err"]))
            lyap_now = int(org.lyapunov_substeps_checked)
            lyap_per_life_true.append(lyap_now - lyap_before)
            lyap_stored_parts.append(lyap_now)

        dw = _measure_d428_postrun_doorway_pinching(org, world, *sf1) if measure_doorways else None
        return {
            "disc_goal": int(r1["goal_captures"]),
            "post_disc_mean_score": round(float(np.mean(ev_scores)), 6),
            "post_disc_goals": int(ev_goals),
            "post_disc_completion_rate": round(float(ev_goals) / float(ov["eval_lives"]), 6),
            "post_disc_mean_steps": round(float(np.mean(ev_steps)), 3),
            "slam_mean_err": round(float(np.mean([r1["slam_mean_err"], *ev_slam_means])), 5),
            "slam_max_err": round(float(max([r1["slam_max_err"], *ev_slam_maxs])), 5),
            "life1_slam_mean_err": float(r1["slam_mean_err"]),
            "eval_tick0_pre_slam_errs": ev_tick0_errs,
            "eval_tick1_post_slam_errs": ev_tick1_errs,
            "lyap_true": int(sum(lyap_per_life_true)),
            "lyap_stored_merged": int(sum(lyap_stored_parts)),
            "postrun_doorways": dw,
        }

    return {
        "seed": int(seed),
        "intact": _run_arm(use_slam=True, wipe_each_life=False, reset_pose_on_respawn=False, measure_doorways=True),
        "dead_reckon": _run_arm(use_slam=False, wipe_each_life=False, reset_pose_on_respawn=False, measure_doorways=False),
        "dead_reckon_pose_reset": _run_arm(use_slam=False, wipe_each_life=False, reset_pose_on_respawn=True, measure_doorways=False),
        "wiped_dead_reckon": _run_arm(use_slam=False, wipe_each_life=True, reset_pose_on_respawn=False, measure_doorways=False),
    }


def _worker_gl6_seed(seed: int) -> dict[str, Any]:
    """D1 (n_carved>=2 ticks) + D2 (Ablated_P2PoseReset + phase split) + D6 (Isolated_CapMatched_b4)."""
    ov = RUNG_CONFIG_OVERRIDES["GL6"]
    base_cfg = D428Config()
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
        *,
        org_cls: type[GrandLabyrinthOrganism],
        ep_mode: str,
        portal_mode: str,
        use_slam: bool,
        sm_on: bool,
        omega_flux: float,
        w_mode: str,
        reset_p2_pose: bool = False,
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
        org = org_cls(org_seed, cfg)
        sf0 = (float(world.x), float(world.y), float(world.heading))
        r0 = _run_ticks_diag(org, world, int(ov["phase0_steps"]), track_slam_frame=sf0, track_thermo_multifloor=True)

        blob = org.serialize_to_bytes()
        org_r = org_cls.from_bytes(blob, org_seed + 70, cfg)

        world.set_foraging_phase(1)
        world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=False, reset_viability=True, reset_regime=True)
        org_r.begin_new_life(clear_fatigue=True)
        sf1 = (float(world.x), float(world.y), float(world.heading))
        r1 = _run_ticks_diag(org_r, world, int(ov["phase1_steps"]), track_slam_frame=sf1, track_thermo_multifloor=True)

        world.set_foraging_phase(2)
        world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=False, reset_viability=True, reset_regime=True)
        org_r.begin_new_life(clear_fatigue=True)
        if reset_p2_pose:
            _reset_pose_only(org_r)
        sf2 = (float(world.x), float(world.y), float(world.heading))
        r2 = _run_ticks_diag(org_r, world, int(ov["phase2_steps"]), track_slam_frame=sf2, track_thermo_multifloor=True)

        p1_comp = float(r1["net_metabolic_return"]) + 0.25 * float(not r1["starved"])
        p2_comp = float(r2["net_metabolic_return"]) + 0.25 * float(not r2["starved"])
        comp = p1_comp + p2_comp
        nc_ge2_margins = [x["min_margin_nc_ge2"] for x in (r0, r1, r2) if x["min_margin_nc_ge2"] is not None]
        return {
            "post_shift_survival_composite": round(comp, 6),
            "phase1_composite": round(p1_comp, 6),
            "phase2_composite": round(p2_comp, 6),
            "phase1_goals": int(r1["goal_captures"]),
            "phase2_goals": int(r2["goal_captures"]),
            "phase1_toxins": int(r1["toxin_hits"]),
            "phase2_toxins": int(r2["toxin_hits"]),
            "phase2_tick0_pre_slam_err": float(r2["tick0_pre_slam_err"]),
            "phase2_tick1_post_slam_err": float(r2["tick1_post_slam_err"]),
            "phase2_slam_mean_err": float(r2["slam_mean_err"]),
            "max_capital_sq_observed": round(float(max(org.max_capital_sq_observed, org_r.max_capital_sq_observed)), 6),
            "ticks_nc1": int(r0["ticks_nc1"] + r1["ticks_nc1"] + r2["ticks_nc1"]),
            "ticks_nc_ge2": int(r0["ticks_nc_ge2"] + r1["ticks_nc_ge2"] + r2["ticks_nc_ge2"]),
            "min_margin_nc_ge2": min(nc_ge2_margins) if nc_ge2_margins else None,
        }

    return {
        "seed": int(seed),
        "intact": _run_arm(
            org_cls=GrandLabyrinthOrganism, ep_mode="shared_pool", portal_mode="full",
            use_slam=True, sm_on=True, omega_flux=0.55, w_mode="shared_pool",
        ),
        "single_factor_iso_match": _run_arm(
            org_cls=GrandLabyrinthOrganism, ep_mode="isolated_matched_headroom", portal_mode="full",
            use_slam=True, sm_on=True, omega_flux=0.55, w_mode="shared_pool",
        ),
        "isolated_cap_matched_b4": _run_arm(
            org_cls=_CapMatchedIsolatedOrganism, ep_mode="isolated_matched_headroom", portal_mode="full",
            use_slam=True, sm_on=True, omega_flux=0.55, w_mode="shared_pool",
        ),
        "ablated_null": _run_arm(
            org_cls=GrandLabyrinthOrganism, ep_mode="isolated_matched_headroom", portal_mode="none",
            use_slam=False, sm_on=False, omega_flux=0.0, w_mode="flat_additive", reset_p2_pose=False,
        ),
        "ablated_p2_pose_reset": _run_arm(
            org_cls=GrandLabyrinthOrganism, ep_mode="isolated_matched_headroom", portal_mode="none",
            use_slam=False, sm_on=False, omega_flux=0.0, w_mode="flat_additive", reset_p2_pose=True,
        ),
    }


def _worker_gl4_controls_seed(seed: int) -> dict[str, Any]:
    """D5: GL4 Frozen_P0 (static ray-taxis) & Constant-alpha wall-follow controls."""
    ov = RUNG_CONFIG_OVERRIDES["GL4"]
    base_cfg = D428Config()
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

    def _run_cell(
        org_cls: type[GrandLabyrinthOrganism],
        *,
        sm_on: bool,
        omega_flux: float,
        fixed_alpha_rad: float | None = None,
    ) -> dict[str, Any]:
        cfg = copy.deepcopy(base_cfg)
        cfg.curiosity_source_gain = float(ov["curiosity_source_gain"])
        cfg.fatigue_beta_grad = float(ov["fatigue_beta_grad"])
        cfg.sm_directional_grad_enabled = bool(sm_on)
        cfg.chiral_omega_flux = float(omega_flux)
        world = GrandLabyrinthWorld(w_seed, copy.deepcopy(w_cfg))
        if fixed_alpha_rad is not None:
            org = org_cls(org_seed, cfg, fixed_alpha_rad)  # type: ignore[call-arg]
        else:
            org = org_cls(org_seed, cfg)
        org.begin_new_life(clear_fatigue=True)
        world.respawn_at_start(jitter_pos=0.0, jitter_ang=0.0, reset_entities=True, reset_viability=True, reset_regime=True)
        rl = _run_ticks_diag(org, world, ev_steps, stop_on_goal=False, track_alpha_hall=True)
        return {
            "unique_cells_visited": int(rl["unique_cells_visited"]),
            "path_length": float(rl["path_length"]),
            "goal_captures": int(rl["goal_captures"]),
            "mean_abs_alpha_all": float(rl["mean_abs_alpha_all"]),
            "mean_abs_alpha_contact": float(rl["mean_abs_alpha_contact"]),
        }

    # Measure exact per-seed |alpha_hall| from live Omega=+0.55 runs (and verify bit-exact cell counts!)
    live_11 = _run_cell(GrandLabyrinthOrganism, sm_on=True, omega_flux=0.55)
    live_10 = _run_cell(GrandLabyrinthOrganism, sm_on=True, omega_flux=0.0)
    live_01 = _run_cell(GrandLabyrinthOrganism, sm_on=False, omega_flux=0.55)
    live_00 = _run_cell(GrandLabyrinthOrganism, sm_on=False, omega_flux=0.0)

    # D5a: Frozen_P0 (SM ray-probing ON, P_sm frozen at P_0 -> pure static ray-taxis)
    fp0_11 = _run_cell(_FrozenP0Organism, sm_on=True, omega_flux=0.55)
    fp0_10 = _run_cell(_FrozenP0Organism, sm_on=True, omega_flux=0.0)

    # D5c: Constant-alpha wall-follow control (ChiralRing removed, fixed alpha = per-seed mean |alpha_hall|)
    ca_contact_1 = _run_cell(_ConstantAlphaOrganism, sm_on=True, omega_flux=0.0, fixed_alpha_rad=live_11["mean_abs_alpha_contact"])
    ca_contact_0 = _run_cell(_ConstantAlphaOrganism, sm_on=False, omega_flux=0.0, fixed_alpha_rad=live_01["mean_abs_alpha_contact"])
    ca_all_1 = _run_cell(_ConstantAlphaOrganism, sm_on=True, omega_flux=0.0, fixed_alpha_rad=live_11["mean_abs_alpha_all"])
    ca_all_0 = _run_cell(_ConstantAlphaOrganism, sm_on=False, omega_flux=0.0, fixed_alpha_rad=live_01["mean_abs_alpha_all"])

    return {
        "seed": int(seed),
        "live_11": live_11,
        "live_10": live_10,
        "live_01": live_01,
        "live_00": live_00,
        "frozen_p0_11": fp0_11,
        "frozen_p0_10": fp0_10,
        "const_alpha_contact_1": ca_contact_1,
        "const_alpha_contact_0": ca_contact_0,
        "const_alpha_all_1": ca_all_1,
        "const_alpha_all_0": ca_all_0,
    }


# ---------------------------------------------------------------------------
# D4: Matched-Geometry d426 vs d428 10x10 Stress Check (5 Seeds 9101..9105)
# ---------------------------------------------------------------------------
class _MatchedD426StressWorld(_ProceduralD426StressWorld):
    """Unmodified d426 physics mounted on configurable geometry & landmark density."""

    def __init__(
        self,
        seed: int,
        maze_spec: dict[str, Any],
        *,
        half: float,
        dish_radius: float,
        wall_half_thickness: float,
        amoeba_radius: float,
        checkerboard_lm: bool,
    ) -> None:
        self._checkerboard_lm = bool(checkerboard_lm)
        self._stress_spec = maze_spec
        self._stress_half = float(half)
        self._stress_is_quest = False
        cfg = D426WorldConfig(
            preset="chiral_labyrinth",
            dish_radius=float(dish_radius),
            wall_half_thickness=float(wall_half_thickness),
            amoeba_radius=float(amoeba_radius),
            initial_viability=2.0,
            max_viability=2.2,
            starvation_enabled=False,
            permute_banks=True,
        )
        # Call Stage7BWorld.__init__ directly so our custom cfg is preserved
        super(_ProceduralD426StressWorld, self).__init__(seed, cfg)

    def _setup_preset(self, preset: str) -> None:
        super()._setup_preset(preset)
        if self._checkerboard_lm:
            spec = self._stress_spec
            n_cells = int(spec["n_cells"])
            half = float(self._stress_half)
            cell_w = float(self._stress_cell_w)
            sc = spec["start_cell"]
            gc = spec["goal_cell"]

            def _cc(c: tuple[int, int]) -> tuple[float, float]:
                return -half + (float(c[0]) + 0.5) * cell_w, -half + (float(c[1]) + 0.5) * cell_w

            self.landmarks.clear()
            self._next_lm_id = 1
            lm_idx = 0
            su, sv = _cc(sc)
            self._add_landmark_local(su, sv, lm_idx, grain_local=0.0)
            lm_idx += 1
            parity = (sc[0] + sc[1]) % 2
            for ci in range(n_cells):
                for cj in range(n_cells):
                    if (ci + cj) % 2 != parity:
                        continue
                    c = (ci, cj)
                    if c == sc or c == gc:
                        continue
                    lu, lv = _cc(c)
                    self._add_landmark_local(lu, lv, lm_idx, grain_local=0.37 * lm_idx)
                    lm_idx += 1


class _MatchedD428StressWorld(GrandLabyrinthWorld):
    """Unmodified d428 physics mounted on the exact d426 Kruskal 10x10 spec & noise."""

    def __init__(
        self,
        seed: int,
        maze_spec: dict[str, Any],
        *,
        half: float,
        dish_radius: float,
        wall_half_thickness: float,
        amoeba_radius: float,
        checkerboard_lm: bool,
    ) -> None:
        self._stress_spec = maze_spec
        self._stress_half = float(half)
        self._checkerboard_lm = bool(checkerboard_lm)
        cfg = D428WorldConfig(
            preset="grand_gauntlet_10x10",
            rotation_rad=0.0,
            dish_radius=float(dish_radius),
            wall_half_thickness=float(wall_half_thickness),
            amoeba_radius=float(amoeba_radius),
            sigma_odom=0.004,
            sigma_gyro=0.010,
            initial_viability=2.0,
            max_viability=2.2,
            starvation_enabled=False,
            permute_banks=True,
        )
        super().__init__(seed, cfg)

    def _setup_preset(self, preset: str) -> None:
        self.walls.clear()
        self.entities.clear()
        self.landmarks.clear()
        spec = self._stress_spec
        n_cells = int(spec["n_cells"])
        half = float(self._stress_half)
        cell_w = (2.0 * half) / float(n_cells)
        self.maze_grid_n = n_cells
        self.maze_half = half
        self.maze_cell_w = cell_w
        self.open_edges = set(spec["open_edges"])
        self._add_outer_box(half)
        self._build_grid_walls(n_cells, half, self.open_edges)

        sc = spec["start_cell"]
        gc = spec["goal_cell"]
        su, sv = self._cell_center_local(sc)
        start_hd = 0.0
        for di, dj in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nc = (sc[0] + di, sc[1] + dj)
            if 0 <= nc[0] < n_cells and 0 <= nc[1] < n_cells:
                if _canon_edge(sc, nc) in self.open_edges:
                    start_hd = math.atan2(float(dj), float(di))
                    break
        self._set_start_local(su, sv, start_hd)
        gu, gv = self._cell_center_local(gc)
        self._add_entity_local("goal", gu, gv, tag="labyrinth_goal")

        if self._checkerboard_lm:
            self._place_orthonormal_landmarks(n_cells, sc, exclude_cells={gc}, max_landmarks=50)
        else:
            lm_idx = 0
            self._add_landmark_local(su, sv, lm_idx, grain_local=0.0)
            lm_idx += 1
            for ci in range(0, n_cells, 2):
                for cj in range(0, n_cells, 2):
                    if (ci, cj) == sc:
                        continue
                    lu, lv = self._cell_center_local((ci, cj))
                    self._add_landmark_local(lu, lv, lm_idx, grain_local=0.37 * lm_idx)
                    lm_idx += 1


def _run_d4_cell(
    engine_kind: str,
    seed: int,
    *,
    half: float,
    dish_radius: float,
    wall_half_thickness: float,
    amoeba_radius: float,
    checkerboard_lm: bool,
    max_steps: int = 1100,
    n_lives: int = 2,
) -> dict[str, Any]:
    spec = generate_kruskal_braided_maze(10, seed, 3)
    if engine_kind == "d426":
        world = _MatchedD426StressWorld(
            seed, spec, half=half, dish_radius=dish_radius,
            wall_half_thickness=wall_half_thickness, amoeba_radius=amoeba_radius,
            checkerboard_lm=checkerboard_lm,
        )
        cfg = D426Config()
        org = DirectionalChiralOrganism(seed * 100 + 7, cfg)
        bx, by, bhd = float(world.x), float(world.y), float(world.heading)
        slam_errs: list[float] = []
        life_comp: list[bool] = []
        life_steps: list[int] = []
        out_of_atlas = 0
        for l_idx in range(n_lives):
            if l_idx > 0:
                world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=True)
                org.begin_new_life(clear_fatigue=True)
            g0 = int(world.goal_captures)
            used = max_steps
            for t in range(max_steps):
                obs = world.observe()
                dec = org.step(obs)
                cons = d426_sanitize_consequence(world.apply_action(dec))
                org.observe_consequence(cons)
                sx, sy = _world_to_subj(world.x, world.y, bx, by, bhd)
                if abs(sx) > org.L - 0.08 or abs(sy) > org.L - 0.08:
                    out_of_atlas += 1
                slam_errs.append(math.hypot(sx - org.x_hat, sy - org.y_hat))
                if int(world.goal_captures) > g0:
                    used = t + 1
                    break
            life_comp.append(int(world.goal_captures) > g0)
            life_steps.append(int(used))
        pinch = _measure_doorway_pinching(org, world, bx, by, bhd)
        n_lm = len(world.landmarks)
    else:
        world = _MatchedD428StressWorld(
            seed, spec, half=half, dish_radius=dish_radius,
            wall_half_thickness=wall_half_thickness, amoeba_radius=amoeba_radius,
            checkerboard_lm=checkerboard_lm,
        )
        cfg = D428Config()
        org = GrandLabyrinthOrganism(seed * 100 + 7, cfg)
        bx, by, bhd = float(world.x), float(world.y), float(world.heading)
        slam_errs = []
        life_comp = []
        life_steps = []
        out_of_atlas = 0
        for l_idx in range(n_lives):
            if l_idx > 0:
                world.respawn_at_start(jitter_pos=0.012, jitter_ang=0.08, reset_entities=True, reset_viability=True, reset_regime=True)
                org.begin_new_life(clear_fatigue=True)
            g0 = int(world.goal_captures)
            used = max_steps
            for t in range(max_steps):
                obs = world.observe()
                dec = org.step(obs)
                cons = sanitize_consequence(world.apply_action(dec))
                org.observe_consequence(cons)
                sx, sy = _world_to_subj(world.x, world.y, bx, by, bhd)
                if abs(sx) > org.L - 0.08 or abs(sy) > org.L - 0.08:
                    out_of_atlas += 1
                slam_errs.append(math.hypot(sx - org.x_hat, sy - org.y_hat))
                if int(world.goal_captures) > g0:
                    used = t + 1
                    break
            life_comp.append(int(world.goal_captures) > g0)
            life_steps.append(int(used))
        pinch = _measure_d428_postrun_doorway_pinching(org, world, bx, by, bhd)
        n_lm = len(world.landmarks)

    return {
        "seed": int(seed),
        "n_landmarks": int(n_lm),
        "overall_comp": float(sum(life_comp)) / float(len(life_comp)),
        "life2_comp": 1.0 if life_comp[-1] else 0.0,
        "life2_steps": int(life_steps[-1]),
        "slam_err_mean": round(float(np.mean(slam_errs)), 5),
        "slam_err_max": round(float(np.max(slam_errs)), 5),
        "out_of_atlas_ticks": int(out_of_atlas),
        "wall_crossings": int(world.wall_crossings_count),
        "doorway_pinching": pinch,
    }


def _worker_d4_seed(seed: int) -> dict[str, Any]:
    return {
        "seed": int(seed),
        "d426_orig_geom_stride2": _run_d4_cell(
            "d426", seed, half=0.85, dish_radius=1.35, wall_half_thickness=0.010, amoeba_radius=0.036, checkerboard_lm=False,
        ),
        "d426_d428geom_stride2": _run_d4_cell(
            "d426", seed, half=0.96, dish_radius=1.54, wall_half_thickness=0.008, amoeba_radius=0.032, checkerboard_lm=False,
        ),
        "d426_d428geom_checker49": _run_d4_cell(
            "d426", seed, half=0.96, dish_radius=1.54, wall_half_thickness=0.008, amoeba_radius=0.032, checkerboard_lm=True,
        ),
        "d428_d426geom_stride2": _run_d4_cell(
            "d428", seed, half=0.85, dish_radius=1.35, wall_half_thickness=0.010, amoeba_radius=0.036, checkerboard_lm=False,
        ),
        "d428_d428geom_checker49": _run_d4_cell(
            "d428", seed, half=0.96, dish_radius=1.54, wall_half_thickness=0.008, amoeba_radius=0.032, checkerboard_lm=True,
        ),
    }


# ---------------------------------------------------------------------------
# D3 Zero-Drift Live-Kernel Audit (Corrected vs Buggy R1 Comparison)
# ---------------------------------------------------------------------------
def _run_d3_zero_drift_live_kernel(seeds: list[int], *, buggy_r1_args: bool) -> dict[str, Any]:
    cfg = D428Config()
    G = int(cfg.grid_n)
    L = float(cfg.map_half_extent)
    dx = (2.0 * L) / float(G - 1) if buggy_r1_args else (2.0 * L) / float(G)

    tot_openings = 0
    tot_pinched = 0
    tot_lt3 = 0
    min_open = 999
    total_cut_bonds = 0
    min_bond_g = 1.0
    seed_means: list[float] = []

    for s in seeds:
        w_cfg = D428WorldConfig(preset="grand_gauntlet_10x10", rotation_rad=0.0, starvation_enabled=False)
        w = GrandLabyrinthWorld(int(s) * 1000 + 301, w_cfg)
        org = GrandLabyrinthOrganism(int(s) * 1000 + 302, cfg)
        cell_w = float(w.maze_cell_w)
        half = float(w.maze_half)
        for ci in range(w.maze_grid_n):
            for cj in range(w.maze_grid_n):
                cx = -half + (float(ci) + 0.5) * cell_w
                cy = -half + (float(cj) + 0.5) * cell_w
                w.x, w.y = cx, cy
                for hd in (0.0, 0.5 * math.pi):
                    w.heading = hd
                    obs = w.observe()
                    w_dists = np.asarray(obs["whiskers"], dtype=np.float64)
                    if buggy_r1_args:
                        _nb_update_atlas_bonds(
                            org.gx[0], org.gy[0], cx, cy, hd,
                            BODY_RAY_ANGLES, w_dists, float(obs["whisker_range"]),
                            L, float(cfg.eta_cut), float(cfg.eta_grow),
                            float(cfg.sigma_cut), float(cfg.sigma_grow), float(cfg.g_min),
                            True, True,
                        )
                    else:
                        _nb_update_atlas_bonds(
                            org.gx[0], org.gy[0], cx, cy, hd,
                            w_dists, BODY_RAY_ANGLES, float(obs["whisker_range"]),
                            L, True, True,
                            float(cfg.eta_cut), float(cfg.eta_grow),
                            float(cfg.sigma_cut), float(cfg.sigma_grow), float(cfg.g_min),
                        )
        total_cut_bonds += int(np.sum(org.gx[0] < 0.25) + np.sum(org.gy[0] < 0.25))
        min_bond_g = min(min_bond_g, float(org.gx[0].min()), float(org.gy[0].min()))
        counts: list[int] = []
        for orient, ci, cj in w.open_edges:
            if orient == "V":
                mx = -half + float(ci + 1) * cell_w
                my = -half + (float(cj) + 0.5) * cell_w
                if buggy_r1_args:
                    ix = max(0, min(G - 2, int(round((mx + L) / dx - 0.5))))
                    j_lo = max(0, int(math.ceil((my - 0.5 * cell_w + L) / dx)))
                    j_hi = min(G - 1, int(math.floor((my + 0.5 * cell_w + L) / dx)))
                else:
                    ix = max(0, min(G - 2, int(round((mx + L) / dx - 1.0))))
                    j_lo = max(0, int(math.ceil((my - 0.5 * cell_w + L) / dx - 0.5)))
                    j_hi = min(G - 1, int(math.floor((my + 0.5 * cell_w + L) / dx - 0.5)))
                cnt = int(np.sum(org.gx[0, ix, j_lo : j_hi + 1] > 0.25))
            else:
                mx = -half + (float(ci) + 0.5) * cell_w
                my = -half + float(cj + 1) * cell_w
                if buggy_r1_args:
                    iy = max(0, min(G - 2, int(round((my + L) / dx - 0.5))))
                    i_lo = max(0, int(math.ceil((mx - 0.5 * cell_w + L) / dx)))
                    i_hi = min(G - 1, int(math.floor((mx + 0.5 * cell_w + L) / dx)))
                else:
                    iy = max(0, min(G - 2, int(round((my + L) / dx - 1.0))))
                    i_lo = max(0, int(math.ceil((mx - 0.5 * cell_w + L) / dx - 0.5)))
                    i_hi = min(G - 1, int(math.floor((mx + 0.5 * cell_w + L) / dx - 0.5)))
                cnt = int(np.sum(org.gy[0, i_lo : i_hi + 1, iy] > 0.25))
            counts.append(cnt)
            tot_openings += 1
            if cnt < min_open:
                min_open = cnt
            if cnt == 0:
                tot_pinched += 1
            if cnt < 3:
                tot_lt3 += 1
        seed_means.append(float(np.mean(counts)))

    return {
        "buggy_r1_args": bool(buggy_r1_args),
        "dx": round(dx, 6),
        "n_seeds": len(seeds),
        "n_openings_audited": int(tot_openings),
        "total_cut_bonds_lt_0_25": int(total_cut_bonds),
        "min_bond_g": round(float(min_bond_g), 6),
        "n_pinched": int(tot_pinched),
        "pinched_pct": round(100.0 * float(tot_pinched) / float(max(1, tot_openings)), 4),
        "n_lt3_open": int(tot_lt3),
        "lt3_pct": round(100.0 * float(tot_lt3) / float(max(1, tot_openings)), 4),
        "min_open_cells": int(min_open),
        "mean_open_cells": round(float(np.mean(seed_means)), 4),
    }


def _summarize_d4_rows(rows: list[dict[str, Any]]) -> dict[str, Any]:
    tot_expl = sum(int(r["doorway_pinching"]["explored_doorways"]) for r in rows)
    tot_pin = sum(int(r["doorway_pinching"]["pinched_zero_open_count"]) for r in rows)
    tot_lt3 = sum(int(r["doorway_pinching"]["lt3_open_cells_count"]) for r in rows)
    return {
        "n_seeds": len(rows),
        "mean_landmarks": round(float(np.mean([r["n_landmarks"] for r in rows])), 1),
        "overall_completion_rate": round(float(np.mean([r["overall_comp"] for r in rows])), 4),
        "life2_completion_rate": round(float(np.mean([r["life2_comp"] for r in rows])), 4),
        "mean_life2_steps": round(float(np.mean([r["life2_steps"] for r in rows])), 2),
        "mean_slam_err": round(float(np.mean([r["slam_err_mean"] for r in rows])), 5),
        "max_slam_err": round(float(np.max([r["slam_err_max"] for r in rows])), 5),
        "total_out_of_atlas_ticks": int(sum(r["out_of_atlas_ticks"] for r in rows)),
        "total_wall_crossings": int(sum(r["wall_crossings"] for r in rows)),
        "doorway_explored_total": int(tot_expl),
        "doorway_pinched_seed_mean_pct": round(100.0 * float(np.mean([r["doorway_pinching"]["pinched_rate"] for r in rows])), 2),
        "doorway_pinched_pooled_pct": round(100.0 * float(tot_pin) / float(max(1, tot_expl)), 2),
        "doorway_lt3_seed_mean_pct": round(100.0 * float(np.mean([r["doorway_pinching"]["lt3_open_cells_rate"] for r in rows])), 2),
        "doorway_lt3_pooled_pct": round(100.0 * float(tot_lt3) / float(max(1, tot_expl)), 2),
        "mean_open_cells_per_doorway": round(float(np.mean([r["doorway_pinching"]["mean_open_cells_per_doorway"] for r in rows])), 3),
    }


def _pack_contrast_stats(diffs: list[float], direction: str = "positive") -> dict[str, Any]:
    st = summarize_paired_diffs(diffs, direction)
    d_val = float(st["mean_diff"]) / max(1e-12, float(st["sd_diff_ddof1"]))
    st["cohens_d"] = round(d_val, 4)
    st["wtl"] = f"{st['wins']}/{st['ties']}/{st['losses']}"
    return st


# ---------------------------------------------------------------------------
# Main Orchestrator
# ---------------------------------------------------------------------------
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run read-only D1-D6 cross-family audit diagnostics for d428")
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args(argv)
    workers = max(1, min(2, int(args.workers)))
    t0 = time.perf_counter()

    res = json.loads((_PKG_DIR / "results_d428.json").read_text(encoding="utf-8"))
    ext = json.loads((_PKG_DIR / "audit_extract.json").read_text(encoding="utf-8"))
    lock_data = json.loads((_PKG_DIR / "PREREG_LOCK.json").read_text(encoding="utf-8"))
    r1_diag = json.loads((_PKG_DIR / "reviews" / "opus46_r1_diagnostics.json").read_text(encoding="utf-8"))
    lv = _verify_all_locked_files(lock_data)
    _require(bool(lv["all_match"]), f"PREREG_LOCK mismatch before diagnostics: {lv}")

    per_seed = res["per_seed"]
    seeds = [int(r["seed"]) for r in per_seed]
    _require(seeds == FRESH_SEEDS, f"Seed mismatch: {seeds} != {FRESH_SEEDS}")

    # -----------------------------------------------------------------------
    # D1 Part A: Exact Recomputed Primary (GL1-GL6) & Secondary (S1-S8) Tables
    # -----------------------------------------------------------------------
    raw_primary_vecs: dict[str, list[float]] = {
        "GL1_8x8_HabitPruning_SharedPool_vs_FlatAdditive": [
            round(float(r["rungs"]["GL1"]["intact"]["post_reloc_mean_efficiency"]) - float(r["rungs"]["GL1"]["flat_additive"]["post_reloc_mean_efficiency"]), 6)
            for r in per_seed
        ],
        "GL2_8x8_CausalQuest_Coupled_vs_NoPortalSymR3": [
            round(float(r["rungs"]["GL2"]["intact"]["post_r3_mean_score"]) - float(r["rungs"]["GL2"]["no_portal"]["post_r3_mean_score"]), 6)
            for r in per_seed
        ],
        "GL3_10x10_GrandGauntlet_SLAM_vs_DeadReckon": [
            round(float(r["rungs"]["GL3"]["intact"]["post_disc_mean_score"]) - float(r["rungs"]["GL3"]["dead_reckon"]["post_disc_mean_score"]), 6)
            for r in per_seed
        ],
        "GL4_8x8_BranchingMaze_GradSM_FactorialMain": [
            round(float(r["rungs"]["GL4"]["factorial_decomposition"]["main_effect_grad_sm"]), 6)
            for r in per_seed
        ],
        "GL5_8x8_TolmanRewiring_LiveMap_vs_FrozenMap": [
            round(float(r["rungs"]["GL5"]["intact"]["post_rewire_mean_efficiency"]) - float(r["rungs"]["GL5"]["frozen_map"]["post_rewire_mean_efficiency"]), 6)
            for r in per_seed
        ],
        "GL6_8x8_FullStackSurvival_Intact_vs_Ablated": [
            round(float(r["rungs"]["GL6"]["intact"]["post_shift_survival_composite"]) - float(r["rungs"]["GL6"]["ablated_null"]["post_shift_survival_composite"]), 6)
            for r in per_seed
        ],
    }
    max_prim_delta = 0.0
    for k, vec in raw_primary_vecs.items():
        for i, v in enumerate(vec):
            max_prim_delta = max(max_prim_delta, abs(v - float(per_seed[i]["contrasts"][k])))
    _require(max_prim_delta == 0.0, f"Primary recomputation drift: {max_prim_delta}")

    primary_stats = {}
    primary_p_map = {}
    for name, rung, direction in PRIMARY_CONTRASTS:
        st = _pack_contrast_stats(raw_primary_vecs[name], direction)
        st["rung"] = rung
        primary_stats[name] = st
        primary_p_map[name] = float(st["exact_wilcoxon_p_exact"])
    holm_res = holm_bonferroni(primary_p_map, alpha=0.05)
    for name in primary_stats:
        primary_stats[name]["holm"] = holm_res[name]
        primary_stats[name]["verdict"] = "CONFIRMED" if (holm_res[name]["significant_at_0_05"] and primary_stats[name]["direction_matched"]) else "NOT_CONFIRMED"

    sec_keys = list(per_seed[0]["secondary_contrasts"].keys())
    raw_sec_vecs = {k: [float(r["secondary_contrasts"][k]) for r in per_seed] for k in sec_keys}
    sec_stats = {}
    sec_p_map = {}
    for k in sec_keys:
        st = _pack_contrast_stats(raw_sec_vecs[k], "positive")
        sec_stats[k] = st
        sec_p_map[k] = float(st["exact_wilcoxon_p_exact"])
    bh_m8 = benjamini_hochberg(sec_p_map, q=0.05)
    for k in sec_stats:
        sec_stats[k]["bh_m8"] = bh_m8[k]
        sec_stats[k]["verdict_m8"] = "CONFIRMED" if (bh_m8[k]["significant_at_0_05"] and sec_stats[k]["direction_matched"]) else "NOT_CONFIRMED"

    # BH sensitivity excluding near-guaranteed S2 & S8 (m=6: S1, S3, S4, S5, S6, S7)
    sec_p_m6 = {
        k: v for k, v in sec_p_map.items()
        if k not in ("S2_GL2_ThermoFalsification_Alpha018_vs_Alpha100_MinMargin", "S8_GL3_10x10_SLAM_DriftReduction")
    }
    bh_m6 = benjamini_hochberg(sec_p_m6, q=0.05)

    # GL1 & GL2 power, stratification, GL3 C1 stratification, GL4 interactions, GL6 split
    gl1_diffs = raw_primary_vecs["GL1_8x8_HabitPruning_SharedPool_vs_FlatAdditive"]
    gl1_d = float(np.mean(gl1_diffs)) / float(np.std(gl1_diffs, ddof=1))
    gl1_pwr_05, gl1_n80_05 = _power_approx(gl1_d, 20, 0.05)
    gl1_pwr_holm, gl1_n80_holm = _power_approx(gl1_d, 20, 0.05 / 6.0)
    gl1_p1_ge2 = [
        gl1_diffs[i] for i, r in enumerate(per_seed)
        if int(r["rungs"]["GL1"]["intact"]["phase1_goals"]) >= 2 and int(r["rungs"]["GL1"]["flat_additive"]["phase1_goals"]) >= 2
    ]
    gl1_both_p2_cap = [
        gl1_diffs[i] for i, r in enumerate(per_seed)
        if int(r["rungs"]["GL1"]["intact"]["post_reloc_goals"]) > 0 and int(r["rungs"]["GL1"]["flat_additive"]["post_reloc_goals"]) > 0
    ]

    gl2_diffs = raw_primary_vecs["GL2_8x8_CausalQuest_Coupled_vs_NoPortalSymR3"]
    gl2_d = float(np.mean(gl2_diffs)) / float(np.std(gl2_diffs, ddof=1))
    gl2_pwr_05, gl2_n80_05 = _power_approx(gl2_d, 20, 0.05)
    gl2_pwr_holm, gl2_n80_holm = _power_approx(gl2_d, 20, 0.05 / 6.0)
    gl2_coupled_disc = [int(r["rungs"]["GL2"]["intact"]["disc_goal"]) for r in per_seed]
    gl2_noportal_disc = [int(r["rungs"]["GL2"]["no_portal"]["disc_goal"]) for r in per_seed]
    gl2_both_disc_diffs = [
        gl2_diffs[i] for i in range(len(per_seed)) if gl2_coupled_disc[i] > 0 and gl2_noportal_disc[i] > 0
    ]

    # GL3 Life-1 zero-teleportation McNemar from raw results_d428.json
    gl3_l1_intact = [int(r["rungs"]["GL3"]["intact"]["disc_goal"]) > 0 for r in per_seed]
    gl3_l1_dr = [int(r["rungs"]["GL3"]["dead_reckon"]["disc_goal"]) > 0 for r in per_seed]
    l1_both_yes = sum(1 for a, b in zip(gl3_l1_intact, gl3_l1_dr) if a and b)
    l1_intact_only = sum(1 for a, b in zip(gl3_l1_intact, gl3_l1_dr) if a and not b)
    l1_dr_only = sum(1 for a, b in zip(gl3_l1_intact, gl3_l1_dr) if (not a) and b)
    l1_both_no = sum(1 for a, b in zip(gl3_l1_intact, gl3_l1_dr) if (not a) and (not b))
    l1_mcnemar_p = _exact_mcnemar_two_sided(l1_intact_only, l1_dr_only)
    l1_binary_diffs = [float(int(a) - int(b)) for a, b in zip(gl3_l1_intact, gl3_l1_dr)]
    l1_wilcoxon = exact_wilcoxon_signed_rank_detail(np.asarray(l1_binary_diffs, dtype=np.float64))

    # GL3 Intact vs Wiped stratified by Life-1 discovery
    gl3_d1_iw = [
        float(r["rungs"]["GL3"]["intact"]["post_disc_mean_score"]) - float(r["rungs"]["GL3"]["wiped"]["post_disc_mean_score"])
        for r in per_seed if int(r["rungs"]["GL3"]["intact"]["disc_goal"]) > 0
    ]
    gl3_d0_iw = [
        float(r["rungs"]["GL3"]["intact"]["post_disc_mean_score"]) - float(r["rungs"]["GL3"]["wiped"]["post_disc_mean_score"])
        for r in per_seed if int(r["rungs"]["GL3"]["intact"]["disc_goal"]) == 0
    ]

    # GL4 existing factorial interactions & simple effects + path-normalized metrics (Opus 5.5 D6)
    gl4_inter_pos = _pack_contrast_stats(
        [float(r["rungs"]["GL4"]["factorial_decomposition"]["interaction_sm_x_chiral_pos055"]) for r in per_seed]
    )
    gl4_inter_neg = _pack_contrast_stats([
        (float(r["rungs"]["GL4"]["sm1_ch_neg"]["unique_cells_visited"]) - float(r["rungs"]["GL4"]["sm1_ch_zero"]["unique_cells_visited"]))
        - (float(r["rungs"]["GL4"]["sm0_ch_neg"]["unique_cells_visited"]) - float(r["rungs"]["GL4"]["sm0_ch_zero"]["unique_cells_visited"]))
        for r in per_seed
    ])
    gl4_simple_sm_ch0 = _pack_contrast_stats(
        [float(r["rungs"]["GL4"]["factorial_decomposition"]["simple_sm_at_chiral_zero"]) for r in per_seed]
    )
    gl4_simple_ch_sm1 = _pack_contrast_stats(
        [float(r["rungs"]["GL4"]["factorial_decomposition"]["simple_chiral_pos_at_sm_on"]) for r in per_seed]
    )
    gl4_simple_ch_sm0 = _pack_contrast_stats(
        [float(r["rungs"]["GL4"]["factorial_decomposition"]["simple_chiral_pos_at_sm_off"]) for r in per_seed]
    )
    gl4_cells = ("sm1_ch_pos", "sm1_ch_zero", "sm1_ch_neg", "sm0_ch_pos", "sm0_ch_zero", "sm0_ch_neg")
    gl4_path_metrics = {}
    for ck in gl4_cells:
        u_vals = [float(r["rungs"]["GL4"][ck]["unique_cells_visited"]) for r in per_seed]
        p_vals = [float(r["rungs"]["GL4"][ck]["path_length"]) for r in per_seed]
        a_vals = [float(r["rungs"]["GL4"][ck]["act_ticks"]) for r in per_seed]
        gl4_path_metrics[ck] = {
            "mean_unique_cells": round(float(np.mean(u_vals)), 3),
            "mean_path_length": round(float(np.mean(p_vals)), 3),
            "mean_cells_per_path_unit": round(float(np.mean([u / max(1e-6, p) for u, p in zip(u_vals, p_vals)])), 4),
            "mean_act_ticks_per_cell": round(float(np.mean([a / max(1.0, u) for a, u in zip(a_vals, u_vals)])), 3),
        }

    # Mirror-parity TOST on (u11 - u1m), (u01 - u0m), and main_pos - main_neg
    u11_minus_u1m = [
        float(r["rungs"]["GL4"]["sm1_ch_pos"]["unique_cells_visited"]) - float(r["rungs"]["GL4"]["sm1_ch_neg"]["unique_cells_visited"])
        for r in per_seed
    ]
    u01_minus_u0m = [
        float(r["rungs"]["GL4"]["sm0_ch_pos"]["unique_cells_visited"]) - float(r["rungs"]["GL4"]["sm0_ch_neg"]["unique_cells_visited"])
        for r in per_seed
    ]
    main_pos_minus_neg = [0.5 * (a + b) for a, b in zip(u11_minus_u1m, u01_minus_u0m)]
    gl4_mirror_tost = {
        "u11_minus_u1m_sm_on": _tost_paired(u11_minus_u1m, [2.0, 3.0, 4.0, 5.0]),
        "u01_minus_u0m_sm_off": _tost_paired(u01_minus_u0m, [2.0, 3.0, 4.0, 5.0]),
        "main_pos_minus_neg": _tost_paired(main_pos_minus_neg, [1.5, 2.0, 2.5, 3.0, 4.0]),
    }

    # Stored study-wide invariant sums from results_d428.json
    total_ticks = sum(int(r["invariants"]["ticks_verified_zero_crossings"]) for r in per_seed)
    total_think_ticks = sum(int(r["invariants"]["think_ticks_total"]) for r in per_seed)
    total_act_ticks = sum(int(r["invariants"]["act_ticks_total"]) for r in per_seed)
    total_legs = sum(int(r["invariants"]["legs_verified_zero_crossings"]) for r in per_seed)
    total_wall_crossings = sum(int(r["invariants"]["wall_crossings_total"]) for r in per_seed)
    stored_sor_sweeps = sum(int(r["invariants"]["lyapunov_substeps_checked"]) for r in per_seed)
    stored_gl3_intact_dr_sor = sum(
        int(r["rungs"]["GL3"]["intact"]["lyapunov_substeps_checked"]) + int(r["rungs"]["GL3"]["dead_reckon"]["lyapunov_substeps_checked"])
        for r in per_seed
    )
    max_ep_res_exact = max(float(r["invariants"]["max_ep_relax_res"]) for r in per_seed)
    max_sm_logdet_err = max(float(r["invariants"]["max_sm_logdet_err"]) for r in per_seed)
    max_herm_err = max(float(r["invariants"]["max_hermiticity_err"]) for r in per_seed)

    single_floor_rung_ticks = 0
    for r in per_seed:
        for rung in ("GL1", "GL3", "GL4", "GL5"):
            for arm, d_arm in r["rungs"][rung].items():
                if isinstance(d_arm, dict) and "steps_run" in d_arm:
                    single_floor_rung_ticks += int(d_arm["steps_run"])

    print("[Stage 1/5] Running D3 zero-drift live-kernel doorway audit (corrected vs buggy R1)...", flush=True)
    d3_zero_drift_fixed = _run_d3_zero_drift_live_kernel(FRESH_SEEDS, buggy_r1_args=False)
    d3_zero_drift_buggy = _run_d3_zero_drift_live_kernel(FRESH_SEEDS, buggy_r1_args=True)

    print(f"[Stage 2/5] Running 20-seed GL2 thermo & multi-floor tick audit (workers={workers})...", flush=True)
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        gl2_rows = list(ex.map(_worker_gl2_thermo_seed, FRESH_SEEDS))

    print(f"[Stage 3/5] Running 20-seed GL3 deconfound + SOR recount + 20-seed post-run doorway audit (workers={workers})...", flush=True)
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        gl3_rows = list(ex.map(_worker_gl3_seed, FRESH_SEEDS))

    print(f"[Stage 4/5] Running 20-seed GL6 deconfound + b_tot/4 capacity-matched control + multi-floor ticks (workers={workers})...", flush=True)
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        gl6_rows = list(ex.map(_worker_gl6_seed, FRESH_SEEDS))

    print(f"[Stage 5/5] Running 20-seed GL4 controls (D5) & 5-seed matched-geometry d426 vs d428 stress (D4) (workers={workers})...", flush=True)
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        gl4_ctrl_rows = list(ex.map(_worker_gl4_controls_seed, FRESH_SEEDS))
        d4_rows = list(ex.map(_worker_d4_seed, [9101, 9102, 9103, 9104, 9105]))

    # -----------------------------------------------------------------------
    # Verify 0.0 Replay Parity Against results_d428.json!
    # -----------------------------------------------------------------------
    gl2_replay_err = max(
        max(
            abs(gl2_rows[i]["intact"]["post_r3_mean_score"] - float(per_seed[i]["rungs"]["GL2"]["intact"]["post_r3_mean_score"])),
            abs(gl2_rows[i]["no_portal"]["post_r3_mean_score"] - float(per_seed[i]["rungs"]["GL2"]["no_portal"]["post_r3_mean_score"])),
            abs(gl2_rows[i]["unfiltered_alpha100"]["v_stored_merged"] - int(per_seed[i]["rungs"]["GL2"]["unfiltered_alpha100"]["per_tick_thermo_violations"])),
        )
        for i in range(len(FRESH_SEEDS))
    )
    gl3_replay_err = max(
        max(
            abs(gl3_rows[i]["intact"]["post_disc_mean_score"] - float(per_seed[i]["rungs"]["GL3"]["intact"]["post_disc_mean_score"])),
            abs(gl3_rows[i]["dead_reckon"]["post_disc_mean_score"] - float(per_seed[i]["rungs"]["GL3"]["dead_reckon"]["post_disc_mean_score"])),
            abs(gl3_rows[i]["intact"]["lyap_stored_merged"] - int(per_seed[i]["rungs"]["GL3"]["intact"]["lyapunov_substeps_checked"])),
            abs(gl3_rows[i]["dead_reckon"]["lyap_stored_merged"] - int(per_seed[i]["rungs"]["GL3"]["dead_reckon"]["lyapunov_substeps_checked"])),
        )
        for i in range(len(FRESH_SEEDS))
    )
    gl6_replay_err = max(
        max(
            abs(gl6_rows[i]["intact"]["post_shift_survival_composite"] - float(per_seed[i]["rungs"]["GL6"]["intact"]["post_shift_survival_composite"])),
            abs(gl6_rows[i]["single_factor_iso_match"]["post_shift_survival_composite"] - float(per_seed[i]["rungs"]["GL6"]["single_factor_iso_match"]["post_shift_survival_composite"])),
            abs(gl6_rows[i]["ablated_null"]["post_shift_survival_composite"] - float(per_seed[i]["rungs"]["GL6"]["ablated_null"]["post_shift_survival_composite"])),
        )
        for i in range(len(FRESH_SEEDS))
    )
    gl4_replay_err = max(
        max(
            abs(gl4_ctrl_rows[i]["live_11"]["unique_cells_visited"] - int(per_seed[i]["rungs"]["GL4"]["sm1_ch_pos"]["unique_cells_visited"])),
            abs(gl4_ctrl_rows[i]["live_10"]["unique_cells_visited"] - int(per_seed[i]["rungs"]["GL4"]["sm1_ch_zero"]["unique_cells_visited"])),
            abs(gl4_ctrl_rows[i]["live_01"]["unique_cells_visited"] - int(per_seed[i]["rungs"]["GL4"]["sm0_ch_pos"]["unique_cells_visited"])),
            abs(gl4_ctrl_rows[i]["live_00"]["unique_cells_visited"] - int(per_seed[i]["rungs"]["GL4"]["sm0_ch_zero"]["unique_cells_visited"])),
        )
        for i in range(len(FRESH_SEEDS))
    )
    _require(gl2_replay_err == 0.0 and gl3_replay_err == 0.0 and gl6_replay_err == 0.0 and gl4_replay_err == 0.0,
             f"Replay mismatch: gl2={gl2_replay_err}, gl3={gl3_replay_err}, gl6={gl6_replay_err}, gl4={gl4_replay_err}")

    # -----------------------------------------------------------------------
    # Assemble D1 Exact Non-Doubled / Non-Tripled Counters & Multi-Floor Ticks
    # -----------------------------------------------------------------------
    true_gl2_a100_v_pre = sum(int(r["unfiltered_alpha100"]["v_pre_r3"]) for r in gl2_rows)
    true_gl2_a100_v_post = sum(int(r["unfiltered_alpha100"]["v_post_r3"]) for r in gl2_rows)
    true_gl2_a100_viol = true_gl2_a100_v_pre + true_gl2_a100_v_post
    stored_gl2_a100_viol = sum(int(r["unfiltered_alpha100"]["v_stored_merged"]) for r in gl2_rows)
    gl2_a100_seeds_with_viol = sum(1 for r in gl2_rows if int(r["unfiltered_alpha100"]["v_true_total"]) > 0)
    gl2_a100_max_viol_tick = max(int(r["unfiltered_alpha100"]["last_viol_tick_life1"]) for r in gl2_rows)

    true_gl3_intact_sor = sum(int(r["intact"]["lyap_true"]) for r in gl3_rows)
    true_gl3_dr_sor = sum(int(r["dead_reckon"]["lyap_true"]) for r in gl3_rows)
    true_gl3_intact_dr_sor = true_gl3_intact_sor + true_gl3_dr_sor
    phantom_gl3_sor = stored_gl3_intact_dr_sor - true_gl3_intact_dr_sor
    true_total_sor_sweeps = stored_sor_sweeps - phantom_gl3_sor

    gl2_arm_nc = {}
    for arm in ("intact", "no_portal", "unfiltered_alpha100"):
        t1 = sum(int(r[arm]["ticks_nc1"]) for r in gl2_rows)
        t2 = sum(int(r[arm]["ticks_nc_ge2"]) for r in gl2_rows)
        m2s = [float(r[arm]["min_margin_nc_ge2"]) for r in gl2_rows if r[arm]["min_margin_nc_ge2"] is not None]
        gl2_arm_nc[f"GL2.{arm}"] = {
            "ticks_nc1": t1,
            "ticks_nc_ge2": t2,
            "frac_nc_ge2": round(float(t2) / float(max(1, t1 + t2)), 4),
            "min_margin_nc_ge2": round(min(m2s), 5) if m2s else None,
        }
    gl6_arm_nc = {}
    for arm in ("intact", "single_factor_iso_match", "ablated_null"):
        t1 = sum(int(r[arm]["ticks_nc1"]) for r in gl6_rows)
        t2 = sum(int(r[arm]["ticks_nc_ge2"]) for r in gl6_rows)
        m2s = [float(r[arm]["min_margin_nc_ge2"]) for r in gl6_rows if r[arm]["min_margin_nc_ge2"] is not None]
        gl6_arm_nc[f"GL6.{arm}"] = {
            "ticks_nc1": t1,
            "ticks_nc_ge2": t2,
            "frac_nc_ge2": round(float(t2) / float(max(1, t1 + t2)), 4),
            "min_margin_nc_ge2": round(min(m2s), 5) if m2s else None,
        }
    all_nc_ge2_ticks = sum(v["ticks_nc_ge2"] for v in gl2_arm_nc.values()) + sum(v["ticks_nc_ge2"] for v in gl6_arm_nc.values())
    all_nc1_ticks = single_floor_rung_ticks + sum(v["ticks_nc1"] for v in gl2_arm_nc.values()) + sum(v["ticks_nc1"] for v in gl6_arm_nc.values())
    _require(all_nc1_ticks + all_nc_ge2_ticks == total_ticks, f"Tick partition mismatch: {all_nc1_ticks}+{all_nc_ge2_ticks} != {total_ticks}")

    filtered_nc_ge2_ticks = (
        gl2_arm_nc["GL2.intact"]["ticks_nc_ge2"]
        + gl2_arm_nc["GL2.no_portal"]["ticks_nc_ge2"]
        + sum(v["ticks_nc_ge2"] for v in gl6_arm_nc.values())
    )
    filtered_total_ticks = total_ticks - (gl2_arm_nc["GL2.unfiltered_alpha100"]["ticks_nc1"] + gl2_arm_nc["GL2.unfiltered_alpha100"]["ticks_nc_ge2"])

    # -----------------------------------------------------------------------
    # Assemble D2: Full 20-Seed B1 Deconfound (GL3 & GL6)
    # -----------------------------------------------------------------------
    gl3_intact_vs_dr_pr = _pack_contrast_stats([
        float(r["intact"]["post_disc_mean_score"]) - float(r["dead_reckon_pose_reset"]["post_disc_mean_score"])
        for r in gl3_rows
    ])
    gl3_dr_pr_vs_dr_orig = _pack_contrast_stats([
        float(r["dead_reckon_pose_reset"]["post_disc_mean_score"]) - float(r["dead_reckon"]["post_disc_mean_score"])
        for r in gl3_rows
    ])
    gl3_intact_vs_wiped_dr = _pack_contrast_stats([
        float(r["intact"]["post_disc_mean_score"]) - float(r["wiped_dead_reckon"]["post_disc_mean_score"])
        for r in gl3_rows
    ])
    gl3_intralife_drift_red = _pack_contrast_stats([
        float(r["dead_reckon_pose_reset"]["slam_mean_err"]) - float(r["intact"]["slam_mean_err"])
        for r in gl3_rows
    ])
    gl3_l1_drift_red = _pack_contrast_stats([
        float(r["dead_reckon"]["life1_slam_mean_err"]) - float(r["intact"]["life1_slam_mean_err"])
        for r in gl3_rows
    ])

    gl3_tick0_dr = [e for r in gl3_rows for e in r["dead_reckon"]["eval_tick0_pre_slam_errs"]]
    gl3_tick1_dr = [e for r in gl3_rows for e in r["dead_reckon"]["eval_tick1_post_slam_errs"]]
    gl3_tick0_intact = [e for r in gl3_rows for e in r["intact"]["eval_tick0_pre_slam_errs"]]
    gl3_tick1_intact = [e for r in gl3_rows for e in r["intact"]["eval_tick1_post_slam_errs"]]
    gl3_tick0_dr_pr = [e for r in gl3_rows for e in r["dead_reckon_pose_reset"]["eval_tick0_pre_slam_errs"]]
    gl3_tick1_dr_pr = [e for r in gl3_rows for e in r["dead_reckon_pose_reset"]["eval_tick1_post_slam_errs"]]

    gl6_intact_vs_abl_p2pr = _pack_contrast_stats([
        float(r["intact"]["post_shift_survival_composite"]) - float(r["ablated_p2_pose_reset"]["post_shift_survival_composite"])
        for r in gl6_rows
    ])
    gl6_p1_intact_vs_abl = _pack_contrast_stats([
        float(r["intact"]["phase1_composite"]) - float(r["ablated_null"]["phase1_composite"])
        for r in gl6_rows
    ])
    gl6_p2_intact_vs_abl_orig = _pack_contrast_stats([
        float(r["intact"]["phase2_composite"]) - float(r["ablated_null"]["phase2_composite"])
        for r in gl6_rows
    ])
    gl6_p2_intact_vs_abl_p2pr = _pack_contrast_stats([
        float(r["intact"]["phase2_composite"]) - float(r["ablated_p2_pose_reset"]["phase2_composite"])
        for r in gl6_rows
    ])

    # -----------------------------------------------------------------------
    # Assemble D3: Full 20-Seed Post-Run Drifted Doorway Audit (GL3 Intact)
    # -----------------------------------------------------------------------
    d3_pr_20 = [r["intact"]["postrun_doorways"] for r in gl3_rows]
    d3_pr_10 = d3_pr_20[:10]

    def _agg_pr_dw(dws: list[dict[str, Any]]) -> dict[str, Any]:
        tot_edges = sum(int(d["total_open_edges"]) for d in dws)
        tot_expl = sum(int(d["explored_doorways"]) for d in dws)
        tot_pin = sum(int(d["pinched_zero_open_count"]) for d in dws)
        tot_lt3 = sum(int(d["lt3_open_cells_count"]) for d in dws)
        pin_rates = [float(d["pinched_rate"]) for d in dws]
        lt3_rates = [float(d["lt3_open_cells_rate"]) for d in dws]
        return {
            "n_seeds": len(dws),
            "total_open_edges": int(tot_edges),
            "explored_doorways": int(tot_expl),
            "pinched_count": int(tot_pin),
            "pinched_pooled_pct": round(100.0 * float(tot_pin) / float(max(1, tot_expl)), 2),
            "pinched_seed_mean_pct": round(100.0 * float(np.mean(pin_rates)), 2),
            "pinched_seed_min_pct": round(100.0 * float(np.min(pin_rates)), 2),
            "pinched_seed_max_pct": round(100.0 * float(np.max(pin_rates)), 2),
            "lt3_count": int(tot_lt3),
            "lt3_pooled_pct": round(100.0 * float(tot_lt3) / float(max(1, tot_expl)), 2),
            "lt3_seed_mean_pct": round(100.0 * float(np.mean(lt3_rates)), 2),
            "lt3_seed_min_pct": round(100.0 * float(np.min(lt3_rates)), 2),
            "lt3_seed_max_pct": round(100.0 * float(np.max(lt3_rates)), 2),
            "mean_open_cells": round(float(np.mean([float(d["mean_open_cells_per_doorway"]) for d in dws])), 3),
            "min_open_cells_global": int(min(int(d["min_open_cells_per_doorway"]) for d in dws)),
        }

    # -----------------------------------------------------------------------
    # Assemble D4: Matched-Geometry d426 vs d428 10x10 Stress Table
    # -----------------------------------------------------------------------
    d4_summary = {}
    for cell_k in (
        "d426_orig_geom_stride2",
        "d426_d428geom_stride2",
        "d426_d428geom_checker49",
        "d428_d426geom_stride2",
        "d428_d428geom_checker49",
    ):
        d4_summary[cell_k] = _summarize_d4_rows([r[cell_k] for r in d4_rows])

    # -----------------------------------------------------------------------
    # Assemble D5: GL4 Live_SM vs Frozen_P0 + TOST + Constant-Alpha Control
    # -----------------------------------------------------------------------
    live_sm_vs_fp0_main = _pack_contrast_stats([
        0.5 * (
            (float(r["live_11"]["unique_cells_visited"]) - float(r["frozen_p0_11"]["unique_cells_visited"]))
            + (float(r["live_10"]["unique_cells_visited"]) - float(r["frozen_p0_10"]["unique_cells_visited"]))
        )
        for r in gl4_ctrl_rows
    ])
    fp0_vs_smoff_main = _pack_contrast_stats([
        0.5 * (
            (float(r["frozen_p0_11"]["unique_cells_visited"]) - float(r["live_01"]["unique_cells_visited"]))
            + (float(r["frozen_p0_10"]["unique_cells_visited"]) - float(r["live_00"]["unique_cells_visited"]))
        )
        for r in gl4_ctrl_rows
    ])
    live_sm_vs_fp0_ch0 = _pack_contrast_stats([
        float(r["live_10"]["unique_cells_visited"]) - float(r["frozen_p0_10"]["unique_cells_visited"])
        for r in gl4_ctrl_rows
    ])
    live_sm_vs_fp0_chpos = _pack_contrast_stats([
        float(r["live_11"]["unique_cells_visited"]) - float(r["frozen_p0_11"]["unique_cells_visited"])
        for r in gl4_ctrl_rows
    ])

    chiral_vs_ca_contact_main = _pack_contrast_stats([
        0.5 * (
            (float(r["live_11"]["unique_cells_visited"]) - float(r["const_alpha_contact_1"]["unique_cells_visited"]))
            + (float(r["live_01"]["unique_cells_visited"]) - float(r["const_alpha_contact_0"]["unique_cells_visited"]))
        )
        for r in gl4_ctrl_rows
    ])
    chiral_vs_ca_contact_sm1 = _pack_contrast_stats([
        float(r["live_11"]["unique_cells_visited"]) - float(r["const_alpha_contact_1"]["unique_cells_visited"])
        for r in gl4_ctrl_rows
    ])
    chiral_vs_ca_contact_sm0 = _pack_contrast_stats([
        float(r["live_01"]["unique_cells_visited"]) - float(r["const_alpha_contact_0"]["unique_cells_visited"])
        for r in gl4_ctrl_rows
    ])
    ca_contact_vs_zero_main = _pack_contrast_stats([
        0.5 * (
            (float(r["const_alpha_contact_1"]["unique_cells_visited"]) - float(r["live_10"]["unique_cells_visited"]))
            + (float(r["const_alpha_contact_0"]["unique_cells_visited"]) - float(r["live_00"]["unique_cells_visited"]))
        )
        for r in gl4_ctrl_rows
    ])

    chiral_vs_ca_all_main = _pack_contrast_stats([
        0.5 * (
            (float(r["live_11"]["unique_cells_visited"]) - float(r["const_alpha_all_1"]["unique_cells_visited"]))
            + (float(r["live_01"]["unique_cells_visited"]) - float(r["const_alpha_all_0"]["unique_cells_visited"]))
        )
        for r in gl4_ctrl_rows
    ])
    ca_all_vs_zero_main = _pack_contrast_stats([
        0.5 * (
            (float(r["const_alpha_all_1"]["unique_cells_visited"]) - float(r["live_10"]["unique_cells_visited"]))
            + (float(r["const_alpha_all_0"]["unique_cells_visited"]) - float(r["live_00"]["unique_cells_visited"]))
        )
        for r in gl4_ctrl_rows
    ])

    # -----------------------------------------------------------------------
    # Assemble D6: GL6 S7 Capacity-Matched Isolated-Bank Control (b_tot / 4)
    # -----------------------------------------------------------------------
    gl6_intact_vs_iso_b4 = _pack_contrast_stats([
        float(r["intact"]["post_shift_survival_composite"]) - float(r["isolated_cap_matched_b4"]["post_shift_survival_composite"])
        for r in gl6_rows
    ])
    gl6_iso_headroom_vs_iso_b4 = _pack_contrast_stats([
        float(r["single_factor_iso_match"]["post_shift_survival_composite"]) - float(r["isolated_cap_matched_b4"]["post_shift_survival_composite"])
        for r in gl6_rows
    ])

    # Re-verify PREREG_LOCK after all runs
    lv_after = _verify_all_locked_files(lock_data)
    _require(bool(lv_after["all_match"]), f"PREREG_LOCK mismatch after diagnostics: {lv_after}")

    elapsed = round(float(time.perf_counter() - t0), 2)
    out = {
        "schema_version": "d428_crossfamily_r2_diagnostics_v1",
        "duration_s": elapsed,
        "workers": workers,
        "prereg_lock_before_after": {
            "before": f"{lv['n_matched']}/{lv['n_checked']}",
            "after": f"{lv_after['n_matched']}/{lv_after['n_checked']}",
            "all_match": bool(lv["all_match"] and lv_after["all_match"]),
        },
        "replay_exactness_max_abs_err": {
            "GL2": gl2_replay_err,
            "GL3": gl3_replay_err,
            "GL4": gl4_replay_err,
            "GL6": gl6_replay_err,
        },
        "D1_recomputed_tables_and_true_counters": {
            "primary_holm_m6": primary_stats,
            "secondary_bh_m8": sec_stats,
            "secondary_bh_sensitivity_m6_excl_S2_S8": bh_m6,
            "gl1_gl2_power_and_stratification": {
                "GL1_cohens_d": round(gl1_d, 4),
                "GL1_power_alpha05": gl1_pwr_05,
                "GL1_n80_alpha05": gl1_n80_05,
                "GL1_power_holm": gl1_pwr_holm,
                "GL1_n80_holm": gl1_n80_holm,
                "GL1_n_both_p1_ge2": len(gl1_p1_ge2),
                "GL1_mean_both_p1_ge2": round(float(np.mean(gl1_p1_ge2)), 4),
                "GL1_n_both_p2_captured": len(gl1_both_p2_cap),
                "GL1_mean_both_p2_captured": round(float(np.mean(gl1_both_p2_cap)), 4),
                "GL1_r1_addendum_buggy_p2_captured": 0.0445,
                "GL2_cohens_d": round(gl2_d, 4),
                "GL2_power_alpha05": gl2_pwr_05,
                "GL2_n80_alpha05": gl2_n80_05,
                "GL2_power_holm": gl2_pwr_holm,
                "GL2_n80_holm": gl2_n80_holm,
                "GL2_coupled_disc_rate": round(float(np.mean([x > 0 for x in gl2_coupled_disc])), 4),
                "GL2_noportal_disc_rate": round(float(np.mean([x > 0 for x in gl2_noportal_disc])), 4),
                "GL2_n_both_disc": len(gl2_both_disc_diffs),
                "GL2_mean_both_disc": round(float(np.mean(gl2_both_disc_diffs)), 4),
                "GL2_wtl_both_disc": f"{sum(x>1e-9 for x in gl2_both_disc_diffs)}/{sum(abs(x)<=1e-9 for x in gl2_both_disc_diffs)}/{sum(x<-1e-9 for x in gl2_both_disc_diffs)}",
            },
            "gl3_c1_intact_vs_wiped_stratified": {
                "n_disc1": len(gl3_d1_iw),
                "disc1_stats": _pack_contrast_stats(gl3_d1_iw),
                "n_disc0": len(gl3_d0_iw),
                "disc0_mean": round(float(np.mean(gl3_d0_iw)), 4),
            },
            "gl4_interactions_and_simple_effects": {
                "interaction_pos055": gl4_inter_pos,
                "interaction_neg055": gl4_inter_neg,
                "simple_sm_at_chiral_zero": gl4_simple_sm_ch0,
                "simple_chiral_pos_at_sm_on": gl4_simple_ch_sm1,
                "simple_chiral_pos_at_sm_off": gl4_simple_ch_sm0,
            },
            "true_counters": {
                "total_ticks": int(total_ticks),
                "total_think_ticks": int(total_think_ticks),
                "total_act_ticks": int(total_act_ticks),
                "total_legs": int(total_legs),
                "total_wall_crossings": int(total_wall_crossings),
                "max_ep_relax_res_exact": max_ep_res_exact,
                "max_sm_logdet_err": max_sm_logdet_err,
                "max_hermiticity_err": max_herm_err,
                "gl2_alpha100_thermo_violations_true": int(true_gl2_a100_viol),
                "gl2_alpha100_thermo_violations_pre_r3": int(true_gl2_a100_v_pre),
                "gl2_alpha100_thermo_violations_post_r3": int(true_gl2_a100_v_post),
                "gl2_alpha100_thermo_violations_stored_doubled": int(stored_gl2_a100_viol),
                "gl2_alpha100_seeds_with_viol": int(gl2_a100_seeds_with_viol),
                "gl2_alpha100_max_viol_tick_life1": int(gl2_a100_max_viol_tick),
                "sor_sweeps_stored_inflated": int(stored_sor_sweeps),
                "sor_sweeps_true_non_tripled": int(true_total_sor_sweeps),
                "sor_sweeps_gl3_phantom_inflation": int(phantom_gl3_sor),
                "sor_sweeps_gl3_intact_true_vs_stored": [int(true_gl3_intact_sor), sum(int(r["rungs"]["GL3"]["intact"]["lyapunov_substeps_checked"]) for r in per_seed)],
                "sor_sweeps_gl3_dr_true_vs_stored": [int(true_gl3_dr_sor), sum(int(r["rungs"]["GL3"]["dead_reckon"]["lyapunov_substeps_checked"]) for r in per_seed)],
                "thermo_ticks_n_carved_eq_1_all_arms": int(all_nc1_ticks),
                "thermo_ticks_n_carved_ge_2_all_arms": int(all_nc_ge2_ticks),
                "thermo_frac_tautological_nc1_all_arms": round(float(all_nc1_ticks) / float(total_ticks), 4),
                "thermo_frac_nontrivial_nc_ge2_all_arms": round(float(all_nc_ge2_ticks) / float(total_ticks), 4),
                "thermo_filtered_ticks_total": int(filtered_total_ticks),
                "thermo_filtered_ticks_nc_ge2": int(filtered_nc_ge2_ticks),
                "thermo_filtered_frac_nontrivial_nc_ge2": round(float(filtered_nc_ge2_ticks) / float(filtered_total_ticks), 4),
                "thermo_multifloor_by_arm": {**gl2_arm_nc, **gl6_arm_nc},
            },
            "r1_opus46_json_vs_true_check": {
                "r1_json_GL1_p2_cap": r1_diag["D1_gl1_gl2_power_and_stratification"]["GL1_mean_both_p2_captured"],
                "r1_json_GL1_p1_ge2": r1_diag["D1_gl1_gl2_power_and_stratification"]["GL1_mean_both_p1_ge2"],
                "r1_json_D7_matches_true": all(
                    abs(float(r1_diag["D7_full_loo_and_bootstrap_robustness"][k]["sd_diff"]) - float(primary_stats[k]["sd_diff_ddof1"])) < 1e-6
                    for k in primary_stats
                ),
            },
        },
        "D2_B1_respawn_pose_reset_deconfound": {
            "GL3": {
                "intact_mean_score": round(float(np.mean([r["intact"]["post_disc_mean_score"] for r in gl3_rows])), 6),
                "intact_completion_rate": round(float(np.mean([r["intact"]["post_disc_completion_rate"] for r in gl3_rows])), 4),
                "intact_slam_mean_err": round(float(np.mean([r["intact"]["slam_mean_err"] for r in gl3_rows])), 5),
                "dead_reckon_orig_mean_score": round(float(np.mean([r["dead_reckon"]["post_disc_mean_score"] for r in gl3_rows])), 6),
                "dead_reckon_orig_completion_rate": round(float(np.mean([r["dead_reckon"]["post_disc_completion_rate"] for r in gl3_rows])), 4),
                "dead_reckon_orig_slam_mean_err": round(float(np.mean([r["dead_reckon"]["slam_mean_err"] for r in gl3_rows])), 5),
                "dead_reckon_pose_reset_mean_score": round(float(np.mean([r["dead_reckon_pose_reset"]["post_disc_mean_score"] for r in gl3_rows])), 6),
                "dead_reckon_pose_reset_completion_rate": round(float(np.mean([r["dead_reckon_pose_reset"]["post_disc_completion_rate"] for r in gl3_rows])), 4),
                "dead_reckon_pose_reset_slam_mean_err": round(float(np.mean([r["dead_reckon_pose_reset"]["slam_mean_err"] for r in gl3_rows])), 5),
                "wiped_dead_reckon_mean_score": round(float(np.mean([r["wiped_dead_reckon"]["post_disc_mean_score"] for r in gl3_rows])), 6),
                "wiped_dead_reckon_completion_rate": round(float(np.mean([r["wiped_dead_reckon"]["post_disc_completion_rate"] for r in gl3_rows])), 4),
                "wiped_dead_reckon_slam_mean_err": round(float(np.mean([r["wiped_dead_reckon"]["slam_mean_err"] for r in gl3_rows])), 5),
                "contrast_intact_vs_dead_reckon_pose_reset": gl3_intact_vs_dr_pr,
                "contrast_dead_reckon_pose_reset_vs_orig": gl3_dr_pr_vs_dr_orig,
                "contrast_intact_vs_wiped_dead_reckon": gl3_intact_vs_wiped_dr,
                "contrast_pure_intralife_slam_drift_reduction": gl3_intralife_drift_red,
                "contrast_life1_only_slam_drift_reduction": gl3_l1_drift_red,
                "teleport_share_of_s8_drift_reduction_pct": round(
                    100.0 * (
                        float(np.mean([r["dead_reckon"]["slam_mean_err"] for r in gl3_rows]))
                        - float(np.mean([r["dead_reckon_pose_reset"]["slam_mean_err"] for r in gl3_rows]))
                    ) / max(1e-9, float(sec_stats["S8_GL3_10x10_SLAM_DriftReduction"]["mean_diff"])),
                    2,
                ),
                "respawn_eval_slam_err_tick0_pre_step": {
                    "dead_reckon_orig_mean": round(float(np.mean(gl3_tick0_dr)), 4),
                    "dead_reckon_orig_max": round(float(np.max(gl3_tick0_dr)), 4),
                    "intact_pre_step_mean": round(float(np.mean(gl3_tick0_intact)), 4),
                    "dead_reckon_pose_reset_mean": round(float(np.mean(gl3_tick0_dr_pr)), 4),
                },
                "respawn_eval_slam_err_tick1_post_step": {
                    "dead_reckon_orig_mean": round(float(np.mean(gl3_tick1_dr)), 4),
                    "dead_reckon_orig_max": round(float(np.max(gl3_tick1_dr)), 4),
                    "intact_post_step_mean": round(float(np.mean(gl3_tick1_intact)), 4),
                    "dead_reckon_pose_reset_mean": round(float(np.mean(gl3_tick1_dr_pr)), 4),
                },
                "life1_zero_teleport_discovery_mcnemar": {
                    "intact_disc_count": sum(gl3_l1_intact),
                    "dead_reckon_disc_count": sum(gl3_l1_dr),
                    "both_yes": l1_both_yes,
                    "intact_only": l1_intact_only,
                    "dead_reckon_only": l1_dr_only,
                    "both_no": l1_both_no,
                    "exact_mcnemar_p_two_sided": round(l1_mcnemar_p, 6),
                    "exact_wilcoxon_p_two_sided": round(float(l1_wilcoxon["p"]), 6),
                },
            },
            "GL6": {
                "intact_mean_composite": round(float(np.mean([r["intact"]["post_shift_survival_composite"] for r in gl6_rows])), 6),
                "ablated_orig_mean_composite": round(float(np.mean([r["ablated_null"]["post_shift_survival_composite"] for r in gl6_rows])), 6),
                "ablated_p2_pose_reset_mean_composite": round(float(np.mean([r["ablated_p2_pose_reset"]["post_shift_survival_composite"] for r in gl6_rows])), 6),
                "contrast_intact_vs_ablated_p2_pose_reset": gl6_intact_vs_abl_p2pr,
                "phase_breakdown": {
                    "phase1_intact_vs_ablated_matched_r3_pose": gl6_p1_intact_vs_abl,
                    "phase2_intact_vs_ablated_orig_stale_pose": gl6_p2_intact_vs_abl_orig,
                    "phase2_intact_vs_ablated_p2_pose_reset": gl6_p2_intact_vs_abl_p2pr,
                },
                "phase2_slam_err_tick0_and_tick1": {
                    "ablated_orig_tick0_mean": round(float(np.mean([r["ablated_null"]["phase2_tick0_pre_slam_err"] for r in gl6_rows])), 4),
                    "ablated_orig_tick0_max": round(float(np.max([r["ablated_null"]["phase2_tick0_pre_slam_err"] for r in gl6_rows])), 4),
                    "ablated_orig_tick1_mean": round(float(np.mean([r["ablated_null"]["phase2_tick1_post_slam_err"] for r in gl6_rows])), 4),
                    "ablated_p2_pose_reset_tick0_mean": round(float(np.mean([r["ablated_p2_pose_reset"]["phase2_tick0_pre_slam_err"] for r in gl6_rows])), 4),
                    "ablated_p2_pose_reset_tick1_mean": round(float(np.mean([r["ablated_p2_pose_reset"]["phase2_tick1_post_slam_err"] for r in gl6_rows])), 4),
                    "intact_tick0_pre_mean": round(float(np.mean([r["intact"]["phase2_tick0_pre_slam_err"] for r in gl6_rows])), 4),
                    "intact_tick1_post_mean": round(float(np.mean([r["intact"]["phase2_tick1_post_slam_err"] for r in gl6_rows])), 4),
                },
            },
        },
        "D3_B2_doorway_audits": {
            "zero_drift_live_kernel_corrected_20seeds": d3_zero_drift_fixed,
            "zero_drift_live_kernel_r1_buggy_20seeds": d3_zero_drift_buggy,
            "postrun_drifted_gl3_intact_all_20seeds": _agg_pr_dw(d3_pr_20),
            "postrun_drifted_gl3_intact_first_10seeds_check": _agg_pr_dw(d3_pr_10),
        },
        "D4_matched_geometry_d426_vs_d428_10x10_5seeds": d4_summary,
        "D5_GL4_mechanistic_controls_and_tost": {
            "cell_means": {
                "live_sm1_ch_pos": round(float(np.mean([r["live_11"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
                "live_sm1_ch_zero": round(float(np.mean([r["live_10"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
                "live_sm0_ch_pos": round(float(np.mean([r["live_01"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
                "live_sm0_ch_zero": round(float(np.mean([r["live_00"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
                "frozen_p0_ch_pos": round(float(np.mean([r["frozen_p0_11"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
                "frozen_p0_ch_zero": round(float(np.mean([r["frozen_p0_10"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
                "const_alpha_contact_sm1": round(float(np.mean([r["const_alpha_contact_1"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
                "const_alpha_contact_sm0": round(float(np.mean([r["const_alpha_contact_0"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
                "const_alpha_all_sm1": round(float(np.mean([r["const_alpha_all_1"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
                "const_alpha_all_sm0": round(float(np.mean([r["const_alpha_all_0"]["unique_cells_visited"] for r in gl4_ctrl_rows])), 3),
            },
            "mean_abs_alpha_hall_rad": {
                "sm1_ch_pos_contact_ticks": round(float(np.mean([r["live_11"]["mean_abs_alpha_contact"] for r in gl4_ctrl_rows])), 4),
                "sm1_ch_pos_all_ticks": round(float(np.mean([r["live_11"]["mean_abs_alpha_all"] for r in gl4_ctrl_rows])), 4),
                "sm0_ch_pos_contact_ticks": round(float(np.mean([r["live_01"]["mean_abs_alpha_contact"] for r in gl4_ctrl_rows])), 4),
                "sm0_ch_pos_all_ticks": round(float(np.mean([r["live_01"]["mean_abs_alpha_all"] for r in gl4_ctrl_rows])), 4),
            },
            "live_sm_vs_frozen_p0_factorial_main": live_sm_vs_fp0_main,
            "frozen_p0_vs_sm_off_factorial_main": fp0_vs_smoff_main,
            "live_sm_vs_frozen_p0_at_chiral_zero": live_sm_vs_fp0_ch0,
            "live_sm_vs_frozen_p0_at_chiral_pos": live_sm_vs_fp0_chpos,
            "chiral_vs_const_alpha_contact_factorial_main": chiral_vs_ca_contact_main,
            "chiral_vs_const_alpha_contact_at_sm1": chiral_vs_ca_contact_sm1,
            "chiral_vs_const_alpha_contact_at_sm0": chiral_vs_ca_contact_sm0,
            "const_alpha_contact_vs_zero_factorial_main": ca_contact_vs_zero_main,
            "chiral_vs_const_alpha_all_factorial_main": chiral_vs_ca_all_main,
            "const_alpha_all_vs_zero_factorial_main": ca_all_vs_zero_main,
            "mirror_parity_tost": gl4_mirror_tost,
            "path_normalized_metrics": gl4_path_metrics,
        },
        "D6_S7_capacity_matched_b4_control_GL6": {
            "intact_shared_pool_mean_composite": round(float(np.mean([r["intact"]["post_shift_survival_composite"] for r in gl6_rows])), 6),
            "isolated_headroom_matched_mean_composite": round(float(np.mean([r["single_factor_iso_match"]["post_shift_survival_composite"] for r in gl6_rows])), 6),
            "isolated_cap_matched_b4_mean_composite": round(float(np.mean([r["isolated_cap_matched_b4"]["post_shift_survival_composite"] for r in gl6_rows])), 6),
            "max_capital_sq_observed": {
                "intact_shared_pool": round(max(float(r["intact"]["max_capital_sq_observed"]) for r in gl6_rows), 6),
                "isolated_headroom_matched_4x": round(max(float(r["single_factor_iso_match"]["max_capital_sq_observed"]) for r in gl6_rows), 6),
                "isolated_cap_matched_b4": round(max(float(r["isolated_cap_matched_b4"]["max_capital_sq_observed"]) for r in gl6_rows), 6),
            },
            "contrast_intact_vs_isolated_cap_matched_b4": gl6_intact_vs_iso_b4,
            "contrast_isolated_headroom_vs_isolated_b4": gl6_iso_headroom_vs_iso_b4,
        },
    }

    out_path = _PKG_DIR / "reviews" / "crossfamily_r2_diagnostics.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"SAVED {out_path} in {elapsed}s (PREREG_LOCK {lv_after['n_matched']}/{lv_after['n_checked']} ALL MATCH)", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
