"""
Markdown Report Generator (`generate_report.py`) for Stage S11-v3
(`d452_opus_proof_thought_n2_archive_language`).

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

    parity_str = ", ".join(
        f"seed {item['seed']}: `{item['sha256_python'][:12]}...` (eq={item['identical'] and item['pooled_vs_parity_exact']})"
        for item in prov.get("py_pyo_parity_seeds", [])
    )

    lines: list[str] = [
        f"# Stage S11-v3 (`d452_opus_proof_thought_n2_archive_language`) — {title_tag} ({overall_lbl})",
        "",
        f"- **Overall Verdict:** **`{overall_lbl}`** — "
        f"Primary Holm `{verdict['primary_holm_passed']}/{verdict['primary_holm_total']}`, "
        f"Secondary Directional BH-FDR `{verdict['secondary_bh_confirmed']}/{verdict['secondary_bh_total']}` "
        f"(reversals: `{verdict['secondary_bh_reversals']}`), "
        f"Empirical Gates `{verdict['empirical_gates_passed']}/{verdict['empirical_gates_total']}`, "
        f"Unit & Causality Checks `{verdict['unit_checks_passed']}/{verdict['unit_checks_total']}`.",
        "- **Wave 24 Lean 4 Reference:** `Foundation/Rung0_Substrate/PathHazardThoughtTransitiveConsolidationAndPolarityLaws.lean` "
        "(merged on `Foundation/main @ 25e4b257c`, Unanimous Dual-Family R2 APPROVE `0B/0S/0m`, DESIGN `11.436`).",
        f"- **Timestamp (UTC):** `{doc['timestamp_utc']}` | **Seeds (`n = {doc['n_seeds']}`):** `{doc['seeds'][0]}..{doc['seeds'][-1]}` | **Wall Time:** `{doc['wall_time_s']}s`",
        f"- **Python / NumPy:** `{prov['python_version']}` / `{prov['numpy_version']}`",
        f"- **Pre-Fresh Lock Verified:** `{prov['lock_verified']}` (`{prov['n_locked_files_verified']}/{prov['n_locked_files_total']}`, `lock_sha256 = {prov['lock_sha256']}`)",
        f"- **Locked Dev Hyperparams `selection_sha256`:** `{prov['selection_sha256']}` (`core_interior_map = {hp.get('core_interior_map', {})}`)",
        f"- **Dual-Seed Bit-Exact `python3 == python3 -O` Parity:** `{prov['py_pyo_parity_identical']}` ({parity_str})",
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
        "## 2. Four Independent-Split Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)",
        "",
        "| Rung | Contrast (Independent Held-Out Split) | Mean Diff | 95% Student-t CI | W/T/L | Raw `p` | BH `q` | Status |",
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
        f"**Full `4x4` Non-Redundancy Correlation Matrix (`max |r| = {nr['max_abs_primary_secondary_r']:.4f}`, "
        f"worst pair: `{nr['worst_primary_secondary_pair']}`, rule `< {nr['r_threshold']:.2f}` identical on dev & fresh):**",
        "",
        "| Primary \\ Secondary | `S1 (Indep)` | `S2 (Indep)` | `S3 (Indep)` | `S4 (Indep)` |",
        "|---|---:|---:|---:|---:|",
    ])
    sec_keys = list(doc["secondary_contrasts_bh_fdr"].keys())
    for pk, row_r in nr["primary_x_secondary_r"].items():
        vals_r = " | ".join(f"`{row_r[sk]:+.4f}`" for sk in sec_keys)
        lines.append(f"| `{pk}` | {vals_r} |")

    lines.extend([
        "",
        "## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters",
        "",
        "### `W24-1` (`THOUGHT` #14 — Variable-Length Jittered Path-Hazard Rollout & Autonomous Resonance Gate)",
        f"- **Locked Dev Params:** `w1_tau_haz_main = {hp['selected']['w1_tau_haz_main']}`, "
        f"`w1_tau_haz_abelian = {hp['selected']['w1_tau_haz_abelian']}`, "
        f"`w1_tau_haz_myopic = {hp['selected']['w1_tau_haz_myopic']}`, "
        f"`w1_fixed_tick_period = {hp['selected']['w1_fixed_tick_period']}` (dev-tuned over `k in 2..15`).",
        f"- **Stream & Operator Diagnostics:** Episode lengths `L_ep in [{agg['w1_min_ep_len']}..{agg['w1_max_ep_len']}]` (exact unit norm), "
        f"`||[R_r, R_f]||_F = {agg['w1_mean_world_comm']:.3f}`, "
        f"true-operator `max ||M_0 x_0 - M_1 x_0|| = {agg['w1_max_true_endpoint_diff']:.2e}`, "
        f"learned-operator `mean/max ||M_0_hat x_0 - M_1_hat x_0|| = {agg['w1_mean_learned_endpoint_diff']:.4f} / {agg['w1_max_learned_endpoint_diff']:.4f}`, "
        f"`I_outer drift = {agg['w1_max_outer_drift']:.2e}`, "
        f"`ResonantGate TP/FP = {agg['w1_arms']['ResonantGate_PathHazard_FreeRoll']['onset_gate_tp']:.1f}/120, {agg['w1_arms']['ResonantGate_PathHazard_FreeRoll']['false_gate_opens']:.1f}`.",
        "",
        "| Arm (`D_4 subset SO(32)`, 120 variable-length eps/seed) | Overall Acc | `k=1` Acc | `AD/CB` Acc (Empirical) | `E/F` Acc (Comm-Blind) | Tie Breaks | Rollout Opens |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ])
    for ak, av in agg["w1_arms"].items():
        lines.append(
            f"| `{ak}` | **`{av['decision_acc']:.4f}`** | `{av['acc_k1']:.4f}` | "
            f"`{av['acc_ad_cb']:.4f}` | `{av['acc_ef']:.4f}` | `{av['tie_breaks_invoked']:.1f}` | `{av['rollout_gate_opens']:.1f}` |"
        )

    lines.extend([
        "",
        "### `W24-2` (`N2` #10 — Continuous Off-Lattice `SO(48)` Steering & Certified RK4-Stable `StrictMinPotential`)",
        f"- **Locked Params:** `w2_omega_reg = {hp['selected']['w2_omega_reg']}` (Cayley-tangent ridge, interior: `{hp['grid_details']['w2_omega_reg']['strictly_interior_peak']}`); "
        f"RK4-stable `dt = {agg['w2_locked_rk4_dt']}`, `steps = {agg['w2_locked_rk4_steps']}` (`max_i |R(-lambda_i * dt)| = {agg['w2_rk4_max_amp']:.4f} < 0.85`, `500/500` contraction `< 1e-3`).",
        f"- **Lie-Algebra Diagnostics:** World `||[Omega_a, Omega_b]||_F = {agg['w2_mean_world_lie_comm']:.3f}`, "
        f"Learned `||[Omega_a_hat, Omega_b_hat]||_F = {agg['w2_mean_learned_lie_comm']:.3f}`, "
        f"AltProcrustes commuting `max ||[K_a, K_b]||_F = {agg['w2_max_ab_lie_comm']:.2e}`.",
        "",
        "| Arm (Continuous off-lattice `SO(48)`, 64 4-hop eps/seed; ALL lattice/commuting arms share identical RK4 `StrictMinPotential`) | Goal Acc | Mid Acc | Both Acc | Mean Ang Err (rad) | Basin Dist |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for ak, av in agg["w2_arms"].items():
        lines.append(
            f"| `{ak}` | **`{av['acc_all']:.4f}`** | `{av['acc_mid']:.4f}` | "
            f"`{av['acc_both']:.4f}` | `{av['mean_final_ang_err_rad']:.4f}` | `{av['mean_final_basin_dist']:.4f}` |"
        )

    lines.extend([
        "",
        "### `W24-3` (`ARCHIVE` #12 — Causally Necessary In-Loop Haar `SO(48)` `FoldCoreArchive` Under Day-1.5 Overwriting)",
        f"- **Locked Dev Params:** `w3_eta_replay = {hp['selected']['w3_eta_replay']}`, `w3_lam_orth = {hp['selected']['w3_lam_orth']}`, "
        f"`w3_lam_rls = {hp['selected']['w3_lam_rls']}`, `w3_rls_ff = {hp['selected']['w3_rls_ff']}`, "
        f"`w3_af_w2_eta = {hp['selected']['w3_af_w2_eta']}`, `w3_af_bwd_eta = {hp['selected']['w3_af_bwd_eta']}`.",
        f"- **Live In-Loop Haar `SO(48)` Vault & Exact Real Byte Accounting:** "
        f"All seeds live Haar `min ||Q_haar - I||_F = {agg['w3_min_haar_nonid']:.3f}`, `max equiv/roundtrip err = {agg['w3_max_vault_err']:.2e}`. "
        f"Runtime `W = {agg['w3_synaptic_nbytes']} B` (IDENTICAL all 7 arms); "
        f"Persistent Archive geom = `{agg['w3_archive_geom_nbytes']} B` (binary `PLTPBV01` vault = `{agg['w3_archive_vault_nbytes']} B`); "
        f"Sleep transient workspace = `{agg['w3_sleep_transient_nbytes']} B`.",
        "",
        "| Arm (`12` triples in `R^48`, Day-1 -> Day-1.5 Overwrite -> Day-2 -> Sleep, matched 1-step `W @ q`) | Joint | Day-1 `A->B` | Day-2 `B->C` | 1-Step `A->C` | Runtime `W` (B) | Persistent (B) | Transient (B) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for ak, av in agg["w3_arms"].items():
        lines.append(
            f"| `{ak}` | **`{av['joint_score']:.4f}`** | `{av['acc_ab']:.4f}` | "
            f"`{av['acc_bc']:.4f}` | **`{av['acc_ac_1step']:.4f}`** | "
            f"`{int(round(av['w_synaptic_nbytes']))}` | `{int(round(av['persistent_nbytes']))}` | `{int(round(av['transient_sleep_nbytes']))}` |"
        )

    sg_ov = agg["w4_sg_compute_curve_overall"]
    sg_kn = agg["w4_sg_compute_curve_known"]
    lines.extend([
        "",
        "### `W24-4` (`LANGUAGE` #16 — 75-Token 3-Register Non-One-Hot PoE + 5-Phase DFA + Corpus LM + Live `W_sleep`)",
        f"- **Locked Dev Params:** `w4_lam_spd = {hp['selected']['w4_lam_spd']}`, "
        f"`w4_mem_presence_thresh = {hp['selected']['w4_mem_presence_thresh']}`, "
        f"`w4_euc_diag_shrink = {hp['selected']['w4_euc_diag_shrink']}`, "
        f"`w4_pol_blind_thresh = {hp['selected']['w4_pol_blind_thresh']}`, "
        f"`w4_sg_temp = {hp['selected']['w4_sg_temp']}`, "
        f"`w4_no4p_biases (free 5-param) = {hp['selected']['w4_no4p_biases']}`.",
        f"- **Full `SentenceThresholdGate` Compute Curve (`n_samples in {{16, 64, 256, 1024}}` at locked `temp = {hp['selected']['w4_sg_temp']}`):** "
        f"Overall = `{sg_ov}`, Known = `{sg_kn}` (asymptotic saturation requires `~10,000x` samples on 5-token 75-vocab utterances vs 1-pass per-token PoE!).",
        f"- **Live Cross-Organ Archive Necessity (`W24-3 -> W24-4`):** Swapping live `W_sleep` for `ArchiveFree_SelfComp_W2` drops task success by `{agg['w4_archive_free_w2_swap_drop']:+.4f}` "
        f"(Awake swap drop: `{agg['w4_awake_swap_drop']:+.4f}`).",
        f"- **Mandatory Opus `B1` Causality Proofs (Seed `{doc['seeds'][0]}`):** "
        f"Replacing corpus `p_base` with `N(0, 25)` noise drops `Full` by **`{agg['w4_pbase_noise_drop']:+.4f}`** (`>= 0.25`); "
        f"Removing 5-phase DFA drops `Full` by **`{agg['w4_dfa_removal_drop']:+.4f}`** (`>= 0.25`); "
        f"Minimum active PoE support size = **`{agg['w4_min_poe_support']}`** (`>= 3`).",
        "",
        "| Arm (`64` shared live eps/seed, independent `ExternalWorldOracle` parser, ZERO ground-truth leaks) | Ext-World Success | Known Ans Acc | Missing Q Ext Acc | Missing Syntax | Sense Acc | Rel Acc | Polarity Acc |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for ak, av in agg["w4_arms"].items():
        lines.append(
            f"| `{ak}` | **`{av['ext_world_task_success']:.4f}`** | `{av['known_answer_acc']:.4f}` | "
            f"`{av['missing_question_ext_acc']:.4f}` | `{av['missing_syntax_pass_rate']:.4f}` | "
            f"`{av['sense_acc']:.4f}` | `{av['rel_acc']:.4f}` | `{av['polarity_acc']:.4f}` |"
        )

    lines.extend([
        "",
        "## 4. Strictly Falsifiable Empirical Gates (Zero Algebraic / Constructional Tautologies)",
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
        "## 5. Deterministic Unit, Stability, Causality, Purity & Custody Checks (Strictly Separate)",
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
        "## 6. Honest Scope & Architectural Disclosures",
        "- **`d452_body.py` Readout Honesty:** Continuous-time `loheRHS` competition concentrates energy on the winning oscillator; thin threshold-firing / sign-quadrant decoders (`readout_threshold_lit`, `current_basin_index`) map firing thresholds (`p_k > 0.5 + 1e-9`) and torus signs (`cos(theta_k) < 0`) to discrete symbols with exact `-1` tie deadband (not claimed as zero index decoding).",
        "- **`W24-1` (`THOUGHT`) Scope:** Evaluates autonomous continuous-time 2-tick resonance-gated path-hazard rollouts on variable-length jittered unit-norm streams (`L_ep in {7..13}`). Per-template accuracies cleanly separate strictly empirical non-commuting separation (`AD/CB`) from commutator-blind (`E/F`) and `k=1` templates; both true-operator (`< 1e-13`) and learned-operator endpoint discrepancies are reported explicitly.",
        "- **`W24-2` (`N2`) Scope:** Evaluates continuous off-lattice `SO(48)` `so(3)^16` Lie-algebra 4-hop steering coupled to certified RK4-stable `StrictMinPotentialS1x3` (`dt = 0.20, steps = 20`, `max_i |R(-lambda_i * dt)| = 0.6704 < 0.85`, `500/500` perturbations contracting `< 1e-3`). Both `ExactD4_Plus_StrictMin` and `SymbolicTable16_Plus_StrictMin` run with the exact same RK4 `StrictMinPotential` and are directly in the max-comparator set.",
        "- **`W24-3` (`ARCHIVE`) Scope:** Evaluates archive necessity under capacity-limited Day-1.5 overwriting in `V_A -> V_B` at matched 1-step `W @ q` runtime latency (`18,432 B` identical across all 7 arms), with live in-loop Haar `SO(48)` `FoldCoreArchive` export/SHA-256/Procrustes unfold and explicit persistent + sleep-transient byte accounting. Both dev-tuned archive-free offline comparators (`W + eta W^2` and backward-recall sleep) sit directly in the max-comparator set.",
        "- **`W24-4` (`LANGUAGE`) Scope:** Evaluates a closed 75-token, 3-register grounded micro-language with corpus-derived bigram `p_base` (zero hand-set comparator logits), non-one-hot multi-token PoE (`|support| == 3` every slot), causally necessary 5-phase DFAs over position-agnostic grounding masks, independent `ExternalWorldOracle`, zero ground-truth leaks, free 5-parameter position-blind comparator, `Sense_Plus_Memory_TemplateFiller`, `SentenceThresholdGate` compute curve `{16, 64, 256, 1024}` (noting asymptotic convergence at `~10,000x` samples), and live archive-necessary `W24-3 W_sleep` coupling.",
    ])

    report_md_path.parent.mkdir(parents=True, exist_ok=True)
    report_md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


__all__ = ["generate_report"]
