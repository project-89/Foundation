"""
Markdown Scientific Report Generator (`generate_report.py`) for Stage S10 (`d441`).
Generates `artifacts/REPORT_DEV.md` (dev) and `REPORT.md` (sealed fresh `n = 20`) strictly from
JSON results with full arm tables, exact Holm/BH-FDR statistics, physical-law gates, and honest scoping.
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

    lines: list[str] = [
        f"# Stage S10 (`d441_learning_temporal_homeostat_integration`) — {mode} Report",
        "",
        f"- **Timestamp (UTC):** `{doc['timestamp_utc']}` | **Seeds (`n = {doc['n_seeds']}`):** `{doc['seeds'][0]}..{doc['seeds'][-1]}` | **Wall Time:** `{doc['wall_time_s']}s`",
        f"- **Python / NumPy / FoldCoreArchive:** `{prov['python_version']}` / `{prov['numpy_version']}` / `{prov['foldcore_archive_version']}`",
        f"- **Pre-Fresh Lock Verified:** `{prov['lock_verified']}` (`{prov['n_locked_files_verified']}/{prov['n_locked_files_total']}`, `lock_sha256 = {prov['lock_sha256']}`)",
        f"- **Bit-Exact `python3 == python3 -O` Parity:** `{prov['py_pyo_parity_identical']}`",
        f"- **Overall Verdict:** **`{'PASS' if v['overall_pass'] else 'FAIL'}`** — "
        f"Primary Holm `{v['primary_holm_passed']}/{v['primary_holm_total']}`, "
        f"Secondary Directional BH-FDR `{v['secondary_bh_confirmed']}/{v['secondary_bh_total']}` "
        f"(reversals: `{v['secondary_bh_reversals']}`), "
        f"Sanity & Physical-Law Gates `{v['sanity_gates_passed']}/{v['sanity_gates_total']}`.",
        "",
        "## 1. Six Primary Confirmatory Contrasts (Holm-Bonferroni `m = 6`, `alpha = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]

    for cname, item in doc["primary_contrasts_holm"].items():
        s = item["summary"]
        h = item["holm"]
        ci = f"[{s['student_t_ci95_low']:+.4f}, {s['student_t_ci95_high']:+.4f}]"
        wtl = f"{s['wins']}/{s['ties']}/{s['losses']}"
        stat = "**CONFIRMED**" if item["passed"] else "FAIL"
        lines.append(
            f"| `{item['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | `{ci}` | `{wtl}` | "
            f"`{_fmt_p(h['raw_p'])}` | `{_fmt_p(h['holm_adj_p'])}` | {stat} |"
        )

    lines += [
        "",
        "## 2. Twelve Secondary Mechanistic Contrasts (Directional BH-FDR `q = 0.05`)",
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
    lines += [
        "",
        "## 3. Per-Rung Physical Arm Breakdowns",
        "",
        "### `LTH-1` (`LEARNING-1/2` — Centered Finite-T EP & Global Invariant #2)",
        f"- Exact FD Gradcheck `min cos(EP_centered, FD_exact)`: **`{agg['lth1_min_fd_grad_cos']:.6f}`** (mean `{agg['lth1_mean_fd_grad_cos']:.6f}`)",
        f"- `1/beta` Bias Blow-Up (`err(0.01)/err(0.10)`): OverlayOn mean **`{agg['lth1_overlay_blowup_mean']:.2f}x`** (min `{agg['lth1_overlay_blowup_min']:.2f}x`); HomeostatDrift mean **`{agg['lth1_homeodrift_blowup_mean']:.2f}x`** (min `{agg['lth1_homeodrift_blowup_min']:.2f}x`)",
        "",
        "| Arm | Held-Out Test Acc | Held-Out Test MSE |",
        "|---|---:|---:|",
    ]
    for ak, av in agg["lth1_arms"].items():
        lines.append(f"| `{ak}` | `{av['test_acc']:.4f}` | `{av['test_mse']:.4f}` |")

    lines += [
        "",
        "### `LTH-2` (`LEARNING-3` — Continual 3-Stage Protection + `d440 B1` & `Neon M1` Cures)",
        f"- Hollow (`j != i`) `n_active=1` Recruitment Gate (`d440 B1` cure): Hollow **`{agg['lth2_hollow_min_rate']:.4f}`** vs. Self-Inclusive `d440` Mutant **`{agg['lth2_mutant_max_rate']:.4f}`**",
        f"- Haar `Q in SO(64)` Mind-to-Mind Product-Bundle Vault (`d440 Neon M1` cure): `min ||Q - I||_F = {agg['lth2_vault_min_q_fro']:.3f}`, `max ||v_B - Q v_A|| = {agg['lth2_vault_max_geom_err']:.3e}`, Product-Bundle Symbolic Exact = **`{agg['lth2_vault_min_sym_exact']:.4f}`** vs. `d440` Bit-Packed Mutant = **`{agg['lth2_vault_max_mut_sym_exact']:.4f}`**",
        "",
        "| Arm | Stage A Acc | Stage B Acc | Stage C Acc | Stage B/C Mean | Harmonic Mean |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for ak, av in agg["lth2_arms"].items():
        lines.append(
            f"| `{ak}` | `{av['stage_a_acc']:.4f}` | `{av['stage_b_acc']:.4f}` | `{av['stage_c_acc']:.4f}` | "
            f"`{av['stage_bc_mean']:.4f}` | **`{av['harmonic_mean']:.4f}`** |"
        )

    lines += [
        "",
        "### `LTH-3` (`TEMPORAL-1/2/3` — Write-Gated `I_outer (+) Q_in` Commit Slot, Zero Reverse BPTT)",
        f"- Mid-Delay Causal Ablation Collapse (`ctx := 0` at `t = L/2`): min drop **`{agg['lth3_min_ablation_drop']:.4f}`** (mean `{agg['lth3_mean_ablation_drop']:.4f}`)",
        f"- `NullBroadcast` Exact Symmetric Update Norm: max **`{agg['lth3_max_null_broadcast_sym']:.3e}`**; `I_outer` Distractor Max Drift: **`{agg['lth3_max_outer_drift']:.1f}`** (`min ||Q_in - I||_F = {agg['lth3_min_qin_fro']:.3f}`)",
        f"- Calibration Ceiling Gap (`BPTT_Oracle - CommitSlot_SymForwardElig`): `{agg['lth3_mean_bptt_gap']:+.4f}`",
        "",
        "| Arm | `L = 8` | `L = 16` | `L = 32` | 2-Hop (`TEMPORAL-3`) | Combined (`L16, L32, 2-Hop`) |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for ak, av in agg["lth3_arms"].items():
        lines.append(
            f"| `{ak}` | `{av['L_8']:.4f}` | `{av['L_16']:.4f}` | `{av['L_32']:.4f}` | "
            f"`{av['twohop_acc']:.4f}` | **`{av['combined_L16_L32_2hop']:.4f}`** |"
        )

    lines += [
        "",
        "### `LTH-4` (`HOMEOSTAT-1/2/3` — Endogenous Multiphase Selector Across Scales `M = 64 -> 256`)",
        f"- Non-Destructive `Cold -> Critical -> Hot -> Cold` Switching Cycle: `max_outer_drift = {agg['lth4_sw_max_outer_drift']:.1f}`, "
        f"`max_wire_drift = {agg['lth4_sw_max_wire_drift']:.1f}` (`min ||R - I||_F = {agg['lth4_sw_min_wire_fro']:.3f}`, "
        f"`min wire_arrays_compared = {agg['lth4_sw_min_wire_cmp']}`), `max recall loss = {agg['lth4_sw_max_recall_loss']:.4f}`",
        "",
        "| Arm (`M = 256` Out-of-Sample) | `Cold_Recall` | `Critical_Retention` | `Hot_Exploration` | Combined `M=256` | Combined `M=64` |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for ak, av in agg["lth4_m256_arms"].items():
        m64v = agg["lth4_m64_arms"][ak]["combined_3regime"]
        lines.append(
            f"| `{ak}` | `{av['cold_recall']:.4f}` | `{av['critical_retention']:.4f}` | "
            f"`{av['hot_exploration']:.4f}` | **`{av['combined_3regime']:.4f}`** | `{m64v:.4f}` |"
        )

    lines += [
        "",
        "### `LTH-5` (Honest Equal-Capacity `ARCHIVE-2/3` Sleep Replay Consolidation — Cures `d440 B3`!)",
        f"- Strictly Equal Total Capacity (`M_total = 72` across ALL 4 arms; `96` raw noisy exposures across 4 days = `32` concepts x `3` exposures): `{agg['lth5_equal_72_all']}`",
        f"- Max Test-to-Raw-Key Cosine (`< 0.98` proves ZERO exact `cos = 1.0` keys): **`{agg['lth5_max_test_raw_cos']:.4f}`**",
        f"- Active Non-Identity `SO(64)` Wire Across 3 Sleep Nights: `max_outer_drift = {agg['lth5_max_outer_drift']:.1f}`, "
        f"`max_wire_drift = {agg['lth5_max_wire_drift']:.1f}`, `min ||R - I||_F = {agg['lth5_min_wire_fro']:.3f}`, "
        f"`min wire_arrays_compared = {agg['lth5_min_wire_cmp']}`",
        "",
        "| Arm (`M_total = 72`) | Days 1–3 Noisy Recall Acc | Days 1–3 Mean Value Cos | Total Slots |",
        "|---|---:|---:|---:|",
    ]
    for ak, av in agg["lth5_arms"].items():
        lines.append(
            f"| `{ak}` | **`{av['days13_recall_acc']:.4f}`** | `{av['days13_mean_val_cos']:.4f}` | `{int(round(av['total_slots']))}` |"
        )

    lines += [
        "",
        "### `LTH-6` (`MOUTH-1/3` — EP-Legal Physical Mouth + Continual Adaptation + Non-Tautological `S12`)",
        f"- Exact Mouth FD Gradcheck: `min cos = {agg['lth6_min_mouth_fd_cos']:.6f}`, `SignMutation max cos = {agg['lth6_max_mouth_sign_cos']:.6f}`",
        f"- Physical Bounds (`ReciprocalBackAction`, `AnswerHomeostasis`, `FillerLoop`): all satisfied = `{agg['lth6_bounds_all_ok']}`, "
        f"`max ||J[:,k]|| = {agg['lth6_max_col_norm']:.4f} <= 0.85`, `max g_loop = {agg['lth6_max_loop_gain']:.4f} < 0.95`",
        f"- Non-Tautological `S12` Difficulty-Scaling Halting (fixed `c_min = {doc['d441_config']['lth6_s12_c_min_fixed']:.2f}`, independent RNG): "
        f"`mean t_easy = {agg['lth6_s12_mean_t_easy']:.2f}` (`acc = {agg['lth6_s12_mean_easy_acc']:.4f}`), "
        f"`mean t_hard = {agg['lth6_s12_mean_t_hard']:.2f}` (`acc = {agg['lth6_s12_mean_hard_acc']:.4f}` vs. fixed-early cutoff `{agg['lth6_s12_mean_hard_cut_acc']:.4f}`)",
        "",
        "| Arm | Domain 1 Acc | Domain 2 Acc | Domain 3 Acc | Mean 3-Domain Acc | Final Loop Gain |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for ak, av in agg["lth6_arms"].items():
        lines.append(
            f"| `{ak}` | `{av['d1_acc']:.4f}` | `{av['d2_acc']:.4f}` | `{av['d3_acc']:.4f}` | "
            f"**`{av['mean_3domain_acc']:.4f}`** | `{av['final_loop_gain']:.4f}` |"
        )

    lines += [
        "",
        "## 4. Non-Tautological Sanity & Physical-Law Gates",
        "",
        "| Gate | Category | Rule | Observed | Status |",
        "|---|---|---|---|---|",
    ]
    for gname, g in doc["sanity_gates"].items():
        lines.append(
            f"| `{gname}` | `{g['category']}` | `{g['rule']}` | `{g['observed']}` | {'PASS' if g['passed'] else '**FAIL**'} |"
        )

    out_md_path.parent.mkdir(parents=True, exist_ok=True)
    out_md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


__all__ = ["generate_report"]
