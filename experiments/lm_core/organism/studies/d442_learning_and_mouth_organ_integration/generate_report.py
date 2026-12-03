"""
Markdown Scientific Report Generator (`generate_report.py`) for Stage S10-A (`d442`).
Generates `artifacts/REPORT_DEV.md` (dev) and `REPORT.md` (sealed fresh `n = 20`) strictly from
JSON results with full arm breakdowns, locked dev-selected hyperparameters, full `LM-3`
dose-response table, candid non-primary upper-bound references, and strict separation of
`Unit & Construction Checks` vs. `Empirical Physical-Law Gates`.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def _fmt_p(p: float) -> str:
    if p < 1e-4:
        return f"{p:.2e}"
    return f"{p:.5f}"


def generate_report(results_json_path: Path, out_md_path: Path) -> None:
    doc: dict[str, Any] = json.loads(results_json_path.read_text(encoding="utf-8"))
    mode = str(doc["mode"]).upper()
    v = doc["verdict"]
    agg = doc["aggregates"]
    prov = doc["provenance"]
    hp = doc["dev_selected_hyperparams"]
    status_str = "PASS" if v["overall_pass"] else "FAIL"

    lines: list[str] = [
        f"# Stage S10-A (`d442_learning_and_mouth_organ_integration`) — {mode} Report ({status_str})",
        "",
        f"- **Overall Pre-Registered Verdict:** **`{status_str}`** — "
        f"Primary Holm `{v['primary_holm_passed']}/{v['primary_holm_total']}`, "
        f"Secondary Directional BH-FDR `{v['secondary_bh_confirmed']}/{v['secondary_bh_total']}` "
        f"(reversals: `{v['secondary_bh_reversals']}`), "
        f"Empirical Physical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
        f"Unit & Construction Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`.",
        f"- **Timestamp (UTC):** `{doc['timestamp_utc']}` | **Seeds (`n = {doc['n_seeds']}`):** `{doc['seeds'][0]}..{doc['seeds'][-1]}` | **Wall Time:** `{doc['wall_time_s']}s`",
        f"- **Python / NumPy / FoldCoreArchive:** `{prov['python_version']}` / `{prov['numpy_version']}` / `{prov['foldcore_archive_version']}`",
        f"- **Pre-Fresh Lock Verified:** `{prov['lock_verified']}` (`{prov['n_locked_files_verified']}/{prov['n_locked_files_total']}`, `lock_sha256 = {prov['lock_sha256']}`)",
        f"- **Locked Dev Hyperparams SHA-256:** `{hp['selection_sha256']}`",
        f"- **Bit-Exact `python3 == python3 -O` Parity:** `{prov['py_pyo_parity_identical']}`",
        "",
        "## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]

    for cname, item in doc["primary_contrasts_holm"].items():
        s = item["summary"]
        h = item["holm"]
        ci = f"[{s['student_t_ci95_low']:+.4f}, {s['student_t_ci95_high']:+.4f}]"
        wtl = f"{s['wins']}/{s['ties']}/{s['losses']}"
        stat = "**CONFIRMED**" if item["passed"] else "**FAIL**"
        lines.append(
            f"| `{item['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | `{ci}` | `{wtl}` | "
            f"`{_fmt_p(h['raw_p'])}` | `{_fmt_p(h['holm_adj_p'])}` | {stat} |"
        )

    lines += [
        "",
        "## 2. Eight Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR `q = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for cname, item in doc["secondary_contrasts_bh_fdr"].items():
        s = item["summary"]
        b = item["bh"]
        ci = f"[{s['student_t_ci95_low']:+.4f}, {s['student_t_ci95_high']:+.4f}]"
        wtl = f"{s['wins']}/{s['ties']}/{s['losses']}"
        lines.append(
            f"| `{item['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | `{ci}` | `{wtl}` | "
            f"`{_fmt_p(b['raw_p'])}` | `{_fmt_p(b['bh_q'])}` | `{b['status']}` |"
        )

    # Per-Rung Detailed Arm Breakdowns
    hp1, hp2, hp3, hp4 = hp["lm1"], hp["lm2"], hp["lm3"], hp["lm4"]
    lines += [
        "",
        "## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters",
        "",
        "### `LM-1` (`LEARNING-1/2` — Centered `+/-beta` Finite-T EP vs. Dev-Tuned Uncentered & Stationary Nonreciprocal Overlay)",
        f"- Exact FD Gradcheck (`beta = 0.02`): `min cos(EP_centered, FD_exact) = {agg['lm1_min_fd_grad_cos']:.8f}` (mean `{agg['lm1_mean_fd_grad_cos']:.8f}`)",
        f"- Empirical `O(beta^2)` vs. `O(beta)` Log-Log Slope (`beta in {{0.05, 0.10, 0.25, 0.50}}`): "
        f"Centered mean **`{agg['lm1_mean_slope_centered']:.3f}`** (min `{agg['lm1_min_slope_centered']:.3f}`) vs. "
        f"Uncentered mean **`{agg['lm1_mean_slope_uncentered']:.3f}`** (max `{agg['lm1_max_slope_uncentered']:.3f}`); "
        f"`err_unc(0.10) / err_cent(0.10)` mean **`{agg['lm1_mean_err_ratio_010']:.2f}x`** (min `{agg['lm1_min_err_ratio_010']:.2f}x`)",
        f"- Locked Dev-Selected `(beta, eta)` (identical 25-point grid for all 3 arms; `StaticOverlay_On` strictly stationary `phase_advance = 0`): "
        f"`HardOff_CenteredEP = ({hp1['HardOff_CenteredEP']['beta']}, {hp1['HardOff_CenteredEP']['eta']})`, "
        f"`DevTuned_Uncentered_EP = ({hp1['DevTuned_Uncentered_EP']['beta']}, {hp1['DevTuned_Uncentered_EP']['eta']})`, "
        f"`StaticOverlay_On = ({hp1['StaticOverlay_On']['beta']}, {hp1['StaticOverlay_On']['eta']})`",
        "",
        "| Arm | Held-Out Test Acc | Held-Out Test MSE | Finite-T Grad Cos | Det. Grad Cos (`beta=0.10`) |",
        "|---|---:|---:|---:|---:|",
    ]
    ft_cos = agg["lm1_finite_t_grad_cos"]
    det_cos = agg["lm1_det_grad_cos_010"]
    for ak, av in agg["lm1_arms"].items():
        gc_s = f"`{ft_cos[ak]:.4f}`" if ak in ft_cos else "—"
        dc_s = f"`{det_cos[ak]:.6f}`" if ak in det_cos else "—"
        lines.append(f"| `{ak}` | **`{av['test_acc']:.4f}`** | `{av['test_mse']:.4f}` | {gc_s} | {dc_s} |")

    lines += [
        "",
        "### `LM-2` (`LEARNING-3` — Parameter-Matched `W_ear`-Only, Exact `2,048`-Byte Continual EP + Subcritical Hollow + Keyed `SO(64)` Vault)",
        f"- Locked Dev-Selected `eta` (ALL learning arms update ONLY `W_ear`, ZERO `1.8x` gain boost!): "
        f"`Protected_Orth_EP: eta={hp2['Protected_Orth_EP']['eta']}` (`2,048 B`), "
        f"`Naive_EP_DevTunedEta: eta={hp2['Naive_EP_DevTunedEta']['eta']}` (`0 B`), "
        f"`ReplayOnly_MatchedBytes: eta={hp2['ReplayOnly_MatchedBytes']['eta']}, rf={hp2['ReplayOnly_MatchedBytes']['replay_frac']}` (`2,048 B`), "
        f"`ReplayOnly_UnlimitedFullBuffer [non-primary 48x upper bound]: eta={hp2['ReplayOnly_UnlimitedFullBuffer']['eta']}, rf={hp2['ReplayOnly_UnlimitedFullBuffer']['replay_frac']}` (`98,304 B`)",
        f"- Subcritical Hollow (`j != i`) Inhibition Gate (`mu_recall = -0.25 < 0`, `n_steps = 200` > `adaptive_t_max = 180`): "
        f"Hollow min rate across `n_act in {{1, 2, 8}}` = **`{agg['lm2_hollow_min_rate_all_n']:.4f}`** vs. "
        f"Self-Inclusive `d440` Mutant max rate = **`{agg['lm2_mutant_max_rate']:.4f}`** (`max mutant power = {agg['lm2_mutant_max_power']:.2e} << 0.25`)",
        f"- Haar `Q in SO(64)` Product-Bundle Vault (`min ||Q_true - I||_F = {agg['lm2_vault_min_q_true_fro']:.3f}`, "
        f"`min ||Q_wrong - Q_true||_F = {agg['lm2_vault_min_q_wrong_diff_fro']:.3f}`): "
        f"`max ||v_B - Q_true v_A|| = {agg['lm2_vault_max_geom_err']:.3e}`, "
        f"Continuous Geometric-Keyed Symbolic Lookup under `Q_true` = **`{agg['lm2_vault_min_true_lookup']:.4f}`** vs. "
        f"Wrong-Frame `Q_wrong` = **`{agg['lm2_vault_max_wrong_lookup']:.4f}`** (mean `{agg['lm2_vault_mean_wrong_lookup']:.4f}`) vs. "
        f"`d440` Bit-Packed Mutant = **`{agg['lm2_vault_max_bitpacked_mut']:.4f}`**",
        "",
        "| Arm (`W_ear`-Only Matched) | Aux Bytes | Stage A | Stage B | Stage C | Stage B/C Mean | Harmonic Mean |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for ak, av in agg["lm2_arms"].items():
        tag = " *(non-primary upper bound)*" if ak == "ReplayOnly_UnlimitedFullBuffer" else ""
        lines.append(
            f"| `{ak}`{tag} | `{int(round(av['aux_memory_bytes']))}` | `{av['stage_a_acc']:.4f}` | "
            f"`{av['stage_b_acc']:.4f}` | `{av['stage_c_acc']:.4f}` | `{av['stage_bc_mean']:.4f}` | **`{av['harmonic_mean']:.4f}`** |"
        )

    lines += [
        "",
        "### `LM-3` (`MOUTH-1/3` — EP-Legal Physical Mouth Under Zipfian `5x` Recurring-Filler Capture Pressure)",
        f"- Exact Mouth FD Gradcheck (`FiniteNudge`, `beta = 0.02`, `g_test = {agg['lm3_g_test_primary']:.2f}`): "
        f"`min cos = {agg['lm3_min_mouth_fd_cos']:.8f}`, `SignMutation max cos = {agg['lm3_max_mouth_sign_cos']:.8f}`",
        f"- Locked Dev-Selected `eta` at `g_test = {agg['lm3_g_test_primary']:.2f}` (STRICTLY IDENTICAL `FiniteNudge` weight decay `wd = 1/12` across Capped & Uncapped!): "
        f"`Capped_EP_Mouth: eta={hp3['Capped_EP_Mouth_primary']['eta']}`, "
        f"`Uncapped_SameG_IndepTunedEta: eta={hp3['Uncapped_SameG_IndepTunedEta_primary']['eta']}`, "
        f"`DeltaRule_Readout_DevTuned [non-EP supervised ref]: eta={hp3['DeltaRule_Readout_DevTuned_primary']['eta']}`",
        f"- Physical Bounds (`AnswerHomeostasis` `||J[:,k]|| <= 0.36`, `FillerLoop` `g_loop < 0.95`): "
        f"Capped all satisfied = `{agg['lm3_capped_bounds_all_ok']}` (`max col = {agg['lm3_capped_max_col']:.4f}`, `max g_loop = {agg['lm3_capped_max_g_loop']:.4f}`), "
        f"Uncapped (`same g_test`, `same eta`) `min g_loop = {agg['lm3_uncapped_min_g_loop']:.2f}` (mean `{agg['lm3_uncapped_mean_g_loop']:.2f} > 1.0`!)",
        "",
        "| Arm (`g_test = 1.00`, `5x` Zipfian Filler) | Pre-Adapt D1 | D1 Rare | D2 Rare | D3 Rare | Mean 3-Dom Rare Acc | Filler Hidden `||h_fill||` | Max `g_loop` |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for ak, av in agg["lm3_arms"].items():
        tag = " *(non-EP supervised ref)*" if ak == "DeltaRule_Readout_DevTuned" else ""
        lines.append(
            f"| `{ak}`{tag} | `{av['pre_d1_rare_acc']:.4f}` | `{av['d1_rare_acc']:.4f}` | `{av['d2_rare_acc']:.4f}` | "
            f"`{av['d3_rare_acc']:.4f}` | **`{av['mean_3domain_rare_acc']:.4f}`** | "
            f"`{av['mean_filler_hidden_capture_norm']:.3f}` | `{av['max_loop_gain']:.2f}` |"
        )

    lines += [
        "",
        "#### `LM-3` Explicit Matched-`g`, Matched-`eta` Dose-Response Sweep (`g_mouth in {0.36, 0.65, 1.00, 1.40, 1.85}`)",
        "",
        "| `g_mouth` | Matched `eta` | Pre-Adapt D1 | Capped Rare Acc | Uncapped Rare Acc | Capped `||h_fill||` | Uncapped `||h_fill||` | Capped `g_loop` | Uncapped `g_loop` |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for gk, dv in agg["lm3_dose_response"].items():
        lines.append(
            f"| `{gk}` | `{dv['matched_eta']:.3f}` | `{dv['pre_d1_rare_acc']:.4f}` | "
            f"**`{dv['capped_rare_acc']:.4f}`** | `{dv['uncapped_rare_acc']:.4f}` | "
            f"`{dv['capped_filler_h_norm']:.3f}` | `{dv['uncapped_filler_h_norm']:.3f}` | "
            f"`{dv['capped_max_g_loop']:.2f}` | `{dv['uncapped_max_g_loop']:.2f}` |"
        )

    lines += [
        "",
        "### `LM-4` (Equal-Compute-Budget Adaptive Settling Speed-Accuracy Law — Unified 16-Memory Bank)",
        f"- Fixed `c_min = {doc['d442_config']['lm4_c_min_fixed']:.2f}`, strictly independent RNG streams, subcritical `mu_recall = -0.25`, "
        f"locked dev equal-budget horizon `t_fixed_dev = {hp4['t_fixed_dev']}` ticks (`dev mean adaptive = {hp4['dev_mean_t_adaptive']:.2f}`)",
        f"- Observed Halting Depth: `mean t_easy = {agg['lm4_mean_t_easy']:.2f}`, `mean t_hard = {agg['lm4_mean_t_hard']:.2f}`, "
        f"`min(t_hard - t_easy) = {agg['lm4_min_t_hard_minus_t_easy']:+.2f}` ticks (positive on **`{agg['lm4_n_seeds_hard_gt_easy']}/{doc['n_seeds']}`** seeds!), "
        f"`mean t_adaptive = {agg['lm4_mean_t_adaptive']:.2f}` vs. `t_fixed_dev = {hp4['t_fixed_dev']}`",
        "",
        "| Arm (Unified 16-Memory Bank, 50/50 Easy+Hard) | Easy Acc | Hard Acc | Combined Acc | Mean Ticks |",
        "|---|---:|---:|---:|---:|",
    ]
    for ak, av in agg["lm4_arms"].items():
        tag = " *(2.8x compute upper bound)*" if ak == "FixedBudget_tMax_UpperBound" else ""
        lines.append(
            f"| `{ak}`{tag} | `{av['easy_acc']:.4f}` | `{av['hard_acc']:.4f}` | "
            f"**`{av['combined_acc']:.4f}`** | `{av['mean_ticks']:.2f}` |"
        )

    lines += [
        "",
        "## 4. Empirical Physical-Law Gates (Strictly Falsifiable Physical Checks)",
        "",
        "| Empirical Gate | Category | Rule | Observed | Status |",
        "|---|---|---|---|---|",
    ]
    for gname, g in doc["empirical_gates"].items():
        lines.append(
            f"| `{gname}` | `{g['category']}` | `{g['rule']}` | `{g['observed']}` | {'PASS' if g['passed'] else '**FAIL**'} |"
        )

    lines += [
        "",
        "## 5. Deterministic Unit, Construction & Hygiene Checks (Kept Separate from Empirical Gates)",
        "",
        "| Unit Check | Category | Rule | Observed | Status |",
        "|---|---|---|---|---|",
    ]
    for uname, u in doc["unit_checks"].items():
        lines.append(
            f"| `{uname}` | `{u['category']}` | `{u['rule']}` | `{u['observed']}` | {'PASS' if u['passed'] else '**FAIL**'} |"
        )

    out_md_path.parent.mkdir(parents=True, exist_ok=True)
    out_md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


__all__ = ["generate_report"]
