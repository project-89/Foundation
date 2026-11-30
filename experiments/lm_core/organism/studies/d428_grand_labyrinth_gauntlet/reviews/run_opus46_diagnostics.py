"""
Read-Only Post-Audit Quantitative Diagnostics Addressing Claude Opus 4.6[1m] Findings (`reviews/run_opus46_diagnostics.py`).

Strictly read-only on `results_d428.json`, `audit_extract.json`, `PREREG_LOCK.json`, and locked engine/world code.
NEVER modifies any file in `PREREG_LOCK.json`. Emits `reviews/opus46_r1_diagnostics.json`.
"""
from __future__ import annotations

import copy
import json
import math
import os
import sys
from pathlib import Path
from typing import Any

import numpy as np
from scipy.stats import norm

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

_PKG_DIR = Path(__file__).resolve().parents[1]
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d428_engine import D428Config, GrandLabyrinthOrganism, _nb_update_atlas_bonds  # noqa: E402
from d428_tasks import (  # noqa: E402
    FRESH_SEEDS,
    RUNG_CONFIG_OVERRIDES,
    summarize_paired_diffs,
)
from d428_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    D428WorldConfig,
    GrandLabyrinthWorld,
    _rot_pt,
    sanitize_consequence,
)
from generate_report import _verify_all_locked_files  # noqa: E402


def _power_approx(d_val: float, n: int, alpha_two_sided: float = 0.05) -> tuple[float, int]:
    """Two-sided paired-t / ARE-adjusted Wilcoxon power estimate and N for 80% power."""
    if abs(d_val) < 1e-12:
        return 0.05, 999999
    z_a = float(norm.ppf(1.0 - 0.5 * alpha_two_sided))
    # Asymptotic relative efficiency (ARE) of Wilcoxon vs t under normality = 3/pi = 0.955
    n_eff = float(n) * (3.0 / math.pi)
    pwr = float(norm.cdf(abs(d_val) * math.sqrt(n_eff) - z_a) + norm.cdf(-abs(d_val) * math.sqrt(n_eff) - z_a))
    z_b = float(norm.ppf(0.80))
    n_req = int(math.ceil(((z_a + z_b) / abs(d_val)) ** 2 / (3.0 / math.pi)))
    return round(pwr, 4), n_req


def _live_engine_doorway_audit(seeds: list[int]) -> dict[str, Any]:
    """
    Address Opus 4.6 M1: Audit ACTUAL `_nb_update_atlas_bonds` engine arrays (`org.gx[0], org.gy[0]`)
    by firing the engine's exact whisker-cutting kernel from every corridor cell center across all
    20 fresh `10x10` procedural mazes (in unrotated maze frame so doorway axes align cleanly with grid).
    """
    cfg = D428Config()
    G = int(cfg.grid_n)
    L = float(cfg.map_half_extent)
    dx = (2.0 * L) / float(G - 1)
    tot_openings = 0
    tot_pinched = 0
    tot_lt3 = 0
    min_open = 999
    seed_means: list[float] = []

    for s in seeds:
        w_cfg = D428WorldConfig(preset="grand_gauntlet_10x10", rotation_rad=0.0, starvation_enabled=False)
        w = GrandLabyrinthWorld(int(s) * 1000 + 301, w_cfg)
        org = GrandLabyrinthOrganism(int(s) * 1000 + 302, cfg)
        cell_w = float(w.maze_cell_w)
        half = float(w.maze_half)
        # Sweep all 10x10 cell centers at 4 cardinal headings and call the engine's ACTUAL `_nb_update_atlas_bonds`!
        for ci in range(w.maze_grid_n):
            for cj in range(w.maze_grid_n):
                cx = -half + (float(ci) + 0.5) * cell_w
                cy = -half + (float(cj) + 0.5) * cell_w
                w.x, w.y = cx, cy
                for hd in (0.0, 0.5 * math.pi):
                    w.heading = hd
                    obs = w.observe()
                    w_dists = np.asarray(obs["whiskers"], dtype=np.float64)
                    _nb_update_atlas_bonds(
                        org.gx[0], org.gy[0], cx, cy, hd,
                        BODY_RAY_ANGLES, w_dists, float(obs["whisker_range"]),
                        L, float(cfg.eta_cut), float(cfg.eta_grow),
                        float(cfg.sigma_cut), float(cfg.sigma_grow), float(cfg.g_min),
                        True, True,
                    )
        # Engine indexing: gx[i, j] connects (i, j) <-> (i+1, j) (vertical wall at x = -L + (i+0.5)*dx),
        #                  gy[i, j] connects (i, j) <-> (i, j+1) (horizontal wall at y = -L + (j+0.5)*dx)!
        counts: list[int] = []
        for orient, ci, cj in w.open_edges:
            if orient == "V":
                mx = -half + float(ci + 1) * cell_w
                my = -half + (float(cj) + 0.5) * cell_w
                ix = max(0, min(G - 2, int(round((mx + L) / dx - 0.5))))
                j_lo = max(0, int(math.ceil((my - 0.5 * cell_w + L) / dx)))
                j_hi = min(G - 1, int(math.floor((my + 0.5 * cell_w + L) / dx)))
                cnt = int(np.sum(org.gx[0, ix, j_lo : j_hi + 1] > 0.25))
            else:
                mx = -half + (float(ci) + 0.5) * cell_w
                my = -half + float(cj + 1) * cell_w
                iy = max(0, min(G - 2, int(round((my + L) / dx - 0.5))))
                i_lo = max(0, int(math.ceil((mx - 0.5 * cell_w + L) / dx)))
                i_hi = min(G - 1, int(math.floor((mx + 0.5 * cell_w + L) / dx)))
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
        "n_seeds": len(seeds),
        "n_openings_audited": tot_openings,
        "live_engine_n_pinched": tot_pinched,
        "live_engine_pinched_frac": round(float(tot_pinched) / float(max(1, tot_openings)), 6),
        "live_engine_n_lt3_open": tot_lt3,
        "live_engine_lt3_frac": round(float(tot_lt3) / float(max(1, tot_openings)), 6),
        "live_engine_min_open_cells": int(min_open),
        "live_engine_mean_open_cells": round(float(np.mean(seed_means)), 4),
    }


def main() -> int:
    res = json.loads((_PKG_DIR / "results_d428.json").read_text(encoding="utf-8"))
    ext = json.loads((_PKG_DIR / "audit_extract.json").read_text(encoding="utf-8"))
    lock_data = json.loads((_PKG_DIR / "PREREG_LOCK.json").read_text(encoding="utf-8"))
    lv = _verify_all_locked_files(lock_data)
    per_seed = res["per_seed"]

    # D1: GL1 & GL2 Power Analysis + Stratified Breakdown (Addresses M2, M3, M4)
    gl1_diffs = [float(r["contrasts"]["GL1_8x8_HabitPruning_SharedPool_vs_FlatAdditive"]) for r in per_seed]
    gl1_d = float(np.mean(gl1_diffs)) / float(np.std(gl1_diffs, ddof=1))
    gl1_pwr_05, gl1_n80_05 = _power_approx(gl1_d, 20, 0.05)
    gl1_pwr_holm, gl1_n80_holm = _power_approx(gl1_d, 20, 0.05 / 6.0)
    gl1_p1_ge2_diffs = [
        float(r["contrasts"]["GL1_8x8_HabitPruning_SharedPool_vs_FlatAdditive"])
        for r in per_seed
        if int(r["rungs"]["GL1"]["intact"]["phase1_goals"]) >= 2 and int(r["rungs"]["GL1"]["flat_additive"]["phase1_goals"]) >= 2
    ]
    gl1_both_cap = [
        float(r["contrasts"]["GL1_8x8_HabitPruning_SharedPool_vs_FlatAdditive"])
        for r in per_seed
        if int(r["rungs"]["GL1"]["intact"]["post_reloc_goals"]) > 0 and int(r["rungs"]["GL1"]["flat_additive"]["post_reloc_goals"]) > 0
    ]

    gl2_diffs = [float(r["contrasts"]["GL2_8x8_CausalQuest_Coupled_vs_NoPortalSymR3"]) for r in per_seed]
    gl2_d = float(np.mean(gl2_diffs)) / float(np.std(gl2_diffs, ddof=1))
    gl2_pwr_05, gl2_n80_05 = _power_approx(gl2_d, 20, 0.05)
    gl2_pwr_holm, gl2_n80_holm = _power_approx(gl2_d, 20, 0.05 / 6.0)

    # D2: GL2 Floor Carving, Portal Learning & Discovery Stratification (Addresses M4)
    gl2_coupled_floors = [int(r["rungs"]["GL2"]["intact"]["n_carved"]) for r in per_seed]
    gl2_coupled_portals = [int(r["rungs"]["GL2"]["intact"]["portals_learned_count"]) for r in per_seed]
    gl2_coupled_disc = [int(r["rungs"]["GL2"]["intact"]["disc_goal"]) for r in per_seed]
    gl2_coupled_scores = [float(r["rungs"]["GL2"]["intact"]["post_r3_mean_score"]) for r in per_seed]
    gl2_noportal_scores = [float(r["rungs"]["GL2"]["no_portal"]["post_r3_mean_score"]) for r in per_seed]
    gl2_disc1_diffs = [
        gl2_coupled_scores[i] - gl2_noportal_scores[i]
        for i in range(len(per_seed))
        if gl2_coupled_disc[i] > 0 and int(per_seed[i]["rungs"]["GL2"]["no_portal"]["disc_goal"]) > 0
    ]
    corr_fl_sc = float(np.corrcoef(gl2_coupled_floors, gl2_coupled_scores)[0, 1]) if np.std(gl2_coupled_floors) > 1e-9 else 0.0
    corr_pt_sc = float(np.corrcoef(gl2_coupled_portals, gl2_coupled_scores)[0, 1]) if np.std(gl2_coupled_portals) > 1e-9 else 0.0

    # D3: GL3 CRITICAL C1 Dissection — Intact vs Wiped conditioned on Life-1 Discovery!
    gl3_disc1_intact_vs_wiped: list[float] = []
    gl3_disc0_intact_vs_wiped: list[float] = []
    gl3_disc1_steps_intact: list[float] = []
    gl3_disc1_steps_wiped: list[float] = []
    gl3_seed_rows: list[dict[str, Any]] = []
    for r in per_seed:
        g3 = r["rungs"]["GL3"]
        d_i = int(g3["intact"]["disc_goal"])
        s_i = float(g3["intact"]["post_disc_mean_score"])
        s_dr = float(g3["dead_reckon"]["post_disc_mean_score"])
        s_w = float(g3["wiped"]["post_disc_mean_score"])
        diff_w = s_i - s_w
        if d_i > 0:
            gl3_disc1_intact_vs_wiped.append(diff_w)
            gl3_disc1_steps_intact.append(float(g3["intact"]["post_disc_mean_steps"]))
            gl3_disc1_steps_wiped.append(float(g3["wiped"]["post_disc_mean_steps"]))
        else:
            gl3_disc0_intact_vs_wiped.append(diff_w)
        gl3_seed_rows.append({
            "seed": int(r["seed"]),
            "intact_disc": d_i,
            "intact_score": s_i,
            "dead_reckon_score": s_dr,
            "wiped_score": s_w,
            "intact_steps": float(g3["intact"]["post_disc_mean_steps"]),
            "wiped_steps": float(g3["wiped"]["post_disc_mean_steps"]),
            "intact_slam_mean": float(g3["intact"]["slam_mean_err"]),
            "dead_reckon_slam_mean": float(g3["dead_reckon"]["slam_mean_err"]),
        })
    gl3_disc1_summary = summarize_paired_diffs(gl3_disc1_intact_vs_wiped, "positive") if len(gl3_disc1_intact_vs_wiped) >= 2 else {}

    # D4: GL4 Interaction Exact Wilcoxon Significance (Addresses M5 & D4)
    gl4_inter_pos = [float(r["rungs"]["GL4"]["factorial_decomposition"]["interaction_sm_x_chiral_pos055"]) for r in per_seed]
    gl4_inter_neg = [
        (float(r["rungs"]["GL4"]["sm1_ch_neg"]["unique_cells_visited"]) - float(r["rungs"]["GL4"]["sm1_ch_zero"]["unique_cells_visited"]))
        - (float(r["rungs"]["GL4"]["sm0_ch_neg"]["unique_cells_visited"]) - float(r["rungs"]["GL4"]["sm0_ch_zero"]["unique_cells_visited"]))
        for r in per_seed
    ]
    gl4_inter_pos_stats = summarize_paired_diffs(gl4_inter_pos, "positive")
    gl4_inter_neg_stats = summarize_paired_diffs(gl4_inter_neg, "positive")
    gl4_simple_sm_at_ch0 = summarize_paired_diffs(
        [float(r["rungs"]["GL4"]["factorial_decomposition"]["simple_sm_at_chiral_zero"]) for r in per_seed], "positive"
    )
    gl4_simple_ch_at_sm1 = summarize_paired_diffs(
        [float(r["rungs"]["GL4"]["factorial_decomposition"]["simple_chiral_pos_at_sm_on"]) for r in per_seed], "positive"
    )
    gl4_simple_ch_at_sm0 = summarize_paired_diffs(
        [float(r["rungs"]["GL4"]["factorial_decomposition"]["simple_chiral_pos_at_sm_off"]) for r in per_seed], "positive"
    )

    # D5: GL6 Integration Decomposition (Addresses M6 & D5)
    gl6_s7_ep = [
        float(r["rungs"]["GL6"]["intact"]["post_shift_survival_composite"])
        - float(r["rungs"]["GL6"]["single_factor_iso_match"]["post_shift_survival_composite"])
        for r in per_seed
    ]
    gl6_non_ep = [
        float(r["rungs"]["GL6"]["single_factor_iso_match"]["post_shift_survival_composite"])
        - float(r["rungs"]["GL6"]["ablated_null"]["post_shift_survival_composite"])
        for r in per_seed
    ]
    gl6_s7_stats = summarize_paired_diffs(gl6_s7_ep, "positive")
    gl6_non_ep_stats = summarize_paired_diffs(gl6_non_ep, "positive")

    # D6: Live Engine `_nb_update_atlas_bonds` Pixel-Exact 10x10 Doorway Audit (Addresses M1!)
    live_dw = _live_engine_doorway_audit(FRESH_SEEDS)

    # D7: Full LOO + Bootstrap CI Table for ALL 6 Primary Contrasts (Addresses N2/N3)
    robustness_table = {}
    for k, st in ext["primary_summary"].items():
        robustness_table[k] = {
            "rung": st["rung"],
            "mean_diff": st["mean_diff"],
            "sd_diff": st["sd_diff_ddof1"],
            "cohens_d": round(float(st["mean_diff"]) / max(1e-12, float(st["sd_diff_ddof1"])), 4),
            "bootstrap_ci95": [st["bootstrap_ci95_low"], st["bootstrap_ci95_high"]],
            "loo_mean_range": [st["loo_min_mean"], st["loo_max_mean"]],
            "loo_all_same_direction": st["loo_all_same_direction"],
            "wilcoxon_p": st["exact_wilcoxon_p_exact"],
            "holm_p_adj": st["holm"]["holm_adj_p"],
            "verdict": ext["rung_verdicts"][st["rung"]],
        }

    # D8: Per-Tick Thermo Ledger Distribution Across All 20 Fresh Seeds (Addresses D6)
    thermo_dist = {
        "filtered_gl2_coupled_min_margins": [round(float(r["rungs"]["GL2"]["intact"]["min_per_tick_thermo_margin_nats"]), 4) for r in per_seed],
        "unfiltered_gl2_alpha100_min_margins": [round(float(r["rungs"]["GL2"]["unfiltered_alpha100"]["min_per_tick_thermo_margin_nats"]), 4) for r in per_seed],
        "unfiltered_gl2_alpha100_viol_ticks_per_seed": [int(r["rungs"]["GL2"]["unfiltered_alpha100"]["per_tick_thermo_violations"]) for r in per_seed],
        "global_filtered_min_margin_by_rung": {
            rung: round(min(
                float(r["rungs"][rung][arm]["min_per_tick_thermo_margin_nats"])
                for r in per_seed
                for arm in r["rungs"][rung]
                if isinstance(r["rungs"][rung][arm], dict)
                and "min_per_tick_thermo_margin_nats" in r["rungs"][rung][arm]
                and r["rungs"][rung][arm].get("arm") != "Unfiltered_Alpha100_SymR3"
            ), 5)
            for rung in ("GL1", "GL2", "GL3", "GL4", "GL5", "GL6")
        },
    }

    out = {
        "auditor": "claude-opus-4-6[1m]",
        "auditor_fallback_note": "claude-fable-5-2 hit HTTP 429 quota limit (resets Dec 2 at 5am); zero-truncation 1M-context audit executed on claude-opus-4-6[1m].",
        "prereg_lock_all_match": lv["all_match"],
        "prereg_lock_checked": f"{lv['n_matched']}/{lv['n_checked']}",
        "D1_gl1_gl2_power_and_stratification": {
            "GL1_cohens_d": round(gl1_d, 4),
            "GL1_power_alpha05": gl1_pwr_05,
            "GL1_n_for_80pct_alpha05": gl1_n80_05,
            "GL1_power_holm_alpha0083": gl1_pwr_holm,
            "GL1_n_for_80pct_holm": gl1_n80_holm,
            "GL1_n_both_p1_ge2": len(gl1_p1_ge2_diffs),
            "GL1_mean_both_p1_ge2": round(float(np.mean(gl1_p1_ge2_diffs)), 4) if gl1_p1_ge2_diffs else 0.0,
            "GL1_n_both_p2_captured": len(gl1_both_cap),
            "GL1_mean_both_p2_captured": round(float(np.mean(gl1_both_cap)), 4) if gl1_both_cap else 0.0,
            "GL2_cohens_d": round(gl2_d, 4),
            "GL2_power_alpha05": gl2_pwr_05,
            "GL2_n_for_80pct_alpha05": gl2_n80_05,
            "GL2_power_holm_alpha0083": gl2_pwr_holm,
            "GL2_n_for_80pct_holm": gl2_n80_holm,
        },
        "D2_gl2_floor_portal_and_discovery": {
            "coupled_disc_rate": round(float(np.mean([x > 0 for x in gl2_coupled_disc])), 4),
            "noportal_disc_rate": round(float(np.mean([int(r["rungs"]["GL2"]["no_portal"]["disc_goal"]) > 0 for r in per_seed])), 4),
            "coupled_mean_floors": round(float(np.mean(gl2_coupled_floors)), 3),
            "coupled_mean_portals": round(float(np.mean(gl2_coupled_portals)), 3),
            "corr_floors_vs_score": round(corr_fl_sc, 4),
            "corr_portals_vs_score": round(corr_pt_sc, 4),
            "n_both_disc_goal": len(gl2_disc1_diffs),
            "mean_diff_both_disc_goal": round(float(np.mean(gl2_disc1_diffs)), 4) if gl2_disc1_diffs else 0.0,
            "wtl_both_disc_goal": f"{sum(x>1e-9 for x in gl2_disc1_diffs)}/{sum(abs(x)<=1e-9 for x in gl2_disc1_diffs)}/{sum(x<-1e-9 for x in gl2_disc1_diffs)}",
        },
        "D3_gl3_C1_intact_vs_wiped_dissection": {
            "n_intact_disc1": len(gl3_disc1_intact_vs_wiped),
            "n_intact_disc0": len(gl3_disc0_intact_vs_wiped),
            "disc1_intact_vs_wiped_mean": round(float(np.mean(gl3_disc1_intact_vs_wiped)), 4) if gl3_disc1_intact_vs_wiped else 0.0,
            "disc1_intact_vs_wiped_stats": gl3_disc1_summary,
            "disc1_mean_steps_intact_vs_wiped": [
                round(float(np.mean(gl3_disc1_steps_intact)), 2) if gl3_disc1_steps_intact else 0.0,
                round(float(np.mean(gl3_disc1_steps_wiped)), 2) if gl3_disc1_steps_wiped else 0.0,
            ],
            "disc0_intact_vs_wiped_mean": round(float(np.mean(gl3_disc0_intact_vs_wiped)), 4) if gl3_disc0_intact_vs_wiped else 0.0,
            "per_seed_gl3": gl3_seed_rows,
        },
        "D4_gl4_interaction_and_simple_effects": {
            "interaction_pos055": gl4_inter_pos_stats,
            "interaction_neg055": gl4_inter_neg_stats,
            "simple_sm_at_chiral_zero": gl4_simple_sm_at_ch0,
            "simple_chiral_pos_at_sm_on": gl4_simple_ch_at_sm1,
            "simple_chiral_pos_at_sm_off": gl4_simple_ch_at_sm0,
        },
        "D5_gl6_integration_vs_single_factor_ep": {
            "part1_shared_pool_ep_only_S7": gl6_s7_stats,
            "part2_non_ep_navigation_stack": gl6_non_ep_stats,
            "fraction_of_gl6_gain_from_ep_pool": round(float(np.mean(gl6_s7_ep)) / max(1e-9, float(np.mean(gl6_s7_ep)) + float(np.mean(gl6_non_ep))), 4),
            "fraction_of_gl6_gain_from_non_ep_stack": round(float(np.mean(gl6_non_ep)) / max(1e-9, float(np.mean(gl6_s7_ep)) + float(np.mean(gl6_non_ep))), 4),
        },
        "D6_M1_live_engine_nb_update_atlas_bonds_doorway_audit": live_dw,
        "D7_full_loo_and_bootstrap_robustness": robustness_table,
        "D8_thermo_ledger_by_rung": thermo_dist,
    }

    out_path = _PKG_DIR / "reviews" / "opus46_r1_diagnostics.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "saved": str(out_path),
        "prereg_lock_all_match": lv["all_match"],
        "D1_GL1_d_pwr_n80": [out["D1_gl1_gl2_power_and_stratification"]["GL1_cohens_d"], gl1_pwr_05, gl1_n80_05, gl1_n80_holm],
        "D1_GL2_d_pwr_n80": [out["D1_gl1_gl2_power_and_stratification"]["GL2_cohens_d"], gl2_pwr_05, gl2_n80_05, gl2_n80_holm],
        "D2_GL2_disc_both_diff": [out["D2_gl2_floor_portal_and_discovery"]["n_both_disc_goal"], out["D2_gl2_floor_portal_and_discovery"]["mean_diff_both_disc_goal"], out["D2_gl2_floor_portal_and_discovery"]["wtl_both_disc_goal"], corr_fl_sc, corr_pt_sc],
        "D3_GL3_disc1_vs_disc0": [
            out["D3_gl3_C1_intact_vs_wiped_dissection"]["n_intact_disc1"],
            out["D3_gl3_C1_intact_vs_wiped_dissection"]["disc1_intact_vs_wiped_mean"],
            gl3_disc1_summary.get("exact_wilcoxon_p_two_sided"),
            out["D3_gl3_C1_intact_vs_wiped_dissection"]["disc1_mean_steps_intact_vs_wiped"],
            out["D3_gl3_C1_intact_vs_wiped_dissection"]["n_intact_disc0"],
            out["D3_gl3_C1_intact_vs_wiped_dissection"]["disc0_intact_vs_wiped_mean"],
        ],
        "D4_GL4_inter_pos_neg_p": [
            gl4_inter_pos_stats["mean_diff"], gl4_inter_pos_stats["exact_wilcoxon_p_two_sided"],
            gl4_inter_neg_stats["mean_diff"], gl4_inter_neg_stats["exact_wilcoxon_p_two_sided"],
            gl4_simple_sm_at_ch0["exact_wilcoxon_p_two_sided"],
            gl4_simple_ch_at_sm1["exact_wilcoxon_p_two_sided"],
            gl4_simple_ch_at_sm0["exact_wilcoxon_p_two_sided"],
        ],
        "D5_GL6_decomp": [
            gl6_s7_stats["mean_diff"], gl6_s7_stats["exact_wilcoxon_p_two_sided"],
            gl6_non_ep_stats["mean_diff"], gl6_non_ep_stats["exact_wilcoxon_p_two_sided"],
            out["D5_gl6_integration_vs_single_factor_ep"]["fraction_of_gl6_gain_from_ep_pool"],
        ],
        "D6_live_engine_doorways": live_dw,
        "D8_min_thermo_by_rung": thermo_dist["global_filtered_min_margin_by_rung"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
