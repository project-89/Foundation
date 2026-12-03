"""
Markdown Scientific Report Generator (`generate_report.py`) for Stage S10-B (`d443`).
Generates `artifacts/REPORT_DEV.md` (dev exploratory calibration, never inconsistently claiming
Holm/BH `CONFIRMED` on `n = 5` `p_min = 0.0625`!) and `REPORT.md` (sealed fresh `n = 20`)
strictly from JSON results, with clean separation of Empirical Gates vs. Unit & Construction Checks.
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
    mode = mode_l.upper()
    is_fresh = mode_l == "fresh"
    v = doc["verdict"]
    agg = doc["aggregates"]
    prov = doc["provenance"]
    hp = doc["dev_selected_hyperparams"]
    status_str = "PASS" if v["overall_pass"] else "FAIL"

    if is_fresh:
        verdict_line = (
            f"- **Overall Pre-Registered Confirmatory Verdict:** **`{status_str}`** — "
            f"Primary Holm `{v['primary_holm_passed']}/{v['primary_holm_total']}` (`alpha = 0.05`), "
            f"Secondary Directional BH-FDR `{v['secondary_bh_confirmed']}/{v['secondary_bh_total']}` "
            f"(`q = 0.05`, reversals: `{v['secondary_bh_reversals']}`), "
            f"Empirical Physical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
            f"Unit & Construction Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`."
        )
    else:
        verdict_line = (
            f"- **Dev Calibration Readiness Verdict:** **`{status_str}`** *(Exploratory `n = {doc['n_seeds']}` "
            f"where exact two-sided Wilcoxon `p_min = 2/32 = 0.0625 > 0.05`; Holm/BH confirmatory inference is "
            f"reserved strictly for sealed fresh `n = 20`)* — "
            f"Dev Primary Directional Wins `{v['primary_dev_directional_passed']}/{v['primary_holm_total']}`, "
            f"Dev Secondary Directional Wins `{v['secondary_dev_directional_passed']}/{v['secondary_bh_total']}` "
            f"(reversals: `{v['secondary_bh_reversals']}`), "
            f"Empirical Physical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
            f"Unit & Construction Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`."
        )

    lines: list[str] = [
        f"# Stage S10-B (`d443_temporal_and_homeostat_integration`) — {mode} Report ({status_str})",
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

    hp1, hp2, hp3, hp4 = hp["th1"], hp["th2"], hp["th3"], hp["th4"]
    lines += [
        "",
        "## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters",
        "",
        "### `TH-1` (`TEMPORAL-1/2` — Shared-Ear Endogenous-Gate Commit-Slot Delayed Credit Across Pre- & Post-Distractors)",
        f"- All arms share the exact same `64`-D `W_ear` input map (`pre_dist = 8`, cue + action at `t = 0`, `post_dist = L in {{8, 16, 32}}`, delayed scalar `r_L in {{+1, -1}}` ONLY at `t = L`).",
        f"- Locked Dev Hyperparameters (`60`-pt `(rho, eta)` grid for `TrueEMA_DevGridWinner`): "
        f"`CommitSlot_Elig_EP: eta={hp1['CommitSlot_Elig_EP']['eta']}`, "
        f"`TrueEMA_DevGridWinner: rho={hp1['TrueEMA_DevGridWinner']['rho']}, eta={hp1['TrueEMA_DevGridWinner']['eta']}`, "
        f"`OneStep_Elig_Null: eta={hp1['OneStep_Elig_Null']['eta']}`, "
        f"`NullBroadcast_GlobalScalar: eta={hp1['NullBroadcast_GlobalScalar']['eta']}`, "
        f"`ShuffledOutcome_Null: eta={hp1['ShuffledOutcome_Null']['eta']}`, "
        f"`BPTT_Oracle_Ref [reverse-mode ceiling]: eta={hp1['BPTT_Oracle_Ref']['eta']}`.",
        f"- Endogenous Salience Gate (ZERO oracle `write_gate` flag!): "
        f"Standard stream `prec={agg['th1_gate_precision']:.4f}, rec={agg['th1_gate_recall']:.4f}, F1={agg['th1_gate_f1']:.4f}` | "
        f"Noisy-Gate Stress (`S1`, `L=32`): `prec={agg['th1_noisy_gate_precision']:.4f}, rec={agg['th1_noisy_gate_recall']:.4f}, F1={agg['th1_noisy_gate_f1']:.4f}`.",
        "",
        "| Arm (`TH-1` Shared 64-D Ear) | `L = 8` | `L = 16` | `L = 32` | Mean (`L in {8,16,32}`) |",
        "|---|---:|---:|---:|---:|",
    ]
    for ak in (
        "CommitSlot_Elig_EP",
        "TrueEMA_DevGridWinner",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    ):
        av = agg["th1_arms"][ak]
        tag = " *(non-local reverse-mode ceiling)*" if ak == "BPTT_Oracle_Ref" else ""
        lines.append(
            f"| `{ak}`{tag} | `{av['acc_L8']:.4f}` | `{av['acc_L16']:.4f}` | `{av['acc_L32']:.4f}` | **`{av['mean_acc']:.4f}`** |"
        )
    lines.append(
        f"| `CommitSlot_NoisyGate_L32` *(S1 noisy stream, F1={agg['th1_noisy_gate_f1']:.3f})* | — | — | **`{agg['th1_arms']['CommitSlot_NoisyGate_L32']['acc_L32']:.4f}`** | — |"
    )
    lines.append(
        f"| `TrueEMA_NoisyStream_L32` *(S1 matched noisy stream)* | — | — | `{agg['th1_arms']['TrueEMA_NoisyStream_L32']['acc_L32']:.4f}` | — |"
    )

    lines += [
        "",
        "### `TH-2` (`TEMPORAL-3` — 2-Hop Non-Abelian XOR Compositional Delayed Credit)",
        f"- Episode: `pre_dist=4 -> Cue_1 in {{A,B}} -> mid_dist=8 -> Cue_2 in {{X,Y}} -> post_dist=8 -> r_18`. Exact `0.50` single-cue marginal XOR ceiling.",
        f"- Locked Dev Hyperparameters (`100`-pt 3D `(rho_s, rho_e, eta)` grid for `TrueEMA_2Hop_DevGridWinner`): "
        f"`TwoHop_CommitSlot_Elig: eta={hp2['TwoHop_CommitSlot_Elig']['eta']}`, "
        f"`TrueEMA_2Hop_DevGridWinner: rho_s={hp2['TrueEMA_2Hop_DevGridWinner']['rho_s']}, rho_e={hp2['TrueEMA_2Hop_DevGridWinner']['rho_e']}, eta={hp2['TrueEMA_2Hop_DevGridWinner']['eta']}`, "
        f"`OneStep_Elig_2Hop: eta={hp2['OneStep_Elig_2Hop']['eta']}`, "
        f"`BPTT_2Hop_Oracle_Ref [reverse-mode ceiling]: eta={hp2['BPTT_2Hop_Oracle_Ref']['eta']}`.",
        f"- Endogenous 2-Hop Gates (`TwoHop_CommitSlot_Elig`): `w1_prec={agg['th2_w1_prec']:.4f}, w1_rec={agg['th2_w1_rec']:.4f}, w2_prec={agg['th2_w2_prec']:.4f}, w2_rec={agg['th2_w2_rec']:.4f}`.",
        "",
        "| Arm (`TH-2` 2-Hop XOR Delayed Credit) | Held-Out Test Acc | Margin Over `0.50` Ceiling |",
        "|---|---:|---:|",
    ]
    for ak in (
        "TwoHop_CommitSlot_Elig",
        "TrueEMA_2Hop_DevGridWinner",
        "OneStep_Elig_2Hop",
        "OpenLoop_NoCredit_Null",
        "BPTT_2Hop_Oracle_Ref",
    ):
        av = agg["th2_arms"][ak]
        tag = " *(non-local reverse-mode ceiling)*" if ak == "BPTT_2Hop_Oracle_Ref" else ""
        lines.append(f"| `{ak}`{tag} | **`{av['test_acc']:.4f}`** | `{av['test_acc'] - 0.50:+.4f}` |")

    sel3 = hp3["Endogenous_C4_Selector"]
    bst3 = hp3["BestStatic_DevGridWinner"]
    lines += [
        "",
        "### `TH-3` (`HOMEOSTAT-2` — True `2x3` Factorial Occupancy × Regime Selector & `M = 64 -> 256` Scale Transfer)",
        f"- `select_homeo_point(R, nov)` accepts ONLY `(R, nov)` (ZERO occupancy, ZERO regime argument!). Locked strictly on `DEV_SEEDS` (`M = 64`, `49`-pt `7x7` `(T, h_bar)` grid), applied with ZERO retuning to `M = 256` (`4x` scale transfer)!",
        f"- Locked `BestStatic_DevGridWinner`: `(T={bst3['T']}, h_bar={bst3['h_bar']})` (dev 6-cell mean `{bst3['dev_mean_6cells']:.4f}`).",
        f"- Locked `Endogenous_C4_Selector`: `R_thresh={sel3['R_thresh']:.4f}`, `nov_thresh={sel3['nov_thresh']:.4f}`, "
        f"`Cold=({sel3['operating_points']['Cold_Consolidation']['T']}, {sel3['operating_points']['Cold_Consolidation']['h_bar']})`, "
        f"`Crit=({sel3['operating_points']['Critical_Recall']['T']}, {sel3['operating_points']['Critical_Recall']['h_bar']})`, "
        f"`Hot=({sel3['operating_points']['Hot_Exploration']['T']}, {sel3['operating_points']['Hot_Exploration']['h_bar']})`.",
        f"- Endogenous Regime Classification Accuracy (ZERO occupancy input): `M=64: {agg['th3_sel_acc_m64']:.4f}` | `M=256 (zero retuning): {agg['th3_sel_acc_m256']:.4f}` | Oracle Capture Ratio: **`{agg['th3_mean_oracle_capture']:.4f}`**.",
        "",
        "| Arm (`TH-3` 2x3 Factorial) | `M = 64` | `M = 256` (0-retune) | Joint Mean | `occ = 0.25` | `occ = 0.75` | Min 6-Cell (Joint) |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for ak in ("Endogenous_C4_Selector", "BestStatic_DevGridWinner", "OracleRegime_UpperBound"):
        av = agg["th3_arms"][ak]
        tag = " *(oracle ceiling)*" if ak == "OracleRegime_UpperBound" else ""
        lines.append(
            f"| `{ak}`{tag} | `{av['mean_M64']:.4f}` | `{av['mean_M256']:.4f}` | **`{av['mean_joint']:.4f}`** | "
            f"`{av['occ25_joint']:.4f}` | `{av['occ75_joint']:.4f}` | `{av['min_6cells_joint']:.4f}` |"
        )

    lines += [
        "",
        "#### `TH-3` Full 6-Cell Breakdown (`occ in {0.25, 0.75}` × `{Cold, Crit, Hot}` at `M = 64` and `M = 256`)",
        "",
        "| Scale | Cell (`occ` × Regime) | `Endogenous_C4` | `BestStatic` | `OracleRegime` | Probe `R` | Probe `nov` |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for m_key in ("M64", "M256"):
        cells = agg["th3_cells"][m_key]
        obs_c = agg["th3_obs"][m_key]
        for ckey in sorted(cells["Endogenous_C4_Selector"].keys()):
            lines.append(
                f"| `{m_key}` | `{ckey}` | **`{cells['Endogenous_C4_Selector'][ckey]:.4f}`** | "
                f"`{cells['BestStatic_DevGridWinner'][ckey]:.4f}` | `{cells['OracleRegime_UpperBound'][ckey]:.4f}` | "
                f"`{obs_c[ckey]['mean_R_probe']:.3f}` | `{obs_c[ckey]['mean_nov_probe']:.3f}` |"
            )

    lines += [
        "",
        "### `TH-4` (`HOMEOSTAT-3` — Non-Destructive Multiphase Switching Across `Cold -> Crit -> Hot -> Cold` × 2 With Live `SO(64)` Wire & Live Writes)",
        f"- Locked Dev-Tuned Static Phase Arms: "
        f"`AlwaysCold=({hp4['AlwaysCold_DevTuned']['T']}, {hp4['AlwaysCold_DevTuned']['h_bar']})`, "
        f"`AlwaysCritical=({hp4['AlwaysCritical_DevTuned']['T']}, {hp4['AlwaysCritical_DevTuned']['h_bar']})`, "
        f"`AlwaysHot=({hp4['AlwaysHot_DevTuned']['T']}, {hp4['AlwaysHot_DevTuned']['h_bar']})`.",
        f"- Live `SO(64)` Wire Verification (`Endogenous_Multiphase_Switching`): `steps = {agg['th4_endo_wire_steps']:.1f}`, "
        f"`min ||Q - I||_F = {agg['th4_endo_min_wire_nonid']:.3f} > 8.0`, `max I_outer drift = {agg['th4_endo_max_outer_drift']:.2e}`, "
        f"`live Day-2 writes = {agg['th4_endo_live_writes']:.1f}`, `max h_bar = {agg['th4_endo_max_hbar']:.4f} <= 0.96`, `max col norm = {agg['th4_endo_max_col']:.4f} <= 1.05`.",
        "",
        "| Arm (`TH-4` 2-Cycle Live Multiphase Life) | Multiphase Utility | Final Day-1 Retention | Joint Life Score | Live Day-2 Writes |",
        "|---|---:|---:|---:|---:|",
    ]
    for ak in (
        "Endogenous_Multiphase_Switching",
        "AlwaysCold_DevTuned",
        "AlwaysCritical_DevTuned",
        "AlwaysHot_DevTuned",
        "AbruptReset_NoHomeostat_Null",
    ):
        av = agg["th4_arms"][ak]
        lines.append(
            f"| `{ak}` | `{av['mean_multiphase_utility']:.4f}` | `{av['final_day1_retention']:.4f}` | "
            f"**`{av['joint_life_score']:.4f}`** | `{av['n_live_day2_writes']:.1f}` |"
        )

    lines += [
        "",
        "## 4. Empirical Physical-Law Gates (Strictly Falsifiable Empirical Checks)",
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
        "## 5. Deterministic Unit, Construction & Hygiene Checks (Strictly Separate from Empirical Gates)",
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
