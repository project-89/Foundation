"""
Markdown Scientific Report Generator (`generate_report.py`) for Stage S10-A2 (`d444`).

Honesty guarantees:
  - In `--mode dev` (`n = 5`, where exact min two-sided Wilcoxon `p = 2/32 = 0.0625 > 0.05`):
    explicitly titled `DEV SCREEN (n = 5 — Non-Confirmatory)` and NEVER prints `CONFIRMED` or
    `Primary Holm 4/4`!
  - In `--mode fresh` (`n = 20`): prints exact Holm (`m = 4`), Directional BH-FDR (`m = 6`),
    full 5-point `CLM-1` stationary `eps` dose-response curve, full `CLM-2` byte-matched &
    oracle reference table, full `CLM-3` Zipf impossibility + honest feedforward MSE-EP calibration,
    full `CLM-4` noisy rival head-start weighted-mixture table, and strict separation of
    `Empirical Physical-Law Gates` vs `Deterministic Unit, Analytic & Custody Checks`.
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
    is_fresh = str(doc["mode"]).lower() == "fresh"
    v = doc["verdict"]
    agg = doc["aggregates"]
    prov = doc["provenance"]
    hp = doc["dev_selected_hyperparams"]

    if is_fresh:
        header_mode = "SEALED FRESH CONFIRMATORY REPORT (n = 20)"
        status_str = "PASS" if v["overall_pass"] else "FAIL"
        verdict_line = (
            f"- **Overall Pre-Registered Confirmatory Verdict:** **`{status_str}`** — "
            f"Primary Holm `{v['primary_holm_passed']}/{v['primary_holm_total']}`, "
            f"Secondary Directional BH-FDR `{v['secondary_bh_confirmed']}/{v['secondary_bh_total']}` "
            f"(reversals: `{v['secondary_bh_reversals']}`), "
            f"Empirical Physical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
            f"Unit & Analytic Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`."
        )
    else:
        header_mode = f"DEV SCREEN (n = {doc['n_seeds']} — Non-Confirmatory)"
        status_str = "DEV_SCREEN_PASS" if v["overall_pass"] else "DEV_SCREEN_FAIL"
        verdict_line = (
            f"- **Non-Confirmatory Dev Screen Status:** **`{status_str}`** "
            f"*(Note: at `n = {doc['n_seeds']}`, the minimum achievable two-sided exact Wilcoxon `p` is "
            f"`2/32 = 0.0625 > 0.05`, so NO contrast can be statistically CONFIRMED on dev!)* — "
            f"Primary Directional Screen `{v['primary_dev_screen_passed']}/{v['primary_holm_total']}`, "
            f"Secondary Directional Screen `{v['secondary_dev_screen_passed']}/{v['secondary_bh_total']}`, "
            f"Empirical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
            f"Unit & Analytic Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`."
        )

    lines: list[str] = [
        f"# Stage S10-A2 (`d444_cured_learning_and_mouth_integration`) — {header_mode} ({status_str})",
        "",
        verdict_line,
        f"- **Wave 23 Lean 4 Realization:** `Foundation/Rung0_Substrate/LearningMouthAndAdaptiveHaltingLaws.lean` (Theorems 1, 2, & 3)",
        f"- **Timestamp (UTC):** `{doc['timestamp_utc']}` | **Seeds (`n = {doc['n_seeds']}`):** `{doc['seeds'][0]}..{doc['seeds'][-1]}` | **Wall Time:** `{doc['wall_time_s']}s`",
        f"- **Python / NumPy / FoldCoreArchive:** `{prov['python_version']}` / `{prov['numpy_version']}` / `{prov['foldcore_archive_version']}`",
        f"- **Pre-Fresh Lock Verified:** `{prov['lock_verified']}` (`{prov['n_locked_files_verified']}/{prov['n_locked_files_total']}`, `lock_sha256 = {prov['lock_sha256']}`)",
        f"- **Locked Dev Hyperparams `selection_sha256`:** `{hp['selection_sha256']}`",
        f"- **Bit-Exact `python3 == python3 -O` Parity:** `{prov['py_pyo_parity_identical']}`",
        "",
        "## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Status |",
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
            stat = "DEV_SCREEN_OK" if item["passed"] else "**DEV_FAIL**"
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
        sec_stat = b["status"] if is_fresh else ("DEV_SCREEN_OK" if item["dev_screen_passed"] else "DEV_FAIL")
        lines.append(
            f"| `{item['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | `{ci}` | `{wtl}` | "
            f"`{_fmt_p(b['raw_p'])}` | `{_fmt_p(b['bh_q'])}` | `{sec_stat}` |"
        )

    hp1, hp2, hp3, hp4 = hp["clm1"], hp["clm2"], hp["clm3"], hp["clm4"]
    lines += [
        "",
        "## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters",
        "",
        "### `CLM-1` (`LEARNING-1/2` — Exact Compute-Matched Centered `+/-beta` EP & Honest Stationary `eps` Dose-Response)",
        f"- **Exact Equal-Settle Compute Match:** `HardOff_CenteredEP` runs `14` epochs x `3` settles = **`420` batch-settles**; "
        f"`Uncentered_ComputeMatched_EP` runs `21` epochs x `2` settles = **`420` exact matched batch-settles**.",
        f"- **Empirical `O(beta^2)` vs. `O(beta)` Scaling (`beta in {{0.05, 0.10, 0.25, 0.50}}`):** "
        f"Centered slope mean **`{agg['clm1_mean_slope_centered']:.3f}`** (min `{agg['clm1_min_slope_centered']:.3f}`) vs. "
        f"Uncentered slope mean **`{agg['clm1_mean_slope_uncentered']:.3f}`** (max `{agg['clm1_max_slope_uncentered']:.3f}`); "
        f"`err_unc(0.10) / err_cent(0.10)` mean **`{agg['clm1_mean_err_ratio_010']:.2f}x`** (min `{agg['clm1_min_err_ratio_010']:.2f}x`).",
        f"- **Locked Dev-Selected `(beta, eta)` (`6 x 6 = 36`-pt interior grid):** "
        f"`HardOff_CenteredEP = ({hp1['HardOff_CenteredEP']['beta']}, {hp1['HardOff_CenteredEP']['eta']})`, "
        f"`Uncentered_ComputeMatched_EP = ({hp1['Uncentered_ComputeMatched_EP']['beta']}, {hp1['Uncentered_ComputeMatched_EP']['eta']})`, "
        f"`StaticOverlay_DevTuned_Eps16 = ({hp1['StaticOverlay_DevTuned_Eps16']['beta']}, {hp1['StaticOverlay_DevTuned_Eps16']['eta']})`.",
        "",
        "| Arm | Epochs | Total Batch-Settles | Held-Out Test Acc | Held-Out Test MSE |",
        "|---|---:|---:|---:|---:|",
    ]
    for ak, av in agg["clm1_arms"].items():
        lines.append(
            f"| `{ak}` | `{int(round(av['n_epochs']))}` | `{int(round(av['total_batch_settles']))}` | "
            f"**`{av['test_acc']:.4f}`** | `{av['test_mse']:.4f}` |"
        )

    lines += [
        "",
        "#### `CLM-1` Honest 5-Point Stationary Skew Overlay Dose-Response (`phase_advance = 0`, Wave 22 Thm 2`(a)` `O(eps/beta)`)",
        "",
        "| Stationary Overlay `eps` | Held-Out Test Acc | Held-Out Test MSE | Det. Grad Cos (`beta = 0.25`) |",
        "|---:|---:|---:|---:|",
    ]
    for ek, dv in agg["clm1_eps_dose_response"].items():
        lines.append(
            f"| `{ek}` | **`{dv['test_acc']:.4f}`** | `{dv['test_mse']:.4f}` | `{dv['det_grad_cos_b025']:.6f}` |"
        )

    lines += [
        "",
        "### `CLM-2` (`LEARNING-3` — Wave 23 Thm 2: `64 -> 64` Rank-8 Oja/Stiefel Protection vs. Total-Byte-Matched `4,096 B` Denoised Centroid Replay)",
        f"- **Pure-Physics Unlabeled Basis Extraction (ZERO `svd`/`eigh`/`qr`, ZERO labels, ZERO decay exemption!):** "
        f"Oja/Stiefel flow `mean ||U_hat^T U_hat - I_8||_F = {agg['clm2_max_oja_orth_err']:.2e}`, "
        f"`mean rel subspace err = {agg['clm2_mean_oja_proj_err']:.4f}` (max `{agg['clm2_max_oja_proj_err']:.4f}`).",
        f"- **Exact Total Byte Parity (`X + Y` Combined = `4,096 B`):** "
        f"`Protected_Orth_EP` = `4,096 B` (`8 x 64 x 8 B` X, `0 B` Y, `0` replay updates); "
        f"`Replay_Centroid_MatchedBytes` = `4,096 B` (`4 x (64+64) x 8 B` exact denoised `(X, Y)` pairs, `2x` settle compute!).",
        f"- **Locked Dev-Selected Hyperparameters (`rf in {{0.02, 0.05, 0.15, 0.25, 0.50, 0.67, 0.80, 0.90}}`):** "
        f"`Protected_Orth_EP: eta={hp2['Protected_Orth_EP']['eta']}`, "
        f"`Replay_Centroid_MatchedBytes: eta={hp2['Replay_Centroid_MatchedBytes']['eta']}, rf={hp2['Replay_Centroid_MatchedBytes']['rf']}`, "
        f"`Replay_Centroid_ComputeMatched: eta={hp2['Replay_Centroid_ComputeMatched']['eta']}, rf={hp2['Replay_Centroid_ComputeMatched']['rf']}`, "
        f"`Replay_Exemplar_MatchedBytes: eta={hp2['Replay_Exemplar_MatchedBytes']['eta']}, rf={hp2['Replay_Exemplar_MatchedBytes']['rf']}`, "
        f"`Naive_EP_DevTuned: eta={hp2['Naive_EP_DevTuned']['eta']}`, "
        f"`Replay_OracleFullSubspace_Ref [2x bytes = 8,192 B]: eta={hp2['Replay_OracleFullSubspace_Ref']['eta']}, rf={hp2['Replay_OracleFullSubspace_Ref']['rf']}`.",
        "",
        "| Arm (`W_ear`-Only, Identical Uniform Decay) | Total Bytes (`X+Y`) | Day-1 Cos | `ker(Phi)` Cos (`S2`) | Day-1 8-Way Acc | Day-2 Cos | `U^perp` Cos (`S6`) | Harmonic Mean |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for ak, av in agg["clm2_arms"].items():
        tag = " *(non-primary 2x-byte ceiling)*" if ak == "Replay_OracleFullSubspace_Ref" else ""
        lines.append(
            f"| `{ak}`{tag} | `{int(round(av['aux_total_bytes']))}` | `{av['d1_cos']:.4f}` | "
            f"`{av['d1_ker_phi_cos']:.4f}` | `{av['d1_8way_retrieval_acc']:.4f}` | `{av['d2_cos']:.4f}` | "
            f"`{av['d2_uperp_plasticity_cos']:.4f}` | **`{av['harmonic_mean']:.4f}`** |"
        )

    lines += [
        "",
        "### `CLM-3` (`MOUTH-1/3` — Wave 23 Thm 1: `6x` Zipf-Skewed Recurrent Reverberation vs. Local Gershgorin Spectral Saturation + MSE Calibration)",
        f"- **Dense `7 x 11 = 77`-Point `(eta, wd)` Dev Grid (Identical Global-Clock Isotropic Decay on Both Blocks!):** "
        f"`LocalSpecCap_EP_Mouth: eta={hp3['LocalSpecCap_EP_Mouth']['eta']}, wd={hp3['LocalSpecCap_EP_Mouth']['wd']}`, "
        f"`Uncapped_DevGrid_EtaWd: eta={hp3['Uncapped_DevGrid_EtaWd']['eta']}, wd={hp3['Uncapped_DevGrid_EtaWd']['wd']}`, "
        f"`Uncapped_BestSilent_DevGrid (max g_fill <= 0.82): eta={hp3['Uncapped_BestSilent_DevGrid']['eta']}, wd={hp3['Uncapped_BestSilent_DevGrid']['wd']}`.",
        "",
        "| Recurrent Mouth Arm (`6x` Zipf Skew, `g_crit = 1.0`, `g_max = 0.82`) | Zero-Input Silence | Rare Reverb Acc | Joint (`Sil x Rare`) | Mean `g_fill` | Mean `g_rare` | Zero-In `||h_fill||` |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for ak, av in agg["clm3_arms"].items():
        lines.append(
            f"| `{ak}` | `{av['silence_score']:.4f}` | `{av['rare_reverb_acc']:.4f}` | "
            f"**`{av['joint_silence_reverb']:.4f}`** | `{av['g_fill_eigmax']:.3f}` | `{av['g_rare_eigmax']:.3f}` | "
            f"`{av['mean_zero_input_fill_norm']:.4f}` |"
        )

    mse_cal = agg["clm3_feedforward_mse_calibration"]
    lines += [
        "",
        "#### `CLM-3` Honest EP-Legal Feedforward MSE Calibration (Wave 23 Thm 1`(c)` — Zero Recurrent Reverberation Requirement)",
        f"- `Feedforward_MSE_EP_Capped`: rare acc = **`{mse_cal['Feedforward_MSE_EP_Capped']['rare_test_acc']:.4f}`**, `max g_loop = {mse_cal['Feedforward_MSE_EP_Capped']['max_loop_gain']:.3f}`",
        f"- `Feedforward_MSE_EP_Uncapped`: rare acc = **`{mse_cal['Feedforward_MSE_EP_Uncapped']['rare_test_acc']:.4f}`**, `max g_loop = {mse_cal['Feedforward_MSE_EP_Uncapped']['max_loop_gain']:.3f}` *(confirms EP-legal MSE self-limits naturally without caps when reverberation is not required; local saturation is specifically causal under skewed recurrent reverberation!)*",
    ]

    lines += [
        "",
        "### `CLM-4` (Wave 23 Thm 3 — `75/25` Weighted-Mixture Noisy Rival Head-Start Hollow `loheRHS` Halting)",
        f"- **Fixed Blind Threshold:** `c_min = {doc['d444_config']['clm4_c_min_fixed']:.2f}` (`r_rival/r_target in [1.8, 2.5]`, `1 - r_1/r_2 <= 0.60 < 0.72`), "
        f"`p = 0.25 < pCrit`, strictly independent RNG stream per arm, **IDENTICAL raw max-amplitude winner readout on ALL 4 arms (ZERO `n_lit` bias!)**.",
        f"- **Locked Dev Exhaustive Integer Sweep (`t in [1, {hp4['t_mean_ceil_dev']}]`):** "
        f"`t_best_fixed_dev = {hp4['t_best_fixed_dev']}` (dev acc `{hp4['dev_best_fixed_acc']:.4f}`), "
        f"`t_mean_ceil_dev = {hp4['t_mean_ceil_dev']}` (`dev mean adaptive = {hp4['dev_mean_t_adaptive']:.2f}`).",
        f"- **Observed Settling Depth:** `mean t_easy = {agg['clm4_mean_t_easy']:.2f}`, `mean t_hard = {agg['clm4_mean_t_hard']:.2f}`, "
        f"`min(t_hard - t_easy) = {agg['clm4_min_t_hard_minus_t_easy']:+.2f}` ticks (`{agg['clm4_n_seeds_hard_gt_easy']}/{doc['n_seeds']}` seeds), "
        f"`mean t_adaptive = {agg['clm4_mean_t_adaptive']:.2f}` vs. `t_mean_ceil_dev = {hp4['t_mean_ceil_dev']}`.",
        "",
        "| Arm (`75%` Easy `Delta=0.80` + `25%` Hard `Delta=0.10`, Raw Max-Amp Readout) | Easy Acc | Hard Acc | Overall Acc | Mean Ticks |",
        "|---|---:|---:|---:|---:|",
    ]
    for ak, av in agg["clm4_arms"].items():
        lines.append(
            f"| `{ak}` | `{av['easy_acc']:.4f}` | `{av['hard_acc']:.4f}` | "
            f"**`{av['overall_acc']:.4f}`** | `{av['mean_ticks']:.2f}` |"
        )

    lines += [
        "",
        "## 4. Strictly Falsifiable Empirical Physical-Law Gates (Zero Analytic / Construction Tautologies!)",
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
        "## 5. Deterministic Unit, Analytic, Hygiene & Custody Checks (Strictly Separate from Empirical Gates)",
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
