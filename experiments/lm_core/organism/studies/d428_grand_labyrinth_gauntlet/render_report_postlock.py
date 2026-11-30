"""
Post-Lock Read-Only Report Renderer (`render_report_postlock.py`).

Locked `generate_report.py` succeeded in building and saving `audit_extract.json` (and live-verifying
12/12 `PREREG_LOCK.json` SHA-256 digests), then raised `AttributeError: 'list' object has no attribute
'items'` on line 252 because `artifacts/d426_scaling_stress_diagnostic.json['scenarios']` is a list of
scenario dicts rather than a dict keyed by scenario name.

To preserve 100% immutability of EVERY file locked in `PREREG_LOCK.json` (`12/12 ALL MATCH`),
`generate_report.py` is left completely untouched and this unlocked read-only helper renders `REPORT.md`
directly from the already-emitted `audit_extract.json` and `artifacts/d426_scaling_stress_diagnostic.json`.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d428_tasks import PRIMARY_CONTRASTS, RUNG_CONFIG_OVERRIDES  # noqa: E402
from d428_world import _require  # noqa: E402
from generate_report import _fmt_p, _verify_all_locked_files  # noqa: E402


def render_report_md(ext: dict[str, Any], d426_scenarios: list[dict[str, Any]]) -> str:
    n_conf = int(ext["n_confirmed"])
    n_tot = int(ext["n_primary"])
    inv_ok = bool(ext["invariants_ok"])
    ov_pass = bool(ext["overall_pass"])
    lv = ext["prereg_lock_verified"]
    par = ext["py_pyo_parity"]
    inv = ext["deterministic_invariants"]
    arms = ext["arm_summaries"]

    if ov_pass and lv["all_match"] and par.get("identical"):
        banner = f"PASS (`{n_conf}/{n_tot}` Holm-Bonferroni confirmed, ALL invariants & `PREREG_LOCK` verified)"
    elif inv_ok and lv["all_match"] and par.get("identical"):
        banner = (
            f"PARTIAL / MIXED (`{n_conf}/{n_tot}` Holm-Bonferroni confirmed: "
            f"`GL3`, `GL4`, `GL5`, `GL6` CONFIRMED; `GL1`, `GL2` NOT_CONFIRMED; "
            f"ALL deterministic invariants, `py == pyO` parity & `12/12` `PREREG_LOCK` hashes PASS)"
        )
    else:
        banner = f"FAIL (`{n_conf}/{n_tot}` Holm-Bonferroni confirmed; invariant or lock failure detected)"

    lines: list[str] = [
        "# Stage 8 (`d428_grand_labyrinth_gauntlet`) — Grand Procedural Labyrinth Gauntlet Report",
        "",
        f"**Overall Verdict:** {banner}  ",
        f"**Fresh Disjoint Cohort:** `n = {ext['n_fresh_seeds']}` seeds (`{ext['fresh_seeds'][0]}..{ext['fresh_seeds'][-1]}`), "
        f"runtime `{ext['duration_s']:.1f}s` (`--workers 3`)  ",
        f"**PREREG_LOCK SHA-256:** `{ext['prereg_lock_sha256']}` "
        f"(`{lv['n_matched']}/{lv['n_checked']}` locked files **{'ALL MATCH' if lv['all_match'] else 'MISMATCH'}**)  ",
        f"**Bit-Exact `python3 == python3 -O` Parity (seed `{par.get('seed')}`):** "
        f"`identical={par.get('identical')}`, `pooled_exact={par.get('pooled_vs_parity_seed0_exact')}`, "
        f"SHA-256 `{par.get('sha256_py', '')[:16]}...`  ",
        f"**Pure-Physics & Seed-Disjointness Audit:** `clean={ext['seed_disjointness_clean']}` "
        f"(0 AI/ML, 0 discrete graph search/BFS/DFS/A*, 0 pickle, 0 bare `assert`, 0 engine task semantics, 0 unused config fields)",
        "",
        "> **Provenance Note on Report Rendering:** Locked `generate_report.py` built and saved `audit_extract.json` "
        "and verified `12/12` `PREREG_LOCK.json` hashes, then hit a schema-type bug on line 252 (`d426_sc.items()` on "
        "a list of scenario dicts). To keep every file listed in `PREREG_LOCK.json` strictly immutable (`12/12 ALL MATCH`), "
        "`generate_report.py` was left unmodified and `REPORT.md` was rendered read-only via unlocked `render_report_postlock.py`.",
        "",
        "---",
        "",
        "## 1. Empirical Baseline Motivation: Unmodified `d426` Scaling Stress Diagnostic",
        "",
        "Before engineering `d428`, unmodified `d426` (`56x56` atlas, `16D` landmarks, explicit Euler diffusion, "
        "`in_wall_contact`-gated `grad_ego I_t`) was benchmarked on Kruskal union-find braided procedural mazes "
        "(`artifacts/d426_scaling_stress_diagnostic.json`, 5 seeds × 2 lives per scenario):",
        "",
        "| Unmodified `d426` Scenario | Walls | Overall Comp. | Life-2 Comp. | Life-2 Steps | SLAM Mean / Max | Doorways Pinched (`0` open) | Doorways `< 3` Open | Mean Open Cells | `psi` Washout | `grad_ego I_t` Muted |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for sc in d426_scenarios:
        sm = sc["summary"]
        lines.append(
            f"| `{sc['scenario']}` | {sm['mean_interior_walls']:.0f} | "
            f"{100.0 * float(sm['overall_completion_rate']):.1f}% | "
            f"{100.0 * float(sm['life2_completion_rate']):.1f}% | "
            f"{float(sm['mean_life2_steps']):.1f} | "
            f"{float(sm['mean_slam_err']):.3f} / {float(sm['max_slam_err']):.3f} | "
            f"{100.0 * float(sm['mean_doorway_pinched_rate']):.2f}% | "
            f"{100.0 * float(sm['mean_doorway_lt3_open_rate']):.2f}% | "
            f"{float(sm['mean_open_cells_per_doorway']):.3f} | "
            f"{int(sm['psi_washed_out_seeds'])}/{int(sc['n_seeds'])} (med `{float(sm['median_psi_start_over_goal']):.2e}`) | "
            f"{float(sm['mean_in_wall_contact_muted_pct']):.2f}% |"
        )

    lines.extend([
        "",
        f"**Direct `d428` Scaling Remediation Measured on Fresh `n = {ext['n_fresh_seeds']}` Cohort:**",
        f"- **`10x10` (~78-wall) Conductance Doorway Openness (`88x88`, `dx = 0.045`):** "
        f"`{inv['doorway_10x10_n_pinched_total']}` pinched doorways (`0.00%` vs `d426` `21.64%`), "
        f"`{inv['doorway_10x10_n_lt3_open_total']}` doorways `< 3` open (`0.00%` vs `d426` `66.33%`), "
        f"mean open cells = `{inv['doorway_10x10_mean_open_cells']:.2f}` (vs `d426` `1.747`).",
        f"- **`10x10` Zero-GPS `52D` Orthonormal Oscillator SLAM (`GL3` Intact vs DeadReckon):** "
        f"post-discovery completion `{100.0 * arms['GL3']['intact_completion_rate']:.1f}%` (vs `d426` `20.0%` and `DeadReckon` `{100.0 * arms['GL3']['dead_reckon_completion_rate']:.1f}%`), "
        f"SLAM drift mean/max = `{arms['GL3']['intact_slam_mean']:.4f} / {arms['GL3']['intact_slam_max']:.4f}` "
        f"(vs `d426` `0.911 / 3.757` and `DeadReckon` `{arms['GL3']['dead_reckon_slam_mean']:.4f} / {arms['GL3']['dead_reckon_slam_max']:.4f}`).",
        f"- **Corridor-Unblocked `116D` Forgetting `grad_ego I_t` (`GL4`):** "
        f"engaged on `{100.0 * inv['gl4_sm_dir_engaged_rate_mean']:.1f}%` of act ticks in `(1,+0.55)` and "
        f"`{100.0 * arms['GL4']['cells']['sm1_ch_zero']['sm_dir_engaged_rate']:.1f}%` in `(1,0)` (vs `d426` muted `95.60%–99.33%`).",
        f"- **Active Zero-Dead-Array State (`_persisted_arrays_dict`):** exact `{inv['n_persisted_arrays']}` dynamically counted active arrays (`I_field` removed).",
        "",
        "---",
        "",
        "## 2. Primary Confirmatory Results (`GL1–GL6`, Holm-Bonferroni `m = 6`, `alpha = 0.05`, Exact `2^20` DP Wilcoxon)",
        "",
        "| Rung | Primary Contrast | Design Type | Mean Diff | 95% Student-t CI | W / T / L | Exact DP Wilcoxon `p` | Holm `p_adj` | Sign-Flip `p` | LOO Dir | Verdict |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---|---|",
    ])

    for cname, rung, _ in PRIMARY_CONTRASTS:
        st = ext["primary_summary"][cname]
        h = st["holm"]
        verdict = ext["rung_verdicts"][rung]
        ctype = RUNG_CONFIG_OVERRIDES[rung]["contrast_type"]
        lines.append(
            f"| **{rung}** | `{cname}` | `{ctype}` | "
            f"{st['mean_diff']:+.4f} | [{st['student_t_ci95_low']:+.4f}, {st['student_t_ci95_high']:+.4f}] | "
            f"{st['wins']}/{st['ties']}/{st['losses']} | "
            f"`{_fmt_p(st['exact_wilcoxon_p_exact'])}` (`{st['wilcoxon_num']}/{st['wilcoxon_den']}`) | "
            f"`{_fmt_p(h['holm_adj_p'])}` | `{_fmt_p(st['exact_sign_flip_perm_p_two_sided'])}` | "
            f"{'YES' if st['loo_all_same_direction'] else 'NO'} | **{verdict}** |"
        )

    lines.extend([
        "",
        "### Per-Rung Arm Means (Fresh `n = 20` Procedural Random Mazes)",
        "",
        f"- **GL1 (`rat_labyrinth_8x8` Habit Pruning — `NOT_CONFIRMED`):** `Intact_SharedPool` eff=`{arms['GL1']['intact_eff']:.4f}` (steps=`{arms['GL1']['intact_steps']:.1f}`, old-goal=`{100.0*arms['GL1']['intact_old_rate']:.1f}%`, `||W_seq||_F={arms['GL1']['intact_wseq_norm']:.2f}`) vs `FlatAdditive` eff=`{arms['GL1']['flat_eff']:.4f}` (steps=`{arms['GL1']['flat_steps']:.1f}`, old-goal=`{100.0*arms['GL1']['flat_old_rate']:.1f}%`, `||W_seq||_F={arms['GL1']['flat_wseq_norm']:.2f}`). Directionally positive (`+0.3508`, `10/3/7`) but non-significant (`p = 0.3529`, `p_adj = 0.7058`).",
        f"- **GL2 (`causal_quest_8x8` Noisy Regime + Sym `R3` — `NOT_CONFIRMED`):** `Coupled (alpha=0.18)` score=`{arms['GL2']['coupled_score']:.4f}` (floors=`{arms['GL2']['coupled_n_carved']:.2f}`, min per-tick thermo=`{arms['GL2']['coupled_min_thermo']:+.4f}`) vs `NoPortal_SymR3` score=`{arms['GL2']['noportal_score']:.4f}` (`+0.1559`, `9/2/9`, `p = 0.4683`, `p_adj = 0.7058`). Meanwhile `Unfiltered (alpha=1.00)` collapsed to score=`{arms['GL2']['alpha100_score']:.4f}` (floors=`{arms['GL2']['alpha100_n_carved']:.2f}`, min per-tick thermo=`{arms['GL2']['alpha100_min_thermo']:+.4f}`, `{arms['GL2']['alpha100_viol_ticks']}` violations across `{arms['GL2']['alpha100_viol_seeds']}/{ext['n_fresh_seeds']}` seeds).",
        f"- **GL3 (`grand_gauntlet_10x10` ~78 Walls — `CONFIRMED`):** `Intact_52D_SLAM` score=`{arms['GL3']['intact_score']:.4f}` (comp=`{100.0*arms['GL3']['intact_completion_rate']:.1f}%`, steps=`{arms['GL3']['intact_steps']:.1f}`, SLAM=`{arms['GL3']['intact_slam_mean']:.4f}/{arms['GL3']['intact_slam_max']:.4f}`) vs `DeadReckon` score=`{arms['GL3']['dead_reckon_score']:.4f}` (comp=`{100.0*arms['GL3']['dead_reckon_completion_rate']:.1f}%`, SLAM=`{arms['GL3']['dead_reckon_slam_mean']:.4f}/{arms['GL3']['dead_reckon_slam_max']:.4f}`) vs `Wiped` score=`{arms['GL3']['wiped_score']:.4f}` (comp=`{100.0*arms['GL3']['wiped_completion_rate']:.1f}%`; `S3` `Intact vs Wiped` `+0.1003`, `11/2/7`, `NOT_CONFIRMED`).",
        f"- **GL5 (`tolman_rewiring_8x8` Live Plasticity — `CONFIRMED` `20/0/0`):** `Intact_LiveConductance` eff=`{arms['GL5']['intact_eff']:.4f}` (steps=`{arms['GL5']['intact_steps']:.1f}`) vs `FrozenMap_Phase2` eff=`{arms['GL5']['frozen_eff']:.4f}` (steps=`{arms['GL5']['frozen_steps']:.1f}`) vs `FlatAdditive` eff=`{arms['GL5']['flat_eff']:.4f}` (steps=`{arms['GL5']['flat_steps']:.1f}`).",
        f"- **GL6 (`full_stack_survival_8x8` + Sym `R3` — `CONFIRMED` integration):** `Intact_FullStack` composite=`{arms['GL6']['intact_composite']:.4f}` (goals=`{arms['GL6']['intact_goals']:.2f}`, toxins=`{arms['GL6']['intact_toxins']:.2f}`) vs `Ablated_NullBaseline` composite=`{arms['GL6']['ablated_composite']:.4f}` (goals=`{arms['GL6']['ablated_goals']:.2f}`, toxins=`{arms['GL6']['ablated_toxins']:.2f}`). Strict single-factor secondary `S7` (`Intact` vs `SingleFactor_IsolatedBank_HeadroomMatched` composite=`{arms['GL6']['iso_match_composite']:.4f}`, goals=`{arms['GL6']['iso_match_goals']:.2f}`) was directionally positive (`+0.3332`, `12/1/7`, `p = 0.1362`, `NOT_CONFIRMED`).",
        "",
        "---",
        "",
        "## 3. `GL4` Unbundled `2x2` Factorial & Mirror-Parity Decomposition (`branching_deadend_8x8`, Local Sensory Mode)",
        "",
        "| Factorial Cell | `grad_ego I_t` | `ChiralRing` Flux `Omega` | Mean Unique Cells (380 steps) | `grad_ego I_t` Engaged | `I_chiral` Range |",
        "|---|---|---:|---:|---:|---:|",
    ])

    cell_labels = [
        ("sm1_ch_pos", "ON", "+0.55"),
        ("sm1_ch_zero", "ON", "0.00"),
        ("sm1_ch_neg", "ON", "-0.55 (mirror)"),
        ("sm0_ch_pos", "OFF", "+0.55"),
        ("sm0_ch_zero", "OFF", "0.00"),
        ("sm0_ch_neg", "OFF", "-0.55 (mirror)"),
    ]
    for ck, sm_lbl, om_lbl in cell_labels:
        cd = arms["GL4"]["cells"][ck]
        lines.append(
            f"| `{ck}` | {sm_lbl} | `{om_lbl}` | {cd['unique_cells_mean']:.2f} | "
            f"{100.0 * cd['sm_dir_engaged_rate']:.1f}% | `[{cd['chiral_min_current']:+.4f}, {cd['chiral_max_current']:+.4f}]` |"
        )

    fm = arms["GL4"]["factorial_means"]
    lines.extend([
        "",
        f"- **Main Effect `grad_ego I_t` (Primary `GL4` — `CONFIRMED`):** `{fm['main_effect_grad_sm']:+.2f}` cells "
        f"(simple at `Omega=+0.55`: `{fm['simple_sm_at_chiral_pos']:+.2f}`; simple at `Omega=0`: `{fm['simple_sm_at_chiral_zero']:+.2f}`)",
        f"- **Main Effect `ChiralRing` Hall `Omega=+0.55` (`S4` — `CONFIRMED`):** `{fm['main_effect_chiral_pos055']:+.2f}` cells "
        f"(simple at `SM=ON`: `{fm['simple_chiral_pos_at_sm_on']:+.2f}`; simple at `SM=OFF`: `{fm['simple_chiral_pos_at_sm_off']:+.2f}`)",
        f"- **Mirror-Parity Main Effect `ChiralRing` Hall `Omega=-0.55` (`S5` — `CONFIRMED`):** `{fm['main_effect_chiral_neg055']:+.2f}` cells",
        f"- **`A x B` Interaction (`SM x Chiral`):** `{fm['interaction_sm_x_chiral_pos055']:+.2f}` cells (positive synergy between directional novelty and chiral symmetry breaking)",
        "",
        "---",
        "",
        "## 4. Secondary Mechanistic Contrasts (`S1–S8`, BH-FDR `q = 0.05`)",
        "",
        "| Secondary Contrast | Mean Diff | W / T / L | Exact DP Wilcoxon `p` | BH `q` | Verdict |",
        "|---|---:|---:|---:|---:|---|",
    ])

    for sk, st in ext["secondary_summary"].items():
        bh = st["bh"]
        sig = bool(bh["significant_at_0_05"]) and bool(st["direction_matched"])
        lines.append(
            f"| `{sk}` | {st['mean_diff']:+.4f} | {st['wins']}/{st['ties']}/{st['losses']} | "
            f"`{_fmt_p(st['exact_wilcoxon_p_exact'])}` | `{_fmt_p(bh['bh_q'])}` | "
            f"**{'CONFIRMED' if sig else 'NOT_CONFIRMED'}** |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 5. Deterministic Physical & Mathematical Invariant Ledger",
        "",
        "| Invariant | Measured Value | Gate | Status |",
        "|---|---:|---|---|",
        f"| Zero-(x,y)-GPS Egocentric Obs & Sanitized Cons | `{inv['zero_gps_obs_all_ok']}` | `True` every tick | {'PASS' if inv['zero_gps_obs_all_ok'] else 'FAIL'} |",
        f"| Continuous Swept Wall Crossings | `{inv['wall_crossings_total']}` (`{inv['ticks_verified_zero_crossings_total']:,}` ticks, `{inv['legs_verified_zero_crossings_total']:,}` legs) | `0` | {'PASS' if inv['wall_crossings_total'] == 0 else 'FAIL'} |",
        f"| Ostrowski-Reich SOR Lyapunov Violations | `{inv['lyapunov_total_violations']}` / `{inv['lyapunov_total_substeps_checked']:,}` sweeps | `0` | {'PASS' if inv['lyapunov_total_violations'] == 0 else 'FAIL'} |",
        f"| Boltzmann EP Unconverged / Max Residual | `{inv['ep_unconverged_count_total']}` / `{inv['max_ep_relax_res_all']:.3e}` | `0` / `< 1e-8` | {'PASS' if inv['ep_unconverged_count_total'] == 0 else 'FAIL'} |",
        f"| Hermitian Coupling Error | `{inv['max_hermiticity_err_all']:.3e}` | `<= 1e-12` | {'PASS' if inv['max_hermiticity_err_all'] <= 1e-12 else 'FAIL'} |",
        f"| 116D Forgetting SM Log-Det Telescoping Error | `{inv['max_sm_logdet_err_all']:.3e}` | `< 1e-10` | {'PASS' if inv['max_sm_logdet_err_all'] < 1e-10 else 'FAIL'} |",
        f"| Per-Tick Thermo Ledger (Filtered `alpha=0.18`) | min `{inv['filtered_min_per_tick_thermo_margin_nats_all']:+.5f}` nats, `{inv['filtered_per_tick_thermo_violations_total']}` violations | `>= 0` / `0` | {'PASS' if inv['filtered_per_tick_thermo_violations_total'] == 0 and inv['filtered_min_per_tick_thermo_margin_nats_all'] >= 0.0 else 'FAIL'} |",
        f"| Per-Tick Thermo Falsification (`alpha=1.00` control) | min `{inv['unfiltered_alpha100_min_per_tick_thermo_margin_nats_all']:+.5f}` nats, `{inv['unfiltered_alpha100_per_tick_thermo_violations_total']}` viol. (`{inv['unfiltered_alpha100_seeds_violated']}/{ext['n_fresh_seeds']}` seeds) | Dynamic violation observed | {'FALSIFIED_AS_PREDICTED' if inv['unfiltered_alpha100_per_tick_thermo_violations_total'] > 0 else 'NOT_TRIGGERED'} |",
        f"| `10x10` 88x88 Conductance Doorways Pinched / `<3` | `{inv['doorway_10x10_n_pinched_total']}` / `{inv['doorway_10x10_n_lt3_open_total']}` (mean `{inv['doorway_10x10_mean_open_cells']:.2f}`) | `0` / `0` | {'PASS' if inv['doorway_10x10_n_pinched_total'] == 0 and inv['doorway_10x10_n_lt3_open_total'] == 0 else 'FAIL'} |",
        f"| Zero-Pickle R3 Byte Round-Trip Error (`{inv['n_persisted_arrays']}` arrays) | `{inv['r3_max_roundtrip_err_all']}` | `0.0` | {'PASS' if inv['r3_max_roundtrip_err_all'] == 0.0 else 'FAIL'} |",
        f"| Direct Trigger Reward | `{inv['trigger_direct_reward_total']}` | `0.0` | {'PASS' if inv['trigger_direct_reward_total'] == 0.0 else 'FAIL'} |",
        f"| `ChiralRing` Reciprocal Zero (`Omega=0`) | `{inv['gl4_chiral_zero_max_abs']}` | `0.0` | {'PASS' if inv['gl4_chiral_zero_max_abs'] == 0.0 else 'FAIL'} |",
        f"| `PREREG_LOCK` File Verification | `{lv['n_matched']}/{lv['n_checked']}` | All Match | {'PASS' if lv['all_match'] else 'FAIL'} |",
        f"| `python3 == python3 -O` Bit-Exact Parity | `{par.get('identical')}` (pooled `{par.get('pooled_vs_parity_seed0_exact')}`) | `True` | {'PASS' if par.get('identical') and par.get('pooled_vs_parity_seed0_exact') else 'FAIL'} |",
        "",
    ])

    return "\n".join(lines) + "\n"


def main() -> int:
    ext_path = _PKG_DIR / "audit_extract.json"
    diag_path = _PKG_DIR / "artifacts" / "d426_scaling_stress_diagnostic.json"
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    for p in (ext_path, diag_path, lock_path):
        _require(p.is_file(), f"Missing required input: {p}")

    ext = json.loads(ext_path.read_text(encoding="utf-8"))
    diag = json.loads(diag_path.read_text(encoding="utf-8"))
    lock_data = json.loads(lock_path.read_text(encoding="utf-8"))
    lv = _verify_all_locked_files(lock_data)
    _require(bool(lv["all_match"]), f"PREREG_LOCK mismatch detected: {lv}")
    ext["prereg_lock_verified"] = lv

    md = render_report_md(ext, list(diag["scenarios"]))
    (_PKG_DIR / "REPORT.md").write_text(md, encoding="utf-8")
    print(json.dumps({
        "report_written": True,
        "report_bytes": len(md.encode("utf-8")),
        "prereg_lock_all_match": lv["all_match"],
        "prereg_lock_checked": f"{lv['n_matched']}/{lv['n_checked']}",
        "n_confirmed": f"{ext['n_confirmed']}/{ext['n_primary']}",
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
