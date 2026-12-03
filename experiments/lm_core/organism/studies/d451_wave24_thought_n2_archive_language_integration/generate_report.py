"""
Markdown Report Generator (`generate_report.py`) for Stage S11-v2
(`d451_wave24_thought_n2_archive_language_integration`).

Produces `REPORT.md` (fresh `n = 20`) or `artifacts/REPORT_DEV.md` (dev `n = 5`) strictly from
the serialized JSON results file (ZERO `scipy`, ZERO `pickle`, ZERO bare assertions).
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")


def _fmt_p(p: float) -> str:
    return f"{float(p):.2e}" if float(p) < 1e-3 else f"{float(p):.4f}"


def generate_report(results_json_path: Path, report_md_path: Path) -> None:
    doc: dict[str, Any] = json.loads(results_json_path.read_text(encoding="utf-8"))
    mode = str(doc["mode"])
    verdict = doc["verdict"]
    prov = doc["provenance"]
    agg = doc["aggregates"]
    hp = doc["dev_selected_hyperparams"]
    nr = doc["nonredundant_contrast_audit"]

    title_tag = (
        f"SEALED FRESH CONFIRMATORY REPORT (n = {doc['n_seeds']})"
        if mode == "fresh"
        else f"DEV PILOT REPORT (n = {doc['n_seeds']})"
    )
    overall_lbl = "PASS" if verdict["overall_pass"] else "FAIL"

    lines: list[str] = [
        f"# Stage S11-v2 (`d451_wave24_thought_n2_archive_language_integration`) — {title_tag} ({overall_lbl})",
        "",
        f"- **Overall Verdict:** **`{overall_lbl}`** — "
        f"Primary Holm `{verdict['primary_holm_passed']}/{verdict['primary_holm_total']}`, "
        f"Secondary Directional BH-FDR `{verdict['secondary_bh_confirmed']}/{verdict['secondary_bh_total']}` "
        f"(reversals: `{verdict['secondary_bh_reversals']}`), "
        f"Empirical Gates `{verdict['empirical_gates_passed']}/{verdict['empirical_gates_total']}`, "
        f"Unit & Architectural Checks `{verdict['unit_checks_passed']}/{verdict['unit_checks_total']}`.",
        "- **Wave 24 Lean 4 Realization:** `Foundation/Rung0_Substrate/PathHazardThoughtTransitiveConsolidationAndPolarityLaws.lean` "
        "— Theorems 1 `(a, b, c)`, 2 `(a, b)`, and 3 `(a, b)` (all 3 `.rooted` Rung-0 theorems curing every `d446` Dual-Family finding).",
        f"- **Timestamp (UTC):** `{doc['timestamp_utc']}` | **Seeds (`n = {doc['n_seeds']}`):** `{doc['seeds'][0]}..{doc['seeds'][-1]}` | **Wall Time:** `{doc['wall_time_s']}s`",
        f"- **Python / NumPy:** `{prov['python_version']}` / `{prov['numpy_version']}`",
        f"- **Pre-Fresh Lock Verified:** `{prov['lock_verified']}` (`{prov['n_locked_files_verified']}/{prov['n_locked_files_total']}`, `lock_sha256 = {prov['lock_sha256']}`)",
        f"- **Locked Dev Hyperparams `selection_sha256`:** `{prov['selection_sha256']}` (`all_core_strictly_interior = {hp['all_core_hyperparams_strictly_interior']}`)",
        f"- **Bit-Exact `python3 == python3 -O` Parity:** `{prov['py_pyo_parity_identical']}` (`sha256 = {prov['py_pyo_parity_sha256']}`)",
        "",
        "## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Status |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for cname, item in doc["primary_contrasts_holm"].items():
        s = item["summary"]
        h = item["holm"]
        st = "**CONFIRMED**" if item["passed"] else ("DEV_DIR_OK" if (mode == "dev" and item["dev_directional_passed"]) else "FAIL")
        lines.append(
            f"| `{item['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | "
            f"`[{s['student_t_ci95_low']:+.4f}, {s['student_t_ci95_high']:+.4f}]` | "
            f"`{s['wins']}/{s['ties']}/{s['losses']}` | `{_fmt_p(s['exact_wilcoxon_p_exact'])}` | "
            f"`{_fmt_p(h['holm_adj_p'])}` | {st} |"
        )

    lines.extend([
        "",
        "## 2. Four Strictly Non-Redundant Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw `p` | BH `q` | Status |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ])
    for cname, item in doc["secondary_contrasts_bh_fdr"].items():
        s = item["summary"]
        b = item["bh"]
        lines.append(
            f"| `{item['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | "
            f"`[{s['student_t_ci95_low']:+.4f}, {s['student_t_ci95_high']:+.4f}]` | "
            f"`{s['wins']}/{s['ties']}/{s['losses']}` | `{_fmt_p(s['exact_wilcoxon_p_exact'])}` | "
            f"`{_fmt_p(b['bh_q'])}` | `{b['status']}` |"
        )

    lines.extend([
        "",
        f"**Non-Redundancy Correlation Audit:** `duplicates = {nr['n_duplicates']}`, "
        f"`max |r(Primary, Secondary)| = {nr['max_abs_primary_secondary_r']:.4f}` "
        f"(worst pair: `{nr['worst_primary_secondary_pair']}`, threshold `< {nr['r_threshold']:.2f}`).",
        "",
        "## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters",
        "",
        "### `W24-1` (`THOUGHT` #14 — Intermediate-Hazard Path-Integral Rollout & Autonomous Pacemaker)",
        f"- **Locked Dev Params:** `w1_tau_haz_main = {hp['selected']['w1_tau_haz_main']}` "
        f"(strictly interior: `{hp['grid_details']['w1_tau_haz_main']['strictly_interior_peak']}`), "
        f"`w1_tau_haz_myopic = {hp['selected']['w1_tau_haz_myopic']}` "
        f"(strictly interior: `{hp['grid_details']['w1_tau_haz_myopic']['strictly_interior_peak']}`).",
        f"- **Geometry Diagnostics:** `||[R_r, R_f]||_F = {agg['w1_mean_world_comm']:.3f}`, "
        f"`max ||M_0 x_0 - M_1 x_0|| = {agg['w1_max_true_endpoint_diff']:.2e}`, "
        f"`max |<h, x_0/x_4>| = {agg['w1_max_true_k0_k4_haz']:.2e}`, "
        f"`I_outer drift = {agg['w1_max_outer_drift']:.2e}`, "
        f"`Main inter-gate opens = {agg['w1_max_main_inter_opens']:.0f}`.",
        "",
        "| Arm (`D_4 subset SO(32)`, 96 eps/seed, identical multiset & endpoint) | Decision Acc | `k=1` Acc | `k=2,3` Acc | Tie Breaks | Inter-Gate Opens |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for ak, av in agg["w1_arms"].items():
        lines.append(
            f"| `{ak}` | **`{av['decision_acc']:.4f}`** | `{av['acc_k1']:.4f}` | "
            f"`{av['acc_k23']:.4f}` | `{av['tie_breaks_invoked']:.1f}` | `{av['inter_gate_opens']:.1f}` |"
        )

    lines.extend([
        "",
        "### `W24-2` (`N2` #10 — Continuous-Phase `StrictMinPotential` Multi-Hop Steering & Sym+Skew AltProcrustes)",
        f"- **Locked Dev Params:** `w2_relax_dt = {hp['selected']['w2_relax_dt']}` "
        f"(strictly interior: `{hp['grid_details']['w2_relax_dt']['strictly_interior_peak']}`, "
        f"curve: `{hp['grid_details']['w2_relax_dt']['scores']}`).",
        f"- **Commuting Wire Diagnostics:** `AltProcrustes max ||[R_a, R_b]||_F = {agg['w2_max_alt_comm']:.2e}`, "
        f"`tr_align(AltProcrustes) = {agg['w2_mean_alt_tr']:.2f}` vs `tr_align(SkewOnly) = {agg['w2_mean_skew_tr']:.2f}`, "
        f"`PowerPair max ||[R, R^3]||_F = {agg['w2_max_pw_comm']:.2e}`, "
        f"`SymbolicTable16 exact entries = {agg['w2_mean_sym_exact']:.2f}/16`.",
        "",
        "| Arm (`D_4 subset SO(48)`, 64 eps/seed, 4 continuous hops, ZERO state teleportation) | Goal Acc | Mid Acc | Both Acc | Mean Basin Dist | Mid-Hop Escapes |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for ak, av in agg["w2_arms"].items():
        lines.append(
            f"| `{ak}` | **`{av['acc_all']:.4f}`** | `{av['acc_mid']:.4f}` | "
            f"`{av['acc_both']:.4f}` | `{av['mean_final_basin_dist']:.4f}` | `{av['mid_hop_separatrix_escapes']:.1f}` |"
        )

    lines.extend([
        "",
        "### `W24-3` (`ARCHIVE` #12 — Cross-Day Transitive Sleep Consolidation `A->B` + `B->C` => 1-Step `A->C`)",
        f"- **Locked Dev Params:** `w3_eta_sleep = {hp['selected']['w3_eta_sleep']}` "
        f"(strictly interior: `{hp['grid_details']['w3_eta_sleep']['strictly_interior_peak']}`), "
        f"`w3_lam_orth = {hp['selected']['w3_lam_orth']}`, "
        f"`w3_lam_rls = {hp['selected']['w3_lam_rls']}` "
        f"(strictly interior: `{hp['grid_details']['w3_lam_rls']['strictly_interior_peak']}`).",
        f"- **Exact Real `nbytes` Parity:** Shared synaptic matrix `W` = `{agg['w3_synaptic_nbytes']} B` (`48x48 float64`, identical across all 5 arms); "
        f"Day-1 `FoldCoreArchive` geometric payload = `{agg['w3_archive_geom_nbytes']} B`.",
        "",
        "| Arm (`12` triples in `R^48 = V_A (+) V_B (+) V_C`, matched 1-step `W @ q` depth) | Joint `(AB+BC+AC)/3` | Day-1 `A->B` | Day-2 `B->C` | 1-Step `A->C` | Live `nbytes` |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for ak, av in agg["w3_arms"].items():
        lines.append(
            f"| `{ak}` | **`{av['joint_score']:.4f}`** | `{av['acc_ab']:.4f}` | "
            f"`{av['acc_bc']:.4f}` | **`{av['acc_ac_1step']:.4f}`** | `{int(round(av['total_live_nbytes']))}` |"
        )

    lines.extend([
        "",
        "### `W24-4` (`LANGUAGE` #16 — Live Integrated End-to-End Pipeline Powered by `W24-3` `W_sleep`)",
        f"- **Locked Dev Params:** `w4_lam_spd = {hp['selected']['w4_lam_spd']}` "
        f"(strictly interior: `{hp['grid_details']['w4_lam_spd']['strictly_interior_peak']}`), "
        f"`w4_euc_diag_shrink = {hp['selected']['w4_euc_diag_shrink']}`, "
        f"`w4_pol_blind_thresh = {hp['selected']['w4_pol_blind_thresh']}`, "
        f"`w4_sg_nsamp = {hp['selected']['w4_sg_nsamp']}`, "
        f"`w4_sg_temp = {hp['selected']['w4_sg_temp']}` "
        f"(strictly interior: `{hp['grid_details']['w4_sg_temp']['strictly_interior_peak']}`), "
        f"`w4_no4p_bias = {hp['selected']['w4_no4p_bias']}` "
        f"(29-pt `0.05`-step grid, strictly interior: `{hp['grid_details']['w4_no4p_bias']['strictly_interior_peak']}`).",
        f"- **Live Cross-Organ Causal Coupling (`W24-3 W_sleep -> W24-4`):** Swapping live `W_sleep` for `W_awake_orth` drops task success by `{agg['w4_awake_swap_drop']:+.4f}` (`Known Acc -> {agg['w4_arms']['Diagnostic_AwakeMemorySwap']['known_answer_acc']:.4f}`).",
        "",
        "| Arm (`64` shared live eps/seed, evaluated strictly by independent `ExternalWorldOracle`) | Ext-World Success | Known Ans Acc | Missing Q Ext Acc | Missing Syntax Pass | Sense Acc | Polarity Acc |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ])
    for ak, av in agg["w4_arms"].items():
        lines.append(
            f"| `{ak}` | **`{av['ext_world_task_success']:.4f}`** | `{av['known_answer_acc']:.4f}` | "
            f"`{av['missing_question_ext_acc']:.4f}` | `{av['missing_syntax_pass_rate']:.4f}` | "
            f"`{av['sense_acc']:.4f}` | `{av['polarity_acc']:.4f}` |"
        )

    lines.extend([
        "",
        "## 4. Strictly Falsifiable Empirical Gates (Zero Analytic / Constructional Tautologies)",
        "",
        "| Empirical Gate | Category | Rule | Observed | Status |",
        "|---|---|---|---|---|",
    ])
    for gname, gd in doc["empirical_gates"].items():
        lines.append(
            f"| `{gname}` | `{gd['category']}` | `{gd['rule']}` | `{gd['observed']}` | "
            f"{'PASS' if gd['passed'] else '**FAIL**'} |"
        )

    lines.extend([
        "",
        "## 5. Deterministic Unit, Algebraic, Construction, Purity & Custody Checks (Strictly Separate)",
        "",
        "| Unit Check | Category | Rule | Observed | Status |",
        "|---|---|---|---|---|",
    ])
    for uname, ud in doc["unit_checks"].items():
        lines.append(
            f"| `{uname}` | `{ud['category']}` | `{ud['rule']}` | `{ud['observed']}` | "
            f"{'PASS' if ud['passed'] else '**FAIL**'} |"
        )

    lines.extend([
        "",
        "## 6. Honest Scope & Caveats",
        "- **`W24-1` (`THOUGHT`) Scope:** Evaluates 4-step non-Abelian `D_4 subset SO(32)` path-hazard rollouts where both candidate branches share the exact same operator multiset `{r, r, f, f}` and identical endpoint `M_0 == M_1`. Stateless endpoint operators and `k=1` myopic evaluators are mathematically blind to `k=2,3` intermediate barriers; arbitrary non-physical path-oracle feature extractors that inspect the raw operator string directly (bypassing state rollout) are outside the dynamical rollout comparison.",
        "- **`W24-2` (`N2`) Scope:** Evaluates 2+2 = 4-hop continuous-phase steering on `(S^1)^3` coupled to `D_4 subset SO(48)` without discrete state teleportation. `SymbolicTable16_Null` lacks continuous phase relaxation (`StrictMinPotential`), demonstrating the necessity of continuous basin contraction under multi-hop phase drift; a hybrid discrete lookup table augmented with continuous `StrictMinPotential` relaxation is outside this finite-group comparison (the continuous-geometry advantage of `SO(48)` is tested specifically against `AbelianCommutingWire_AltProcrustes` and `CommutingPowerPair_Null` with identical `StrictMinPotential` intact).",
        "- **`W24-3` (`ARCHIVE`) Scope (Two Explicit Disclosures):**",
        "  1. **Matched 1-Step Runtime Latency:** Direct transitive `A -> C` recall is evaluated strictly at single-step `C0` resonance depth (`W @ q_a`). A `2x`-latency multi-hop runtime rollout `W @ (W @ q_a)` could compute `A -> B -> C` online without offline sleep consolidation.",
        "  2. **Strictly Separated Feed-Forward Day Streams:** The causal awake impossibility (`Wave 24 Thm 2(b)`) applies strictly to separated Day-1 `(a -> b)` (`V_A -> V_B`) and Day-2 `(b -> c)` (`V_B -> V_C`) streams (`OnlineRLS_Causal` genuinely carries its full `48x48` inverse covariance `P` across both days). If Day-2 integrative encoding actively writes on a Day-1 backward-recalled state `b + W_1^T b`, or if Day 1 presents co-activated `a + b` input vectors carrying cross-block `P` across days, cross-day coupling can occur awake without offline sleep replay.",
        "- **`W24-4` (`LANGUAGE`) Scope:** Evaluates a closed 24-token grounded micro-language (`4` polysemous homonyms x `2` senses = `8` entities, `2` relations, `8` objects, `2` polarities) wired live to `W24-3`'s consolidated `W_sleep` synaptic matrix and scored strictly by an independent `ExternalWorldOracle`. Open-vocabulary natural-language pragmatics and multi-sentence discourse are outside Stage S11-v2 scope. `SentenceThresholdGate` is compared at up to `64x` sampling compute (`n_samples` swept `[4..64]`, `temp` swept with strict interior peak) against 1-pass per-token PoE; `100%` syntax pass on `MaskedRandomLM_Null` and `0%` missing-question answerability on `Ablate_BannedMainVerb_Only` are algebraic/constructional properties classified strictly under `unit_checks`.",
    ])

    report_md_path.parent.mkdir(parents=True, exist_ok=True)
    report_md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


__all__ = ["generate_report"]
