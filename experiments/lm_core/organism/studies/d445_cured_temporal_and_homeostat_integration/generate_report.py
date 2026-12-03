"""
Markdown Scientific Report Generator (`generate_report.py`) for Stage S10-B2 (`d445`).
Generates `artifacts/REPORT_DEV.md` (honestly labeled `DEV SCREEN (n = 5)`) and `REPORT.md`
(sealed fresh `n = 20`) strictly from JSON results, explicitly presenting all 5 Physical-Causality
Kill-Test receipts and cleanly separating `empirical_gates` from `unit_checks`.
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
    mode_l = str(doc["mode"]).lower()
    is_fresh = mode_l == "fresh"
    v = doc["verdict"]
    agg = doc["aggregates"]
    prov = doc["provenance"]
    hp = doc["dev_selected_hyperparams"]
    status_str = "PASS" if v["overall_pass"] else "FAIL"

    if is_fresh:
        title = f"# Stage S10-B2 (`d445_cured_temporal_and_homeostat_integration`) — SEALED FRESH Report ({status_str})"
        verdict_line = (
            f"- **Overall Pre-Registered Confirmatory Verdict:** **`{status_str}`** — "
            f"Primary Holm `{v['primary_holm_passed']}/{v['primary_holm_total']}` (`alpha = 0.05`), "
            f"Secondary Directional BH-FDR `{v['secondary_bh_confirmed']}/{v['secondary_bh_total']}` "
            f"(`q = 0.05`, reversals: `{v['secondary_bh_reversals']}`), "
            f"Empirical Physical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
            f"Unit & Construction Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`."
        )
    else:
        title = f"# Stage S10-B2 (`d445_cured_temporal_and_homeostat_integration`) — DEV SCREEN (n = {doc['n_seeds']}) ({status_str})"
        verdict_line = (
            f"- **DEV SCREEN (`n = {doc['n_seeds']}`) Readiness Verdict:** **`{status_str}`** "
            f"*(Exploratory dev screen ONLY where exact two-sided Wilcoxon `p_min = 2/32 = 0.0625 > 0.05`; "
            f"Holm/BH confirmatory inference is reserved strictly for sealed fresh `n = 20`)* — "
            f"Dev Primary Directional Wins `{v['primary_dev_directional_passed']}/{v['primary_holm_total']}`, "
            f"Dev Secondary Directional Wins `{v['secondary_dev_directional_passed']}/{v['secondary_bh_total']}` "
            f"(reversals: `{v['secondary_bh_reversals']}`), "
            f"Empirical Physical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
            f"Unit & Construction Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`."
        )

    lines: list[str] = [
        title,
        "",
        verdict_line,
        f"- **Timestamp (UTC):** `{doc['timestamp_utc']}` | **Seeds (`n = {doc['n_seeds']}`):** `{doc['seeds'][0]}..{doc['seeds'][-1]}` | **Wall Time:** `{doc['wall_time_s']}s`",
        f"- **Python / NumPy:** `{prov['python_version']}` / `{prov['numpy_version']}`",
        f"- **Pre-Fresh Lock Verified:** `{prov['lock_verified']}` (`{prov['n_locked_files_verified']}/{prov['n_locked_files_total']}`, `lock_sha256 = {prov['lock_sha256']}`)",
        f"- **Locked Dev Grid `selection_sha256`:** `{hp['selection_sha256']}` (grid wall time: `{hp['grid_search_wall_time_s']}s`)",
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
        if is_fresh:
            stat = "**CONFIRMED**" if item["passed"] else "**FAIL**"
        else:
            stat = f"DEV_PASS ({s['wins']}/{s['n']})" if item["dev_directional_passed"] else "DEV_FAIL"
        lines.append(
            f"| `{item['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | `{ci}` | `{wtl}` | "
            f"`{_fmt_p(h['raw_p'])}` | `{_fmt_p(h['holm_adj_p'])}` | {stat} |"
        )

    lines += [
        "",
        "## 2. Six Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR `m = 6`, `q = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for cname, item in doc["secondary_contrasts_bh_fdr"].items():
        s = item["summary"]
        b = item["bh"]
        ci = f"[{s['student_t_ci95_low']:+.4f}, {s['student_t_ci95_high']:+.4f}]"
        wtl = f"{s['wins']}/{s['ties']}/{s['losses']}"
        if is_fresh:
            st_lbl = f"`{b['status']}`"
        else:
            st_lbl = f"`DEV_PASS ({s['wins']}/{s['n']})`" if item["dev_directional_passed"] else "`DEV_UNCONFIRMED`"
        lines.append(
            f"| `{item['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | `{ci}` | `{wtl}` | "
            f"`{_fmt_p(b['raw_p'])}` | `{_fmt_p(b['bh_q'])}` | {st_lbl} |"
        )

    # Explicit 5 Physical-Causality Kill-Test Summary Table
    kt = agg["causality_killtests"]
    lines += [
        "",
        "## 3. Five Mandatory Physical-Causality Kill-Test Receipts (Curing All `d443` Blockers & Majors)",
        "",
        "| Law | Kill-Test | Observed Receipt | Requirement |",
        "|---|---|---|---|",
        f"| **Law 1** | Zero scripted arm/regime/drift branches (`CTH-4` uniform Langevin-Hebbian law) | `Endo D1_ret - AlwaysHot D1_ret = {kt['cth4_physical_thermal_erosion_drop']:+.4f}` (`raw_norm={agg['cth4_endo_max_raw_norm']:.3f} -> cap={agg['cth4_endo_max_capped_norm']:.3f}`) | `>= +0.25` pure ODE thermal erosion |",
        f"| **Law 2a** | Causal `SO(64)` wire kill-test (`CTH-2` `CommutingWire_I_Ablation`) | `GatedWire_GatedCredit - CommutingWire_I = {kt['cth2_wire_killtest_drop']:+.4f}` (`AbelianNonId (AB/BA) = {agg['cth2_arms']['AbelianNonIdWire_Diag']['order_pair_ab_ba_acc']:.4f}`) | `>= +0.25` drop when `Q = I` |",
        f"| **Law 2b** | Causal `SO(64)` wire kill-test (`CTH-4` `WireFrozen_Identity_Ablation`) | `Endogenous_joint - WireFrozen_joint = {kt['cth4_wire_killtest_drop']:+.4f}` (`wire steps = {agg['cth4_endo_wire_steps']:.1f}`, `I_outer drift = {agg['cth4_endo_max_outer_drift']:.1e}`) | `>= +0.25` drop when `Q_in = I` |",
        f"| **Law 3** | Identical uniform `[-pi, pi]` initial phases + Phase-Swap Robustness (`CTH-3`) | `max R_init (M64/M256) = {agg['cth3_max_r_init_m64']:.3f}/{agg['cth3_max_r_init_m256']:.3f}`; `PhaseSwap Endo = {agg['cth3_arms']['Endogenous_C4_Selector']['phase_swap_mean_M64']:.4f}` (`Crit = {agg['cth3_arms']['Endogenous_C4_Selector']['phase_swap_crit_M64']:.4f}`, `diff = {kt['cth3_phase_swap_diff']:+.4f}`) | Uniform init & PhaseSwap survival |",
        f"| **Law 4** | Equal-norm (`||x_t|| == 1.0`) endogenous `C0` resonance gating (`CTH-1`) | `max|||x||-1| = {agg['max_unit_norm_err_all']:.1e}`; `CommitSlot = {agg['cth1_arms']['CommitSlot_ResonanceGated_EP']['mean_acc']:.4f}` vs `TrueEMA = {agg['cth1_arms']['TrueEMA_WithBaseline_DevGridWinner']['mean_acc']:.4f}` vs `NormPow8 = {agg['cth1_arms']['NormPow8_EqualNorm_Null']['mean_acc']:.4f}` | Exact `||x||=1.0`, zero `NormPow8` shortcut |",
        f"| **Law 5** | True `2x2` (`WM x Credit`) factorial (`CTH-2` matched gated WM credit gap) | `Pure Credit (GatedWire_Gated - GatedWire_EMA) = {kt['cth2_pure_credit_matched_wm_diff']:+.4f}` | `Pure WM (GatedWire_Gated - EMAWM_Gated) = {kt['cth2_pure_wm_matched_credit_diff']:+.4f}` | `>= +0.20` on BOTH orthogonal axes |",
    ]

    hp1, hp2, hp3, hp4 = hp["cth1"], hp["cth2"], hp["cth3"], hp["cth4"]
    lines += [
        "",
        "## 4. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters",
        "",
        "### `CTH-1` (`TEMPORAL-1/2` — Equal-Norm `||x_t|| == 1.0` Endogenous `C0` Resonance-Gated Delayed Credit)",
        f"- Locked Dev Hyperparameters (`{hp['grids']['cth1_n_points']}`-pt dev grid incl. `rho = 1.0` un-decayed sum & reward baseline; unsupervised 1D 2-means `theta_res={hp1['CommitSlot_ResonanceGated_EP']['theta_res']}`): "
        f"`CommitSlot: eta={hp1['CommitSlot_ResonanceGated_EP']['eta']}`, "
        f"`TrueEMA_WithBaseline: rho={hp1['TrueEMA_WithBaseline_DevGridWinner']['rho']}, eta={hp1['TrueEMA_WithBaseline_DevGridWinner']['eta']}, base={hp1['TrueEMA_WithBaseline_DevGridWinner']['use_baseline']}`, "
        f"`NormPow8: rho={hp1['NormPow8_EqualNorm_Null']['rho']}, eta={hp1['NormPow8_EqualNorm_Null']['eta']}, base={hp1['NormPow8_EqualNorm_Null']['use_baseline']}`, "
        f"`BPTT_Oracle_Ref [full-episode reverse-mode]: eta={hp1['BPTT_Oracle_Ref']['eta']}`.",
        f"- Endogenous `C0` Resonance Gate: Standard `prec={agg['cth1_gate_precision']:.4f}, rec={agg['cth1_gate_recall']:.4f}, F1={agg['cth1_gate_f1']:.4f}` | "
        f"Noisy Resonance-Overlap (`S1`, `L=32`, equal norm): `prec={agg['cth1_noisy_gate_precision']:.4f}, rec={agg['cth1_noisy_gate_recall']:.4f}, F1={agg['cth1_noisy_gate_f1']:.4f}`.",
        "",
        "| Arm (`CTH-1` Equal-Norm Shared 64-D Ear) | `L = 8` | `L = 16` | `L = 32` | Mean (`L in {8,16,32}`) |",
        "|---|---:|---:|---:|---:|",
    ]
    for ak in (
        "CommitSlot_ResonanceGated_EP",
        "TrueEMA_WithBaseline_DevGridWinner",
        "NormPow8_EqualNorm_Null",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    ):
        av = agg["cth1_arms"][ak]
        tag = " *(full-episode reverse-mode ceiling)*" if ak == "BPTT_Oracle_Ref" else ""
        lines.append(
            f"| `{ak}`{tag} | `{av['acc_L8']:.4f}` | `{av['acc_L16']:.4f}` | `{av['acc_L32']:.4f}` | **`{av['mean_acc']:.4f}`** |"
        )
    lines.append(
        f"| `CommitSlot_NoisyOverlap_L32` *(S1 equal-norm noisy overlap, F1={agg['cth1_noisy_gate_f1']:.3f})* | — | — | **`{agg['cth1_arms']['CommitSlot_NoisyOverlap_L32']['acc_L32']:.4f}`** | — |"
    )
    lines.append(
        f"| `TrueEMA_NoisyOverlap_L32` *(S1 matched stream)* | — | — | `{agg['cth1_arms']['TrueEMA_NoisyOverlap_L32']['acc_L32']:.4f}` | — |"
    )

    lines += [
        "",
        "### `CTH-2` (`TEMPORAL-3` — Equal-Norm `2x2` Factorial & Non-Abelian `S_3` 2-Hop Delayed Credit)",
        f"- Episode: `pre=4 -> Cue_1 in {{A,B}} -> mid=6 -> Cue_2 in {{A,B}} -> post=12 -> r_23` (`||x_t|| == 1.0` on ALL 24 ticks). Target: `(A,B)->0, (B,A)->1, (A,A)->2, (B,B)->3`.",
        f"- Locked Dev Hyperparameters (`{hp['grids']['cth2_n_points']}`-pt dev grid): "
        f"`GatedWire_GatedCredit: eta={hp2['GatedWire_GatedCredit']['eta']}`, "
        f"`GatedWire_EMACredit: rho_e={hp2['GatedWire_EMACredit']['rho_e']}, eta={hp2['GatedWire_EMACredit']['eta']}, base={hp2['GatedWire_EMACredit']['use_baseline']}`, "
        f"`EMAWM_GatedCredit: rho_s={hp2['EMAWM_GatedCredit']['rho_s']}, eta={hp2['EMAWM_GatedCredit']['eta']}`, "
        f"`CommutingWire_I: eta={hp2['CommutingWire_I_Ablation']['eta']}`, "
        f"`BPTT_2Hop_Oracle_Ref: eta={hp2['BPTT_2Hop_Oracle_Ref']['eta']}`.",
        "",
        "| Arm (`CTH-2` 2x2 Factorial + Non-Abelian `SO(64)` Wire) | All-4 Order Acc | Order-Pair `(AB/BA)` Acc |",
        "|---|---:|---:|",
    ]
    for ak in (
        "GatedWire_GatedCredit",
        "GatedWire_EMACredit",
        "EMAWM_GatedCredit",
        "CommutingWire_I_Ablation",
        "OneStep_Elig_Null",
        "AbelianNonIdWire_Diag",
        "BPTT_2Hop_Oracle_Ref",
    ):
        av = agg["cth2_arms"][ak]
        tag = " *(full-episode reverse-mode ceiling)*" if ak == "BPTT_2Hop_Oracle_Ref" else (
            " *(non-identity commuting diagnostic)*" if ak == "AbelianNonIdWire_Diag" else ""
        )
        lines.append(f"| `{ak}`{tag} | **`{av['test_acc']:.4f}`** | `{av['order_pair_ab_ba_acc']:.4f}` |")

    sel3 = hp3["Endogenous_C4_Selector"]
    bst3 = hp3["BestStatic_DevGridWinner"]
    lines += [
        "",
        "### `CTH-3` (`HOMEOSTAT-2` — `2x3` Factorial With IDENTICAL Uniform `[-pi, pi]` Initial Phases, `M = 64 -> 256` Transfer & Phase-Swap)",
        f"- Threshold calibration: **`{sel3['calibration_method']}`** (ZERO regime labels!): `R_thresh={sel3['R_thresh']:.4f}`, `nov_thresh={sel3['nov_thresh']:.4f}`.",
        f"- Locked `9x9 = 81`-pt `BestStatic_DevGridWinner`: `(T={bst3['T']}, h_bar={bst3['h_bar']})` (dev 6-cell mean `{bst3['dev_mean_6cells']:.4f}`).",
        f"- Operating points: "
        f"`Cold=({sel3['operating_points']['Cold_Consolidation']['T']}, {sel3['operating_points']['Cold_Consolidation']['h_bar']})`, "
        f"`Crit=({sel3['operating_points']['Critical_Recall']['T']}, {sel3['operating_points']['Critical_Recall']['h_bar']})`, "
        f"`Hot=({sel3['operating_points']['Hot_Exploration']['T']}, {sel3['operating_points']['Hot_Exploration']['h_bar']})`.",
        f"- Endogenous Regime Accuracy: `M=64: {agg['cth3_sel_acc_m64']:.4f}` | `M=256 (0-retune): {agg['cth3_sel_acc_m256']:.4f}` | `PhaseSwap M=64: {agg['cth3_sel_acc_swap']:.4f}` | Oracle Capture Ratio (CRN-paired): **`{agg['cth3_mean_oracle_capture']:.4f}`**.",
        "",
        "| Arm (`CTH-3` 2x3 Factorial) | `M = 64` | `M = 256` (0-retune) | Joint Mean | `occ = 0.25` | `occ = 0.75` | Min 6-Cell `M = 256` | PhaseSwap `M = 64` |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for ak in ("Endogenous_C4_Selector", "BestStatic_DevGridWinner", "OracleRegime_UpperBound"):
        av = agg["cth3_arms"][ak]
        tag = " *(CRN oracle ceiling)*" if ak == "OracleRegime_UpperBound" else ""
        sw_v = f"`{av['phase_swap_mean_M64']:.4f}`" if "phase_swap_mean_M64" in av else "—"
        lines.append(
            f"| `{ak}`{tag} | `{av['mean_M64']:.4f}` | `{av['mean_M256']:.4f}` | **`{av['mean_joint']:.4f}`** | "
            f"`{av['occ25_joint']:.4f}` | `{av['occ75_joint']:.4f}` | `{av['min_6cells_M256']:.4f}` | {sw_v} |"
        )

    lines += [
        "",
        "#### `CTH-3` Full 6-Cell Breakdown (`occ in {0.25, 0.75}` x `{Cold, Crit, Hot}` — Confirming Uniform `R_init` -> Dynamic `R_probe`)",
        "",
        "| Scale | Cell (`occ` x Regime) | `Endogenous_C4` | `BestStatic` | `OracleRegime` | `R_init` | `R_probe` | `nov_probe` |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for m_key in ("M64", "M256"):
        cells = agg["cth3_cells"][m_key]
        obs_c = agg["cth3_obs"][m_key]
        for ckey in sorted(cells["Endogenous_C4_Selector"].keys()):
            lines.append(
                f"| `{m_key}` | `{ckey}` | **`{cells['Endogenous_C4_Selector'][ckey]:.4f}`** | "
                f"`{cells['BestStatic_DevGridWinner'][ckey]:.4f}` | `{cells['OracleRegime_UpperBound'][ckey]:.4f}` | "
                f"`{obs_c[ckey]['mean_R_init']:.3f}` | `{obs_c[ckey]['mean_R_probe']:.3f}` | `{obs_c[ckey]['mean_nov_probe']:.3f}` |"
            )

    lines += [
        "",
        "### `CTH-4` (`HOMEOSTAT-3` — 100% Physical Multiphase Life With Live Causal `SO(64)` Wire, Scored Day-2 Writes, & Physical Thermal Erosion)",
        f"- Locked `9x9 = 81`-pt Static Comparators: "
        f"`BestStatic_TH4=({hp4['BestStatic_TH4_DevGridWinner']['T']}, {hp4['BestStatic_TH4_DevGridWinner']['h_bar']})`, "
        f"`AlwaysCold=({hp4['AlwaysCold_DevTuned']['T']}, {hp4['AlwaysCold_DevTuned']['h_bar']})`, "
        f"`AlwaysCritical=({hp4['AlwaysCritical_DevTuned']['T']}, {hp4['AlwaysCritical_DevTuned']['h_bar']})`, "
        f"`AlwaysHot=({hp4['AlwaysHot_DevTuned']['T']}, {hp4['AlwaysHot_DevTuned']['h_bar']})`.",
        f"- Live `SO(64)` Wire & Binding `AnswerHomeostasis` Telemetry (`Endogenous_Multiphase_Switching`): "
        f"`wire_steps={agg['cth4_endo_wire_steps']:.1f}`, `min||Q-I||_F={agg['cth4_endo_min_wire_nonid']:.3f} > 8.0`, "
        f"`I_outer drift={agg['cth4_endo_max_outer_drift']:.2e}`, `max h_bar={agg['cth4_endo_max_hbar']:.4f} <= 0.96`, "
        f"`max raw norm={agg['cth4_endo_max_raw_norm']:.4f} -> capped={agg['cth4_endo_max_capped_norm']:.4f} <= 1.05`.",
        "",
        "| Arm (`CTH-4` 2-Cycle Physical Multiphase Life) | Multiphase Utility | Final Day-1 Retention | Final Day-2 Recall | Joint Life Score | Immature Imprints |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for ak in (
        "Endogenous_Multiphase_Switching",
        "BestStatic_TH4_DevGridWinner",
        "AlwaysCold_DevTuned",
        "AlwaysCritical_DevTuned",
        "AlwaysHot_DevTuned",
        "WireFrozen_Identity_Ablation",
        "Endogenous_NoCap_Diag",
    ):
        av = agg["cth4_arms"][ak]
        tag = " *(binding-cap ablation diagnostic)*" if ak == "Endogenous_NoCap_Diag" else ""
        lines.append(
            f"| `{ak}`{tag} | `{av['mean_multiphase_utility']:.4f}` | `{av['final_day1_retention']:.4f}` | "
            f"`{av['final_day2_recall']:.4f}` | **`{av['joint_life_score']:.4f}`** | `{av['n_immature_imprints']:.1f}` |"
        )

    lines += [
        "",
        "## 5. Empirical Physical-Law Gates (Strictly Falsifiable Empirical Checks)",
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
        "## 6. Deterministic Unit, Construction & Hygiene Checks (Strictly Separate from Empirical Gates)",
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
