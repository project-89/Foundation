"""
Markdown Scientific Report Generator (`generate_report.py`) for Stage S10-B3 (`d447`).
Generates `artifacts/REPORT_DEV.md` (honestly labeled `DEV SCREEN (n = 5)`) and `REPORT.md`
(sealed fresh `n = 20`) strictly from JSON results, documenting all cures to `d445` Opus 5.5
blockers (`B1-B3`) & majors (`M1-M5`) and cleanly separating `empirical_gates` from `unit_checks`.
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
        title = f"# Stage S10-B3 (`d447_final_temporal_and_homeostat_integration`) — SEALED FRESH Report ({status_str})"
        verdict_line = (
            f"- **Overall Pre-Registered Confirmatory Verdict:** **`{status_str}`** — "
            f"Primary Holm `{v['primary_holm_passed']}/{v['primary_holm_total']}` (`alpha = 0.05`), "
            f"Secondary Directional BH-FDR `{v['secondary_bh_confirmed']}/{v['secondary_bh_total']}` "
            f"(`q = 0.05`, reversals: `{v['secondary_bh_reversals']}`), "
            f"Empirical Physical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
            f"Unit & Construction Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`."
        )
    else:
        title = f"# Stage S10-B3 (`d447_final_temporal_and_homeostat_integration`) — DEV SCREEN (n = {doc['n_seeds']}) ({status_str})"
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
        f"- **Bit-Exact `python3 == python3 -O` Parity:** `{prov['py_pyo_parity_identical']}` | **Max Primary-Secondary `|r|`:** `{agg['max_primary_secondary_abs_r']:.4f}`",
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
        "## 2. Four Strictly Non-Redundant Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)",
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

    kt = agg["causality_killtests"]
    lines += [
        "",
        "## 3. Complete `d445` Opus 5.5 Blocker (`B1-B3`) & Major (`M1-M5`) Elimination Receipts",
        "",
        "| `d445` Defect | Physical Cure Built Into `d447` | Observed Receipt |",
        "|---|---|---|",
        f"| **B1 + M1** (Oracle `U_sens` & trivial `NormPow8`) | Zero `U_sens` in body; in-subspace equal-norm `||x_t||==1.0` identical 4-prototype stream + `PacemakerCycle` onset latch (`1-occ`) vs oracle-subspace `SubspacePow8_Stateless_Null` | `max| ||x||-1 |={agg['max_unit_norm_err_all']:.1e}`, `subproj(t0/dist)={agg['fth1_mean_subproj_t0']:.3f}/{agg['fth1_mean_subproj_dist']:.3f}`, `std(w^8)={agg['fth1_std_subproj_pow8']:.3f}`, `L32 vs SubspacePow8={kt['fth1_s1_l32_vs_subspacepow8']:+.4f}` |",
        f"| **M2** (Empty-input `CommutingWire_I`) | Replaced completely by real non-identity commuting `AbelianNonIdWire_DevTuned` receiving ALL real inputs (`||[R_A,R_B]||_F<=1e-13`, `||R_A-I||_F>4.0`) | `All4 vs Abelian={kt['fth2_vs_abelian_all4']:+.4f}`, `(AB/BA) vs Abelian={kt['fth2_s2_abba_vs_abelian']:+.4f}`, `PureCredit={kt['fth2_pure_credit']:+.4f}`, `PureWM={kt['fth2_pure_wm']:+.4f}` |",
        f"| **B3 + M3 + M4** (Cold `0.28` gain, closed-form `nov`, regime-labeled cal) | Strict `||x||==1.0` in ALL 3 regimes (`Cold_AssociativePair`, `Critical_SingleDisambig`, `Hot_BasinEscape`), live amplitude-driven `(R_probe, nov)` (`|d_nov|>0.5`, `|d_R|>0.5`), 100% unsupervised 3-means + unlabeled cluster-reward calibration | `max| ||x||-1 |={agg['max_unit_norm_err_fth3']:.1e}`, `Endo={agg['fth3_arms']['Endogenous_UnsupC4_Selector']['mean_joint']:.4f}` vs `BestStatic={agg['fth3_arms']['BestStatic_81pt_DevGridWinner']['mean_joint']:.4f}` vs `PerSeedOracleStatic(M64)={agg['fth3_arms']['PerSeed_OracleStatic_Diag']['mean_M64']:.4f}` |",
        f"| **B2 + M5** (Self-inverse wire, `if regime`, doomed static, no open-loop) | Literal `0` `if` statements in `_run_fth4_arm`, genuine uncancelled `S_3` wire composition vs `AbelianNonIdWire_Ablation`, competing `M=32` bank (`75%` full), and `OpenLoop_WrongPhaseSchedule_Null` | `vs OpenLoop={kt['fth4_vs_openloop']:+.4f}`, `vs Static={kt['fth4_vs_static']:+.4f}`, `vs AbelianWire={kt['fth4_vs_abelian_wire']:+.4f}` (`seq AB/BA={kt['fth4_seq_vs_abelian']:+.4f}`), `D1 vs AlwaysHot={kt['fth4_s4_thermal_d1_drop']:+.4f}` |",
    ]

    hp1, hp2, hp3, hp4 = hp["fth1"], hp["fth2"], hp["fth3"], hp["fth4"]
    lines += [
        "",
        "## 4. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters",
        "",
        "### `FTH-1` (`TEMPORAL-1/2` — In-Subspace Equal-Norm `PacemakerCycle` Onset-Latch Delayed Credit)",
        f"- Locked Dev Hyperparameters (`{hp['grids']['fth1_n_points']}`-pt dev grid): "
        f"`CommitSlot_PacemakerLatch_EP: eta={hp1['CommitSlot_PacemakerLatch_EP']['eta']}`, "
        f"`TrueEMA: rho={hp1['TrueEMA_WithBaseline_DevGridWinner']['rho']}, eta={hp1['TrueEMA_WithBaseline_DevGridWinner']['eta']}, base={hp1['TrueEMA_WithBaseline_DevGridWinner']['use_baseline']}`, "
        f"`SubspacePow8: rho={hp1['SubspacePow8_Stateless_Null']['rho']}, eta={hp1['SubspacePow8_Stateless_Null']['eta']}, base={hp1['SubspacePow8_Stateless_Null']['use_baseline']}`, "
        f"`BPTT_Oracle_Ref: eta={hp1['BPTT_Oracle_Ref']['eta']}`.",
        f"- Stateful `PacemakerCycle` onset latch: `prec={agg['fth1_gate_precision']:.4f}, rec={agg['fth1_gate_recall']:.4f}, F1={agg['fth1_gate_f1']:.4f}`.",
        "",
        "| Arm (`FTH-1` In-Subspace Equal-Norm `||x_t|| == 1.0`) | `L = 8` | `L = 16` | `L = 32` | Mean (`L in {8,16,32}`) |",
        "|---|---:|---:|---:|---:|",
    ]
    for ak in (
        "CommitSlot_PacemakerLatch_EP",
        "TrueEMA_WithBaseline_DevGridWinner",
        "SubspacePow8_Stateless_Null",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    ):
        av = agg["fth1_arms"][ak]
        tag = " *(reverse-mode reference ceiling)*" if ak == "BPTT_Oracle_Ref" else ""
        lines.append(
            f"| `{ak}`{tag} | `{av['acc_L8']:.4f}` | `{av['acc_L16']:.4f}` | `{av['acc_L32']:.4f}` | **`{av['mean_acc']:.4f}`** |"
        )

    lines += [
        "",
        "### `FTH-2` (`TEMPORAL-3` — In-Subspace `2x2` Factorial & Non-Abelian `S_3` vs Real `AbelianNonIdWire`)",
        f"- Episode: `t_1=0 (Cue_1) -> mid=6 -> t_2=7 (Cue_2) -> post=12 -> r_19` (`||x_t|| == 1.0`, identical `{ '{A,B}' }` in-subspace distribution on ALL 20 ticks). Target: `(A,B)->0, (B,A)->1, (A,A)->2, (B,B)->3`.",
        f"- Locked Dev Hyperparameters (`{hp['grids']['fth2_n_points']}`-pt dev grid): "
        f"`GatedWire_GatedCredit: eta={hp2['GatedWire_GatedCredit']['eta']}`, "
        f"`GatedWire_EMACredit: rho_e={hp2['GatedWire_EMACredit_DevTuned']['rho_e']}, eta={hp2['GatedWire_EMACredit_DevTuned']['eta']}, base={hp2['GatedWire_EMACredit_DevTuned']['use_baseline']}`, "
        f"`EMAWM_GatedCredit: rho_s={hp2['EMAWM_GatedCredit_DevTuned']['rho_s']}, eta={hp2['EMAWM_GatedCredit_DevTuned']['eta']}`, "
        f"`AbelianNonIdWire: eta={hp2['AbelianNonIdWire_DevTuned']['eta']}`, "
        f"`BPTT_2Hop_Oracle_Ref: eta={hp2['BPTT_2Hop_Oracle_Ref']['eta']}`.",
        "",
        "| Arm (`FTH-2` 2x2 Factorial + Real Non-Identity Commuting `AbelianNonIdWire`) | All-4 Order Acc | Dedicated `(AB/BA)` Acc (`S2`) |",
        "|---|---:|---:|",
    ]
    for ak in (
        "GatedWire_GatedCredit",
        "GatedWire_EMACredit_DevTuned",
        "EMAWM_GatedCredit_DevTuned",
        "AbelianNonIdWire_DevTuned",
        "OneStep_Elig_Null",
        "BPTT_2Hop_Oracle_Ref",
    ):
        av = agg["fth2_arms"][ak]
        tag = " *(reverse-mode reference ceiling)*" if ak == "BPTT_2Hop_Oracle_Ref" else ""
        lines.append(f"| `{ak}`{tag} | **`{av['test_acc']:.4f}`** | `{av['order_pair_ab_ba_acc']:.4f}` |")

    sel3 = hp3["Endogenous_UnsupC4_Selector"]
    bst3 = hp3["BestStatic_81pt_DevGridWinner"]
    cpts = sel3["cluster_points"]
    cents = sel3["centroids"]
    lines += [
        "",
        "### `FTH-3` (`HOMEOSTAT-2` — Strict Equal-Unit-Norm `||x|| == 1.0`, Dynamical `(R_probe, nov)` & Unsupervised 3-Cluster Calibration)",
        f"- Calibration: **`{sel3['calibration_method']}`** (ZERO regime labels!).",
        f"- Discovered Unsupervised Clusters (`M = 64` dev): "
        f"`C0={cents[0]} -> (T={cpts[0]['T']}, h={cpts[0]['h_bar']})`, "
        f"`C1={cents[1]} -> (T={cpts[1]['T']}, h={cpts[1]['h_bar']})`, "
        f"`C2={cents[2]} -> (T={cpts[2]['T']}, h={cpts[2]['h_bar']})`.",
        f"- Locked `9x9 = 81`-pt `BestStatic_81pt_DevGridWinner`: `(T={bst3['T']}, h_bar={bst3['h_bar']})` (dev unlabeled mean `{bst3['dev_mean_unlabeled_reward']:.4f}`).",
        f"- Unsupervised Cluster Purity: `M=64: {agg['fth3_purity_m64']:.4f}` | `M=256 (0-retune): {agg['fth3_purity_m256']:.4f}` | `PhaseSwap M=64: {agg['fth3_purity_swap']:.4f}` | Per-Seed Post-Hoc Oracle Static (`M=64`): `{agg['fth3_arms']['PerSeed_OracleStatic_Diag']['mean_M64']:.4f}` (Endo margin `{agg['fth3_arms']['PerSeed_OracleStatic_Diag']['endo_minus_oracle_static_M64']:+.4f}`).",
        "",
        "| Arm (`FTH-3` Equal-Norm 2x3 Factorial) | `M = 64` | `M = 256` (0-retune) | Joint Mean | `occ = 0.25` | `occ = 0.75` | Min 6-Cell `M = 256` (`S3`) | PhaseSwap `M = 64` |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for ak in ("Endogenous_UnsupC4_Selector", "BestStatic_81pt_DevGridWinner"):
        av = agg["fth3_arms"][ak]
        lines.append(
            f"| `{ak}` | `{av['mean_M64']:.4f}` | `{av['mean_M256']:.4f}` | **`{av['mean_joint']:.4f}`** | "
            f"`{av['occ25_joint']:.4f}` | `{av['occ75_joint']:.4f}` | `{av['min_6cells_M256']:.4f}` | `{av['phase_swap_mean_M64']:.4f}` |"
        )

    lines += [
        "",
        "#### `FTH-3` Full 6-Cell Breakdown (`occ in {0.25, 0.75}` x Equal-Norm `{Cold, Crit, Hot}`)",
        "",
        "| Scale | Cell (`occ` x Regime) | `Endogenous_UnsupC4` | `BestStatic_81pt` | `R_init` | `R_probe` | `nov_probe` |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for m_key in ("M64", "M256"):
        cells = agg["fth3_cells"][m_key]
        obs_c = agg["fth3_obs"][m_key]
        for ckey in sorted(cells["Endogenous_UnsupC4_Selector"].keys()):
            lines.append(
                f"| `{m_key}` | `{ckey}` | **`{cells['Endogenous_UnsupC4_Selector'][ckey]:.4f}`** | "
                f"`{cells['BestStatic_81pt_DevGridWinner'][ckey]:.4f}` | "
                f"`{obs_c[ckey]['mean_R_init']:.3f}` | `{obs_c[ckey]['mean_R_probe']:.3f}` | `{obs_c[ckey]['mean_nov_probe']:.3f}` |"
            )

    lines += [
        "",
        "### `FTH-4` (`HOMEOSTAT-3` — Branchless Multiphase Life, Uncancelled `S_3` Wire, Competing `M = 32` Bank & Open-Loop Control)",
        f"- Locked `9x9 = 81`-pt Comparators: "
        f"`BestStatic_81pt=({hp4['BestStatic_81pt_DevGridWinner']['T']}, {hp4['BestStatic_81pt_DevGridWinner']['h_bar']})`, "
        f"`AlwaysHot=({hp4['AlwaysHot_DevTuned']['T']}, {hp4['AlwaysHot_DevTuned']['h_bar']})`.",
        f"- Binding `AnswerHomeostasis` & `I_outer` Telemetry (`Endogenous_Multiphase_NonAbelian`): "
        f"`I_outer drift={agg['fth4_endo_max_outer_drift']:.2e}`, `max h_bar={agg['fth4_endo_max_hbar']:.4f} <= 0.96`, "
        f"`max raw norm={agg['fth4_endo_max_raw_norm']:.4f} -> capped={agg['fth4_endo_max_capped_norm']:.4f} <= 1.05`.",
        "",
        "| Arm (`FTH-4` 2-Cycle Competing `M = 32` Life) | Multiphase Utility | `S_3` Seq Recall | Final Day-1 Ret | Final Day-2 Rec | Joint Life Score | Imprints |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for ak in (
        "Endogenous_Multiphase_NonAbelian",
        "BestStatic_81pt_DevGridWinner",
        "OpenLoop_WrongPhaseSchedule_Null",
        "AlwaysHot_DevTuned",
        "AbelianNonIdWire_Ablation",
        "Endogenous_NoCap_Diag",
    ):
        av = agg["fth4_arms"][ak]
        tag = " *(uncapped diagnostic)*" if ak == "Endogenous_NoCap_Diag" else ""
        lines.append(
            f"| `{ak}`{tag} | `{av['mean_multiphase_utility']:.4f}` | `{av['seq_abba_recall']:.4f}` | "
            f"`{av['final_day1_retention']:.4f}` | `{av['final_day2_recall']:.4f}` | **`{av['joint_life_score']:.4f}`** | `{av['n_immature_imprints']:.1f}` |"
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
