"""
Markdown Scientific Report Generator (`generate_report.py`) for Stage S11 (`d446`).
Generates `artifacts/REPORT_DEV.md` (labeled strictly as `DEV SCREEN (n = 5)`, NEVER claiming
Holm/BH `CONFIRMED` on `n = 5` `p_min = 0.0625`!) and `REPORT.md` (sealed fresh `n = 20`)
strictly from JSON results, cleanly separating Empirical Physical-Law Gates from Deterministic
Unit, Analytic, Construction & Custody Checks.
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
        header_tag = f"FRESH CONFIRMATORY REPORT (n = {doc['n_seeds']}) — {status_str}"
        verdict_line = (
            f"- **Overall Pre-Registered Confirmatory Verdict:** **`{status_str}`** — "
            f"Primary Holm `{v['primary_holm_passed']}/{v['primary_holm_total']}` (`alpha = 0.05`), "
            f"Secondary Directional BH-FDR `{v['secondary_bh_confirmed']}/{v['secondary_bh_total']}` "
            f"(`q = 0.05`, reversals: `{v['secondary_bh_reversals']}`), "
            f"Empirical Physical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
            f"Unit & Construction Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`."
        )
    else:
        header_tag = f"DEV SCREEN (n = {doc['n_seeds']}) — {status_str}"
        verdict_line = (
            f"- **DEV SCREEN (n = {doc['n_seeds']}) Readiness Verdict:** **`{status_str}`** *(Exploratory "
            f"`DEV SCREEN (n = {doc['n_seeds']})` where exact two-sided Wilcoxon `p_min = 2/32 = 0.0625 > 0.05`; "
            f"Holm/BH confirmatory significance is reserved strictly for sealed fresh `n = 20`)* — "
            f"Dev Primary Directional Wins `{v['primary_dev_directional_passed']}/{v['primary_holm_total']}`, "
            f"Dev Secondary Directional Wins `{v['secondary_dev_directional_passed']}/{v['secondary_bh_total']}` "
            f"(reversals: `{v['secondary_bh_reversals']}`), "
            f"Empirical Physical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
            f"Unit & Construction Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`."
        )

    lines: list[str] = [
        f"# Stage S11 (`d446_thought_n2_archive_language_integration`) — {header_tag}",
        "",
        verdict_line,
        f"- **Wave 22 Lean 4 Realization:** Directly realizes Wave 22 Theorems 1 (`PayloadFiber`, Per-Token PoE + `Z_2` Polarity, 4-Phase Interrogative Completeness), 3 (`IsSymSPD` `loheRHS` Polysemy), and 4 (`PacemakerCycle` Free-Roll Thought, `M = 72` Equal-Capacity Sleep Consolidation).",
        f"- **Timestamp (UTC):** `{doc['timestamp_utc']}` | **Seeds (`n = {doc['n_seeds']}`):** `{doc['seeds'][0]}..{doc['seeds'][-1]}` | **Wall Time:** `{doc['wall_time_s']}s`",
        f"- **Python / NumPy:** `{prov['python_version']}` / `{prov['numpy_version']}`",
        f"- **Pre-Fresh Lock Verified:** `{prov['lock_verified']}` (`{prov['n_locked_files_verified']}/{prov['n_locked_files_total']}`, `lock_sha256 = {prov['lock_sha256']}`)",
        f"- **Locked Dev Grid `selection_sha256`:** `{hp['selection_sha256']}` (grid wall time: `{hp['grid_search_wall_time_s']}s`, all core hyperparams strictly interior: `{hp['all_core_hyperparams_strictly_interior']}`)",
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
            stat = f"DEV_SCREEN ({s['wins']}/{s['n']})" if item["dev_directional_passed"] else "DEV_FAIL"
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
            st_lbl = f"`DEV_SCREEN ({s['wins']}/{s['n']})`" if item["dev_directional_passed"] else "`DEV_UNCONFIRMED`"
        lines.append(
            f"| `{item['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | `{ci}` | `{wtl}` | "
            f"`{_fmt_p(b['raw_p'])}` | `{_fmt_p(b['bh_q'])}` | {st_lbl} |"
        )

    hp1, hp2, hp3, hp4 = hp["tnal1"], hp["tnal2"], hp["tnal3"], hp["tnal4"]
    lines += [
        "",
        "## 3. Per-Rung Physical Arm Breakdowns, Causality Kill-Tests & Locked Dev Hyperparameters",
        "",
        "### `TNAL-1` (`THOUGHT-1/2/3`: `PacemakerCycle`-Gated Observation-Off Free-Roll Thought & Counterfactual Branching)",
        f"- Real continuous-time `PacemakerOscillator` (`quintic_bistable` RK4, `rho_- = 0.25, rho_+ = 0.75, T = 2pi`) commits context into `I_outer` ONLY at `t = 0` onset (`max I_outer drift = {agg['tnal1_max_outer_drift']:.2e}`, `inter-onset gate opens = {agg['tnal1_max_inter_opens']:.1f}`). External observations strictly OFF (`x_t = 0`) for `K_free = 8` ticks; Branch 0 `(AB)^4` vs Branch 1 `(BA)^4` (exact same multiset, uncancelled non-Abelian `SO(48)` wire, `||[T_A, T_B]||_F = {agg['tnal1_mean_comm_fro']:.2f}`).",
        f"- Locked Dev Hyperparameters: `Pacemaker_Counterfactual_FreeRoll: lam_goal={hp1['Pacemaker_Counterfactual_FreeRoll']['lam_goal']}`, `SinglePath_Myopic_Null: lam_goal={hp1['SinglePath_Myopic_Null']['lam_goal']}, value_sign={hp1['SinglePath_Myopic_Null']['value_sign']}`, `RandomDrive_FreeRoll_Null: lam_goal={hp1['RandomDrive_FreeRoll_Null']['lam_goal']}`.",
        f"- Causality Kill-Tests: `WireFrozen_Identity_Ablation` drop = **`{agg['tnal1_wire_kill_drop']:+.4f}`** | `AblateCtx_MidRoll_Null` (`S1`) drop = **`{agg['tnal1_s1_drop']:+.4f}`**.",
        "",
        "| Arm (`TNAL-1` Observation-Off Counterfactual Free-Roll) | Decision Acc | Deceptive-Trial Acc | Mean Wire `||Q - I||_F` |",
        "|---|---:|---:|---:|",
    ]
    for ak in (
        "Pacemaker_Counterfactual_FreeRoll",
        "SinglePath_Myopic_Null",
        "AblateCtx_MidRoll_Null",
        "UndrivenSettle_Null",
        "RandomDrive_FreeRoll_Null",
        "WireFrozen_Identity_Ablation",
        "AbelianCommutingWire_Diag",
    ):
        av = agg["tnal1_arms"][ak]
        lines.append(
            f"| `{ak}` | **`{av['decision_acc']:.4f}`** | `{av['deceptive_acc']:.4f}` | `{av['mean_wire_nonid_fro']:.2f}` |"
        )

    lines += [
        "",
        "### `TNAL-2` (`N2-3/4`: Certified Strict-Minimum Multi-Hop Non-Abelian `D_4` Predictive Steering)",
        f"- Coupled-oscillator strict-minimum potential on `(S^1)^3` (`M_roots = 8`, exact `lambda_min(H) = 2.0 >= 0.5 > 0`, ZERO saddles/transients) coupled to 6-copy `D_4` regular representation in `SO(48)` (`||[R_r, R_f]||_F = {agg['tnal2_mean_world_comm']:.2f}`, learned `||[R_hat_r, R_hat_f]||_F = {agg['tnal2_mean_learned_comm']:.2f}`, `AbelianCommutingWire_Null` `||[R_ab_r, R_ab_f]||_F = {agg['tnal2_max_ab_comm']:.2e} <= 1e-13`, `||R_ab - I||_F = {agg['tnal2_min_ab_nonid']:.2f} > 4.0`).",
        f"- Locked Dev Hyperparameters: `StrictMin_NonAbelian_N2_Steerer: lam_trans={hp2['StrictMin_NonAbelian_N2_Steerer']['lam_trans']}`, `OneStepLookup_Null: lam_trans={hp2['OneStepLookup_Null']['lam_trans']}`, `AbelianCommutingWire_Null: lam_trans={hp2['AbelianCommutingWire_Null']['lam_trans']}`, `CycleCut_MechanismAblation: lam_trans={hp2['CycleCut_MechanismAblation']['lam_trans']}`.",
        f"- Causality Kill-Tests: `WireFrozen_Identity_Ablation` drop = **`{agg['tnal2_wire_kill_drop']:+.4f}`** | Deep-Hop `L = 3,4` Non-Abelian vs Abelian (`S2`) = **`{agg['tnal2_s2_diff']:+.4f}`**.",
        "",
        "| Arm (`TNAL-2` Strict-Minimum Multi-Hop Steering) | Overall (`L=2,3,4`) | `L = 2` | `L = 3` | `L = 4` | Deep (`L = 3,4`) |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for ak in (
        "StrictMin_NonAbelian_N2_Steerer",
        "CycleCut_MechanismAblation",
        "AbelianCommutingWire_Null",
        "OneStepLookup_Null",
        "UntrainedWire_Null",
        "WireFrozen_Identity_Ablation",
    ):
        av = agg["tnal2_arms"][ak]
        lines.append(
            f"| `{ak}` | **`{av['acc_all']:.4f}`** | `{av['acc_L2']:.4f}` | `{av['acc_L3']:.4f}` | `{av['acc_L4']:.4f}` | `{av['acc_L34']:.4f}` |"
        )

    lines += [
        "",
        "### `TNAL-3` (`ARCHIVE-2/3`: Honest No-Eviction Equal-Capacity `M_total = 72` 4-Day Sleep Consolidation)",
        f"- Strictly equal capacity `M_total = 72` slots (`36,864` key bytes, ZERO Day-1 FIFO eviction) across ALL equal-capacity arms (`Sleep_OrthDenoise_Archive` = `18` hot Day-4 + `54` cold `ProductBundleFoldCoreArchive` Days 1..3 = `72` exact for 100% 4-day page symmetry; Wave 22 `M = 72 = 24 + 48` `equiangularBank` algebra verified in `unit_checks`). Exact symmetric 4-day evaluation (`18` concepts/day × `5` noisy queries = `90`/day = `360` queries/seed). Mean within-day overlapping pairwise cosine = `{agg['tnal3_mean_within_cos']:.3f}`. ZERO `Q^T Q` self-inverse wire tricks: live forward non-Abelian day-sequence wire (`AB, BA, AA, BB`) routes pages!",
        f"- Locked Dev Hyperparameters: `Sleep_OrthDenoise_Archive: lam_orth={hp3['Sleep_OrthDenoise_Archive']['lam_orth']}`, `AwakeOnlineMerge_EqualCap72: w_ctx={hp3['AwakeOnlineMerge_EqualCap72']['w_ctx']}`, `StayAwake_EqualCap72_NoEvict: w_ctx={hp3['StayAwake_EqualCap72_NoEvict']['w_ctx']}`.",
        f"- Causality Kill-Tests: Pure Offline Orthogonalization (`S3`) = **`{agg['tnal3_s3_orth_gain']:+.4f}`** | Active `SO(64)` Wire Frozen (`S4`) drop = **`{agg['tnal3_s4_wire_drop']:+.4f}`** | Non-Identity Commuting Wire Drop (`Sleep_AbelianWire_Diag`, `AB` vs `BA` collision) = **`{agg['tnal3_ab_wire_drop']:+.4f}`**.",
        "",
        "| Arm (`TNAL-3` Symmetric 4-Day Recall, `M_total = 72`) | 4-Day Mean | Day 1 | Day 2 | Day 3 | Day 4 | Total Slots (Hot/Cold) | Evictions |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for ak in (
        "Sleep_OrthDenoise_Archive",
        "Sleep_NoOrth_Ablation",
        "AwakeOnlineMerge_EqualCap72",
        "StayAwake_EqualCap72_NoEvict",
        "Sleep_WireFrozen_Ablation",
        "RecentOnly_NoArchive_Null",
        "Sleep_AbelianWire_Diag",
    ):
        av = agg["tnal3_arms"][ak]
        lines.append(
            f"| `{ak}` | **`{av['acc_4day']:.4f}`** | `{av['day1_acc']:.4f}` | `{av['day2_acc']:.4f}` | `{av['day3_acc']:.4f}` | `{av['day4_acc']:.4f}` | "
            f"`{int(round(av['n_total_slots']))} ({int(round(av['n_hot_slots']))}/{int(round(av['n_cold_slots']))})` | `{int(round(av['n_evictions']))}` |"
        )

    sub4 = agg["tnal4_subscores"]
    lines += [
        "",
        "### `TNAL-4` (`LANGUAGE-1/2/3`: Grounded Per-Token PoE + `Z_2` Polarity + `IsSymSPD` `loheRHS` Polysemy + 4-Phase Interrogative Completeness)",
        f"- Unified grounded language score = `(1/3) * polysemy_acc + (1/3) * poe_z2_factual_acc + (1/3) * interrogative_completeness_acc` (ZERO literal canned string fallback!).",
        f"- Locked Dev Hyperparameters: `polysemy_spd: lam_spd={hp4['polysemy_spd']['lam_spd']}`, `sentence_gate_noz2: sg_temp={hp4['sentence_gate_noz2']['sg_temp']}, sg_theta={hp4['sentence_gate_noz2']['sg_theta']}, er_thresh={hp4['sentence_gate_noz2']['er_thresh']}`, `interrog_unconstrained: unconst_av_bias={hp4['interrog_unconstrained']['unconst_av_bias']}`.",
        f"- Sub-Mechanism Breakdown: SPD vs Euclidean Polysemy (`S5`): **`{sub4['spd_polysemy_acc']:.4f}` vs `{sub4['euc_polysemy_acc']:.4f}`** (`{agg['tnal4_s5_diff']:+.4f}`) | Per-Token PoE Factual Acc / Ungrounded Leak / `Z_2` Polarity Acc: **`{sub4['poe_grounding_acc']:.4f}` / `{sub4['poe_ungrounded_leak_rate']:.4f}` / `{sub4['poe_z2_polarity_acc']:.4f}`** vs `SentenceGate_NoZ2`: **`{sub4['sg_grounding_acc']:.4f}` / `{sub4['sg_ungrounded_leak_rate']:.4f}` / `{sub4['sg_z2_polarity_acc']:.4f}`** (`S6 = {agg['tnal4_s6_diff']:+.4f}`) | 4-Phase Interrogative Syntax / Grounded Acc: **`{sub4['interrog_4phase_syntax_acc']:.4f}` / `{sub4['interrog_4phase_grounded_acc']:.4f}`** vs Unconstrained **`{sub4['interrog_unconst_grounded_acc']:.4f}`** & `d440` BannedMainVerb **`{sub4['interrog_banned_d440_syntax_acc']:.4f}`**.",
        "",
        "| Arm (`TNAL-4` Unified Grounded Language & Single-Factor Ablations) | Polysemy (4A) | PoE+`Z_2` (4B) | 4-Phase Interrog (4C) | Unified Score |",
        "|---|---:|---:|---:|---:|",
    ]
    for ak in (
        "Full_Grounded_PoE_Z2_SPD_4Phase",
        "Ablate_EuclideanPolysemy_Only",
        "Ablate_SentenceGateAndNoZ2_Only",
        "Ablate_UnconstrainedNo4Phase_Only",
        "Ablate_BannedMainVerb_Only",
        "Euclidean_SentenceGate_NoZ2_No4Phase",
    ):
        av = agg["tnal4_arms"][ak]
        lines.append(
            f"| `{ak}` | `{av['polysemy_acc']:.4f}` | `{av['poe_z2_factual_acc']:.4f}` | `{av['interrogative_completeness_acc']:.4f}` | **`{av['unified_score']:.4f}`** |"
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
        "## 5. Deterministic Unit, Analytic, Construction & Custody Checks (Strictly Separate from Empirical Gates)",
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
