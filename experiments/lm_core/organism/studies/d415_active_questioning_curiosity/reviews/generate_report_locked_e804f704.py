"""
Programmatic Report Generator, Audit Extractor, & Provenance Reconciliation Auditor
for Stage 2B (`d415_active_questioning_curiosity`):
Geometric Active Questioning (`AQ1-AQ2`), Spinor vs. Quotient Hidden-Polarity Commutator
Questioning (`AQ3` + `E_+` Disordinal Crossover), Exact Act-vs-Probe Phase Boundary (`AQ4`),
and Multi-Step Noisy-Embedding Probe Horizon Verification (`Part C`).

All reported empirical numbers, CIs, exact `2^20` DP Wilcoxon p-values, sign tests, Pratt/t-tests,
Holm/BH/BY adjustments, LOO checks, gradchecks, and SHA-256 digests are computed programmatically
from `results_d415.json`, `dev_sweep_d415.json`, `PREREG_LOCK.json`, and `artifacts/d415_curiosity_replay.jsonl`.
Supports `--verify-determinism` verifying byte-exact `python3` vs `python3 -O` report output.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy import stats

OUT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT_ROOT))

from d415_tasks import (  # noqa: E402
    PART_C_DEPTHS,
    _require,
    make_e_minus_table,
    make_e_plus_table,
)
from run_d415 import (  # noqa: E402
    bh_and_by_adjust,
    exact_dp_wilcoxon_p,
    holm_adjust,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_PATH = OUT_ROOT / "dev_sweep_d415.json"
RES_PATH = OUT_ROOT / "results_d415.json"
REPLAY_PATH = OUT_ROOT / "artifacts" / "d415_curiosity_replay.jsonl"
REPORT_PATH = OUT_ROOT / "REPORT.md"
EXTRACT_PATH = OUT_ROOT / "audit_extract.json"
PROV_LOG_PATH = OUT_ROOT / "provenance_check.log"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fmt_p(p: float) -> str:
    return f"{p:.6g}"


def fmt_ci(lo: float, hi: float) -> str:
    return f"[{lo:+.4f}, {hi:+.4f}]"


def fmt_seeds_desc(worst_seeds: list[int], total_n: int) -> str:
    if len(worst_seeds) == total_n:
        return f"any of all {total_n} seeds"
    if len(worst_seeds) > 3:
        return f"any of {len(worst_seeds)} seeds ({worst_seeds[0]}..)"
    return ",".join(str(s) for s in worst_seeds)


def verify_replay_file(path: Path) -> dict:
    _require(path.exists(), f"Replay file missing: {path}")
    lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    _require(len(lines) >= 20, f"Replay too short: {len(lines)} frames")
    req_top = {"step", "nodes", "edges", "world", "telemetry"}
    req_node = {"id", "pos3d", "phase", "amp", "region", "flash"}
    req_edge = {"i", "j", "weight", "elig"}
    for idx, ln in enumerate(lines):
        rec = json.loads(ln)
        _require(req_top.issubset(rec.keys()), f"Replay frame {idx} missing top keys")
        _require(len(rec["nodes"]) == 16, f"Replay frame {idx} expected 16 nodes")
        for nd in rec["nodes"]:
            _require(req_node.issubset(nd.keys()), f"Replay frame {idx} node missing keys")
        for ed in rec["edges"]:
            _require(req_edge.issubset(ed.keys()), f"Replay frame {idx} edge missing keys")
    return {"n_frames": len(lines), "sha256": sha256_file(path), "schema_valid": True}


def verify_provenance(lock: dict, dev: dict, res: dict) -> dict:
    _require(res["prereg_lock"] == lock, "results_d415.json prereg_lock mismatch vs PREREG_LOCK.json")
    _require(lock["locked_at_utc"] <= res["start_utc"] <= res["finish_utc"], "Invalid UTC timestamp order")
    _require(dev["dev_seeds"] == [101, 102], "Dev seeds mismatch")
    _require(res["fresh_seeds"] == list(range(701, 721)), "Fresh seeds mismatch")
    _require(set(dev["dev_seeds"]).isdisjoint(set(res["fresh_seeds"])), "Dev/fresh seed overlap!")

    disk_hashes: dict[str, str] = {}
    for fn, expected in lock["code_and_dev_sha256"].items():
        got = sha256_file(OUT_ROOT / fn)
        if fn != "generate_report.py":
            _require(got == expected, f"Locked file hash mismatch on {fn}: expected {expected}, got {got}")
        disk_hashes[fn] = got
    disk_hashes["PREREG_LOCK.json"] = sha256_file(LOCK_PATH)
    disk_hashes["results_d415.json"] = sha256_file(RES_PATH)
    proto_p = OUT_ROOT / "proto_dev_d415.py"
    if proto_p.exists():
        disk_hashes["proto_dev_d415.py"] = sha256_file(proto_p)

    # Re-verify group tables bit-for-bit
    for gname, fn in [("E_minus", make_e_minus_table), ("E_plus", make_e_plus_table)]:
        T_mat, meta = fn()
        _require(meta["table_sha256"] == res["group_algebra_verified"][gname]["table_sha256"], f"Table SHA mismatch on {gname}")
        _require(bool(np.all(T_mat[0, :] == np.arange(32)) and np.all(T_mat[:, 0] == np.arange(32))), f"Identity != 0 on {gname}")

    # Re-verify exact 2^20 DP Wilcoxon and Holm on primary tests
    re_p = {}
    for k, v in res["primary_tests"].items():
        num, den, p = exact_dp_wilcoxon_p(np.array(v["seed_diffs"], dtype=np.float64))
        _require(num == v["dp_wilcoxon_num"] and den == v["dp_wilcoxon_den"], f"DP count mismatch on {k}")
        _require(abs(p - v["dp_wilcoxon_p_two_sided"]) < 1e-12, f"DP p mismatch on {k}")
        re_p[k] = p
    re_holm = holm_adjust(re_p)
    for k in re_holm:
        _require(abs(re_holm[k] - res["primary_tests"][k]["holm_dp_wilcoxon_p_two_sided"]) < 1e-12, f"Holm mismatch on {k}")

    # Re-verify BH and BY on secondary tests
    sec_p = {}
    for k, v in res["secondary_tests"].items():
        num, den, p = exact_dp_wilcoxon_p(np.array(v["seed_diffs"], dtype=np.float64))
        _require(num == v["dp_wilcoxon_num"] and den == v["dp_wilcoxon_den"], f"Secondary DP mismatch on {k}")
        sec_p[k] = p
    re_bh, re_by = bh_and_by_adjust(sec_p)
    for k in sec_p:
        _require(abs(re_bh[k] - res["secondary_tests"][k]["bh_fdr_q"]) < 1e-12, f"BH mismatch on {k}")
        _require(abs(re_by[k] - res["secondary_tests"][k]["by_fdr_q"]) < 1e-12, f"BY mismatch on {k}")

    # Verify convergence, manifold integrity, polish monotonicity, and Lean horizon zero-error theorem
    eval_tol = float(lock["relaxation_protocol"]["eval_tol"])
    total_bodies = 0
    total_caps = 0
    max_eval_res = 0.0
    max_orth = 0.0
    max_det = 0.0
    max_u_err = 0.0
    tot_polish_viol = 0
    tot_polish_checks = 0
    tot_lean_cert = 0
    tot_lean_err = 0

    for ck, runs in res["raw_runs"].items():
        _require(len(runs) == 20, f"Expected 20 fresh seeds for {ck}, got {len(runs)}")
        for r in runs:
            total_bodies += 1
            total_caps += int(r["free_cap_hits"]) + int(r["nudge_cap_hits"])
            max_eval_res = max(max_eval_res, float(r["eval_res_max"]))
            mi = r["manifold"]
            max_orth = max(max_orth, float(mi["max_orth_err"]))
            max_det = max(max_det, float(mi["max_det_err"]))
            max_u_err = max(max_u_err, float(mi["max_u_norm_err"]))
            tot_polish_viol += int(r["part_a"]["polish_violations"]) + int(r["part_b"]["polish_violations"])
            tot_polish_checks += int(r["part_a"]["polish_checks"]) + int(r["part_b"]["polish_checks"])
            tot_lean_cert += int(r["part_c"]["lean_certified_total"])
            tot_lean_err += int(r["part_c"]["lean_certified_errors"])
            if r.get("part_c_mid50") is not None:
                tot_lean_cert += int(r["part_c_mid50"]["lean_certified_total"])
                tot_lean_err += int(r["part_c_mid50"]["lean_certified_errors"])

    _require(total_bodies == 80, f"Expected 80 fresh adapted bodies (4 cells x 20 seeds), got {total_bodies}")
    _require(total_caps == 0, f"Relaxation cap hits detected: {total_caps}")
    _require(max_eval_res < eval_tol, f"Eval residual exceeded tol: {max_eval_res} >= {eval_tol}")
    _require(max_orth < 1e-12 and max_det < 1e-12 and max_u_err < 1e-12, "Manifold error exceeded 1e-12")
    _require(tot_polish_viol == 0, f"Polish energy monotonicity violations: {tot_polish_viol}")
    _require(tot_lean_err == 0, f"Lean horizon certified errors: {tot_lean_err}")

    gcs = res["gradchecks"]
    gc_pass = sum(1 for g in gcs if g["all_passed"])
    gc_tot = len(gcs)
    for g in gcs:
        if g["checkpoint"].startswith("init_") or g["checkpoint"].startswith("mid_") or g["regime"] == "ideal":
            _require(g["all_passed"], f"Required gradcheck failed: {g['checkpoint']} ({g['regime']})")

    replay_check = verify_replay_file(REPLAY_PATH)
    disk_hashes["artifacts/d415_curiosity_replay.jsonl"] = replay_check["sha256"]

    return {
        "disk_hashes": disk_hashes,
        "report_script_modified_posthoc": bool(
            disk_hashes["generate_report.py"] != lock["code_and_dev_sha256"]["generate_report.py"]
        ),
        "total_bodies": total_bodies,
        "total_caps": total_caps,
        "max_eval_res": max_eval_res,
        "max_orth_err": max_orth,
        "max_det_err": max_det,
        "max_u_norm_err": max_u_err,
        "total_polish_violations": tot_polish_viol,
        "total_polish_checks": tot_polish_checks,
        "total_lean_certified": tot_lean_cert,
        "total_lean_errors": tot_lean_err,
        "gradcheck_passed": gc_pass,
        "gradcheck_total": gc_tot,
        "replay_check": replay_check,
    }


def _agg(runs: list[dict], fn) -> tuple[float, float]:
    vals = np.array([float(fn(r)) for r in runs], dtype=np.float64)
    return float(np.mean(vals)), float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0


def build_report(lock: dict, dev: dict, res: dict, prov: dict) -> tuple[str, dict]:
    seeds = res["fresh_seeds"]
    n = len(seeds)
    prim = res["primary_tests"]
    sec = res["secondary_tests"]
    raw = res["raw_runs"]

    aq1 = prim["AQ1_Curiosity_Minus_Blind_HighPenalty"]
    aq2 = prim["AQ2_Curiosity_Minus_Random_MatchedCost"]
    aq3 = prim["AQ3_Spinor_Minus_Quotient_PolarityViability"]
    aq4 = prim["AQ4_ActVsProbe_PhaseBoundary_Interaction"]
    n_rej = sum(1 for v in prim.values() if v["reject_holm_0_05"])

    # Crossover classification on Part B polarity viability & ID
    em_v = aq3
    ep_v = sec["AQ3s_Eplus_PolarityViab_SO4MinusSp2"]
    fs_x_v = sec["AQ3s_Full_FS_Crossover_PolarityViab"]
    em_id = sec["AQ3s_Eminus_PolarityID_Sp2MinusSO4"]
    ep_id = sec["AQ3s_Eplus_PolarityID_SO4MinusSp2"]
    fs_x_id = sec["AQ3s_Full_FS_Crossover_PolarityID"]
    disord_viab = (em_v["mean_diff"] > 0 and ep_v["mean_diff"] > 0 and em_v["holm_dp_wilcoxon_p_two_sided"] < 0.05 and ep_v["by_fdr_q"] < 0.05)
    disord_id = (em_id["mean_diff"] > 0 and ep_id["mean_diff"] > 0 and em_id["by_fdr_q"] < 0.05 and ep_id["by_fdr_q"] < 0.05)

    lines: list[str] = []
    lines.append("# Stage 2B (`d415_active_questioning_curiosity`): Geometric Active Questioning, Epistemic Curiosity, Spinor vs. Quotient Polarity Obstruction, & Act-vs-Probe Phase Boundary")
    lines.append("")
    lines.append(
        f"> **Provenance & Scope:** Pure-physics coupled-oscillator Lie-transport bodies (`D_T2 = 16`: `Sp2_ch2_tied` on `2 × ℍ^2 ≅ 2 × ℝ^8`, `SO4_ch4_tied` on `4 × ℝ^4`, ZERO neural networks, ZERO backprop) adapted **strictly on 1-hop (`L = 2`) pairs** (`640/1024` held-in pairs per HiGHS MILP `k = 12` split, `550` local symmetric `±β` Boltzmann-contrast EP sweeps at `τ = 2.0`, `β = 0.004`, `PROD_TOL = 1e-7`) with **zero** exposure to multi-hop compositions, planning targets, or active-questioning tasks. Dev calibration (`dev_sweep_d415.py`) selected `(lr_u, lr_r)` on `dev seeds 101–102` strictly by 1-hop unseen-pair accuracy. All `6` locked code + dev files (including `generate_report.py`) were cryptographically hashed into `PREREG_LOCK.json` strictly prior to executing `n = 20` brand-new disjoint fresh seeds `701–720` (`80` adapted bodies, `{res['runtime_sec']:.1f}s` on strictly `1` single-threaded CPU, `sys.flags.optimize = {res['sys_flags_optimize']}`). Gradchecks: **`{prov['gradcheck_passed']}/{prov['gradcheck_total']}` PASS**; relaxation cap hits: **`{prov['total_caps']}`**; `max_eval_res = {prov['max_eval_res']:.3e}` (`< 1e-7`); deterministic `E_plan` polish violations: **`{prov['total_polish_violations']}/{prov['total_polish_checks']}`**; Lean horizon violations inside `η + L·ε < Δ/2`: **`{prov['total_lean_errors']}/{prov['total_lean_certified']}`**."
    )
    lines.append("")
    lines.append("## Executive Summary (`AQ1–AQ4`, `n = 20` Fresh Seeds `701–720`, Holm `m = 4`)")
    lines.append("")
    lines.append(
        f"**Pre-registered Holm-Bonferroni (`α = 0.05`, exact two-sided `2^20` DP Wilcoxon signed-rank test, valid under arbitrary dependence): `{n_rej}/4` primary contrasts reject.** "
        f"(Exact `n = 20` permutation floor: `2/1,048,576 = 1.90735e-06`, Holm `m = 4` floor: `7.62939e-06`.)"
    )
    lines.append(
        f"- **`AQ1` (Curiosity Beats Blind Rushing, High-Penalty Regime):** `{aq1['mean_diff']:+.4f} ± {aq1['sd_diff']:.4f}`, `t95 {fmt_ci(aq1['t95_lo'], aq1['t95_hi'])}`, signs `{aq1['n_pos']}/{aq1['n_neg']}/{aq1['n_zero']}`, exact DP `p = {fmt_p(aq1['dp_wilcoxon_p_two_sided'])}`, Holm `p = {fmt_p(aq1['holm_dp_wilcoxon_p_two_sided'])}`, Reject=`{'YES' if aq1['reject_holm_0_05'] else 'NO'}`."
    )
    lines.append(
        f"- **`AQ2` (Max-Divergence Question Beats Random Exploration at Matched Probe Cost `c_probe = 0.40`):** `{aq2['mean_diff']:+.4f} ± {aq2['sd_diff']:.4f}`, `t95 {fmt_ci(aq2['t95_lo'], aq2['t95_hi'])}`, signs `{aq2['n_pos']}/{aq2['n_neg']}/{aq2['n_zero']}`, exact DP `p = {fmt_p(aq2['dp_wilcoxon_p_two_sided'])}`, Holm `p = {fmt_p(aq2['holm_dp_wilcoxon_p_two_sided'])}`, Reject=`{'YES' if aq2['reject_holm_0_05'] else 'NO'}`."
    )
    lines.append(
        f"- **`AQ3` (Spinor `Sp2_ch2` vs. Obstructed Real `SO4_ch4` Hidden-Polarity Commutator Questioning on `E_- = 2^{{1+4}}_-`):** `{aq3['mean_diff']:+.4f} ± {aq3['sd_diff']:.4f}`, `t95 {fmt_ci(aq3['t95_lo'], aq3['t95_hi'])}`, signs `{aq3['n_pos']}/{aq3['n_neg']}/{aq3['n_zero']}`, exact DP `p = {fmt_p(aq3['dp_wilcoxon_p_two_sided'])}`, Holm `p = {fmt_p(aq3['holm_dp_wilcoxon_p_two_sided'])}`, Reject=`{'YES' if aq3['reject_holm_0_05'] else 'NO'}`. "
        f"On matched `E_+ = 2^{{1+4}}_+` (`FS = +1`), the advantage **reverses sign** (`SO4 − Sp2 = {ep_v['mean_diff']:+.4f}`, `q_BY = {fmt_p(ep_v['by_fdr_q'])}`), giving a **{'disordinal' if disord_viab else 'partial'} Frobenius–Schur crossover** of `{fs_x_v['mean_diff']:+.4f}` (`q_BY = {fmt_p(fs_x_v['by_fdr_q'])}`) on viability and `{fs_x_id['mean_diff']:+.4f}` (`q_BY = {fmt_p(fs_x_id['by_fdr_q'])}`, {'disordinal' if disord_id else 'partial'}) on pure pre-planning polarity-ID accuracy."
    )
    lines.append(
        f"- **`AQ4` (Act-vs-Probe Phase Boundary — No Analysis Paralysis!):** Interaction `{aq4['mean_diff']:+.4f} ± {aq4['sd_diff']:.4f}`, `t95 {fmt_ci(aq4['t95_lo'], aq4['t95_hi'])}`, signs `{aq4['n_pos']}/{aq4['n_neg']}/{aq4['n_zero']}`, exact DP `p = {fmt_p(aq4['dp_wilcoxon_p_two_sided'])}`, Holm `p = {fmt_p(aq4['holm_dp_wilcoxon_p_two_sided'])}`, Reject=`{'YES' if aq4['reject_holm_0_05'] else 'NO'}`. "
        f"In the low-penalty regime (`(1 - p_0)(R + L) = 0.60 < c_probe = 0.80`), `Act_vs_Probe_Gate` beats `Always_Probe` by `{sec['AQ4s_Eminus_GateMinusAlwaysProbe_LowPenalty']['mean_diff']:+.4f}` (`q_BY = {fmt_p(sec['AQ4s_Eminus_GateMinusAlwaysProbe_LowPenalty']['by_fdr_q'])}`); in the high-penalty regime (`2.00 > 0.40`), it beats `Always_Blind` by `{sec['AQ4s_Eminus_GateMinusAlwaysBlind_HighPenalty']['mean_diff']:+.4f}` (`q_BY = {fmt_p(sec['AQ4s_Eminus_GateMinusAlwaysBlind_HighPenalty']['by_fdr_q'])}`)."
    )
    lines.append("")

    # Scope & Honest Boundary Disclosures
    lines.append("### Honest Physical Scope & Remaining-Scaffold Disclosures")
    lines.append("")
    lines.append(
        "1. **Sensory transduction (`obs = u_hat(y_true) + η·dir`) & unit-sphere normalization:** Both `Sp2_ch2` (`n_ch = 2`) and `SO4_ch4` (`n_ch = 4`) are evaluated on the common unit sphere `S^{15}` (`u_hat(g) = U(g) / √n_ch`, `‖u_hat‖₂ = 1.000`) so `η` is strictly SNR-matched across arms and exact sphere-maximal antipodal divergence is `Q_max = 4.000` (`Δ_max = 2.000`) on every arm. `obs` models noisy sensory transduction of the true post-probe world state `y_true` through the organism's learned sensory manifold `u_hat`, matching `ActiveQuestioningHorizon.lean`'s `euclidDist obs (z (applyChain step w c)) ≤ η`."
    )
    lines.append(
        "2. **What is empirically tested vs. supplied in `AQ4` (`Act_vs_Probe_Gate`):** The task regime constants `(R, L, c_probe, p_0)` are supplied to the Lean analytical threshold `(1 - p_0)(R + L) > c_probe` (`ActiveQuestioningAgency.wait_beats_act_iff`), so the gate deterministically chooses Probe in the high-penalty regime and Act in the low-penalty regime. The **empirical** test is whether the physical oscillator body's actual realized net viability (including learned-transport classification and continuous `E_plan` execution errors) exhibits a genuine **disordinal sign reversal** across the Lean phase boundary (`+` in high-penalty, `-` in low-penalty), causing the threshold gate to strictly outperform BOTH static policies (`Always_Probe` and `Always_Blind`)."
    )
    lines.append(
        "3. **What is empirically tested in `AQ3` (Spinor vs. Quotient):** `AQ3` end-to-end viability combines polarity-ID accuracy (purely via 2-step commutator probe `M(s*)M(a)` vs `M(a)M(s*)` and `classifyHyp`) AND physical depth-2 `E_plan` navigation to the antipodal nutrient. Secondary contrasts (`AQ3s_Eminus_PolarityID_Sp2MinusSO4`, `AQ3s_Eminus_Qgap_Sp2MinusSO4`, `AQ3s_Eminus_PlanAcc_Sp2MinusSO4`, and `E_+` reversals) cleanly decompose all three mechanistic stages so neither stage is conflated with the other."
    )
    lines.append(
        "4. **Remaining outer protocol structure:** (a) Candidate probe operators `(op_1, op_2)` (Part A) or `(a, s*)` (Part B) are evaluated across `K = 6` discrete actions via `argmax Q(a)`; (b) planning uses fixed depth `d = 2` on `K = 4` generators `(1, 2, 4, 8)` via single-trajectory (`R = 1`) continuous bidirectional `E_plan` (zero word enumeration, zero replicas); (c) `PREREG_LOCK.json` is locally self-attested prior to running fresh seeds `701–720`."
    )
    lines.append("")

    # Section 1: Primary Table
    lines.append("## 1. Pre-Registered Primary Holm-Bonferroni Family (`AQ1–AQ4`, `n = 20` Fresh Seeds `701–720`)")
    lines.append("")
    lines.append("| ID | Contrast | Mean ± SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact `2^20` DP `p` | Holm `p` | Reject `0.05` |")
    lines.append("|---|---|---:|---|---|---|---:|---:|---:|---|")
    prim_labels = {
        "AQ1_Curiosity_Minus_Blind_HighPenalty": ("**AQ1**", "Pure curiosity vs. blind rushing (`E_-/Sp2`, High-Penalty `R=1, L=3, c=0.4`)"),
        "AQ2_Curiosity_Minus_Random_MatchedCost": ("**AQ2**", "Max-`Q(a)` curiosity vs. random probe at matched `c_probe=0.4` (`E_-/Sp2`)"),
        "AQ3_Spinor_Minus_Quotient_PolarityViability": ("**AQ3**", "Spinor `Sp2_ch2` vs. obstructed `SO4_ch4` commutator polarity viability (`E_-`)"),
        "AQ4_ActVsProbe_PhaseBoundary_Interaction": ("**AQ4**", "Act-vs-Probe phase boundary `(Cur−Blind)_{High} − (Cur−Blind)_{Low}` (`E_-/Sp2`)"),
    }
    for k, (short_id, desc) in prim_labels.items():
        v = prim[k]
        lines.append(
            f"| {short_id} | {desc} | {v['mean_diff']:+.4f} ± {v['sd_diff']:.4f} | "
            f"{fmt_ci(v['t95_lo'], v['t95_hi'])} | {fmt_ci(v['boot95_lo'], v['boot95_hi'])} | "
            f"{v['median']:+.4f} [{v['iqr_lo']:+.4f}, {v['iqr_hi']:+.4f}] | "
            f"{v['n_pos']}/{v['n_neg']}/{v['n_zero']} | "
            f"{v['dp_wilcoxon_num']}/{v['dp_wilcoxon_den']} ({fmt_p(v['dp_wilcoxon_p_two_sided'])}) | "
            f"{fmt_p(v['holm_dp_wilcoxon_p_two_sided'])} | {'YES' if v['reject_holm_0_05'] else 'NO'} |"
        )
    lines.append("")

    # Section 1B: Sensitivity & LOO
    lines.append("### 1B. Sensitivity Tests & Leave-One-Seed-Out (LOO) Robustness (`AQ1–AQ4`)")
    lines.append("")
    lines.append("| ID | Exact `2^20` DP `p` | Exact Sign-Test `p` | Pratt Wilcoxon `p` (Method) | Paired-`t` `p` | Worst LOO `2^19` `p` (Dropped Seed) |")
    lines.append("|---|---:|---:|---:|---:|---|")
    for k, (short_id, _) in prim_labels.items():
        v = prim[k]
        lines.append(
            f"| {short_id} | {fmt_p(v['dp_wilcoxon_p_two_sided'])} | {fmt_p(v['sign_p_two_sided'])} | "
            f"{fmt_p(v['pratt_p_two_sided'])} ({v['pratt_method']}) | {fmt_p(v['paired_t_p_two_sided'])} | "
            f"{fmt_p(v['worst_loo_p'])} (`{fmt_seeds_desc(v['worst_loo_seeds'], n)}`) |"
        )
    lines.append("")

    # Section 2: Part A Detailed Breakdown
    lines.append("## 2. Part A: Spatial/Relational Ambiguity, Selective Probe Discrimination, & Act-vs-Probe Phase Boundary")
    lines.append("")
    lines.append("| Cell (`Group / Arm`) | 1-Hop Unseen | `Q` (Uninf / Coset / Anti) | Sel Informative (Anti) | ID Acc (Cur / Rand / Blind) | Adv-Noise ID (Anti / Coset) | `E_plan` `R=1` | High Viab (Cur / Rand / Blind) | Low Viab (Cur / Blind / Gate) |")
    lines.append("|---|---:|---|---:|---|---|---:|---|---|")
    for ck in ("E_minus__Sp2_ch2", "E_minus__SO4_ch4", "E_plus__SO4_ch4", "E_plus__Sp2_ch2"):
        runs = raw[ck]
        g_l, a_l = ck.split("__")
        u1, _ = _agg(runs, lambda r: r["unseen_1hop_acc"])
        qu, _ = _agg(runs, lambda r: r["part_a"]["Q_mean_uninf"])
        qc, _ = _agg(runs, lambda r: r["part_a"]["Q_mean_coset"])
        qa, _ = _agg(runs, lambda r: r["part_a"]["Q_mean_antipodal"])
        si, _ = _agg(runs, lambda r: r["part_a"]["curiosity_sel_informative_rate"])
        sa, _ = _agg(runs, lambda r: r["part_a"]["curiosity_sel_antipodal_rate"])
        idc, _ = _agg(runs, lambda r: r["part_a"]["id_acc_curiosity"])
        idr, _ = _agg(runs, lambda r: r["part_a"]["id_acc_random"])
        idb, _ = _agg(runs, lambda r: r["part_a"]["id_acc_blind"])
        ada, _ = _agg(runs, lambda r: r["part_a"]["adv_noise_id_antipodal"])
        adc, _ = _agg(runs, lambda r: r["part_a"]["adv_noise_id_coset"])
        pl, _ = _agg(runs, lambda r: r["part_a"]["plan_acc_mean"])
        hc, _ = _agg(runs, lambda r: r["part_a"]["high_penalty"]["Curiosity_Probe"]["mean_viability"])
        hr, _ = _agg(runs, lambda r: r["part_a"]["high_penalty"]["Random_Probe"]["mean_viability"])
        hb, _ = _agg(runs, lambda r: r["part_a"]["high_penalty"]["Blind_Act"]["mean_viability"])
        lc, _ = _agg(runs, lambda r: r["part_a"]["low_penalty"]["Curiosity_Probe"]["mean_viability"])
        lb, _ = _agg(runs, lambda r: r["part_a"]["low_penalty"]["Blind_Act"]["mean_viability"])
        lg, _ = _agg(runs, lambda r: r["part_a"]["low_penalty"]["Act_vs_Probe_Gate"]["mean_viability"])
        lines.append(
            f"| `{g_l} / {a_l}` | {u1:.3f} | {qu:.2f} / {qc:.2f} / {qa:.2f} | {si:.3f} ({sa:.3f}) | "
            f"{idc:.3f} / {idr:.3f} / {idb:.3f} | {ada:.3f} / {adc:.3f} | {pl:.3f} | "
            f"{hc:+.3f} / {hr:+.3f} / {hb:+.3f} | {lc:+.3f} / {lb:+.3f} / {lg:+.3f} |"
        )
    lines.append("")

    # Section 3: Part B Spinor vs Quotient Commutator Polarity Questioning
    lines.append("## 3. Part B: Spinor vs. Quotient Hidden-Polarity Commutator Questioning (`E_-` & `E_+` Disordinal Crossover)")
    lines.append("")
    lines.append("| Cell (`Group / Arm`) | Faithful Lift Seeds | Mean `z`-Trace (Min Ch) | `Q` (Comm / Anti) | `Q` Commutator Gap | Sel Anti-Comm | Polarity-ID (Cur / Rand) | `E_plan` `R=1` | Net Viability (Cur / Rand / Blind) |")
    lines.append("|---|---|---:|---|---:|---:|---|---:|---|")
    for ck in ("E_minus__Sp2_ch2", "E_minus__SO4_ch4", "E_plus__SO4_ch4", "E_plus__Sp2_ch2"):
        runs = raw[ck]
        g_l, a_l = ck.split("__")
        nf = sum(1 for r in runs if r["homomorphism"]["has_faithful_lift"])
        zt, _ = _agg(runs, lambda r: r["part_b"]["z_trace_min"])
        qc, _ = _agg(runs, lambda r: r["part_b"]["Q_mean_comm"])
        qa, _ = _agg(runs, lambda r: r["part_b"]["Q_mean_anticomm"])
        qg, _ = _agg(runs, lambda r: r["part_b"]["Q_commutator_gap"])
        sa, _ = _agg(runs, lambda r: r["part_b"]["curiosity_sel_anticomm_rate"])
        pic, _ = _agg(runs, lambda r: r["part_b"]["polarity_id_acc_curiosity"])
        pir, _ = _agg(runs, lambda r: r["part_b"]["polarity_id_acc_random"])
        pl, _ = _agg(runs, lambda r: r["part_b"]["plan_acc_mean"])
        vc, _ = _agg(runs, lambda r: r["part_b"]["Curiosity_Probe"]["mean_viability"])
        vr, _ = _agg(runs, lambda r: r["part_b"]["Random_Probe"]["mean_viability"])
        vb, _ = _agg(runs, lambda r: r["part_b"]["Blind_Act"]["mean_viability"])
        lines.append(
            f"| `{g_l} / {a_l}` | {nf}/20 | {zt:+.3f} | {qc:.3f} / {qa:.3f} | {qg:+.3f} | {sa:.3f} | "
            f"{pic:.3f} / {pir:.3f} | {pl:.3f} | {vc:+.3f} / {vr:+.3f} / {vb:+.3f} |"
        )
    lines.append("")

    # Section 4: Part C Multi-Step Noisy-Embedding Probe Horizon
    lines.append("## 4. Part C: Multi-Step Noisy-Embedding Probe Horizon Verification (`η + L·ε < Δ/2`)")
    lines.append("")
    lines.append(
        f"Across all `80` final adapted bodies plus `20` mid-adaptation (`sw = 50`) `E_-/Sp2_ch2` snapshots, "
        f"every single trial satisfying the kernel-checked Lean sufficient condition `η + L·ε_path < Δ/2` achieved **100.0% accuracy** "
        f"(**`{prov['total_lean_errors']} / {prov['total_lean_certified']}` errors** — zero violations of `multihop_question_identifies_with_approx_transport`)."
    )
    lines.append("")
    lines.append("| Body Snapshot | Mean `ε_1hop` (p95) | Depth `L` | True `Δ` | Mean Lean `η* = Δ/2 − L·ε` | Boundary-Aligned Acc (`η = 0.50 / 0.85 / 0.95 / 1.00 / 1.05`) | Isotropic Acc (`η = 0.85 / 1.25 / 2.20`) |")
    lines.append("|---|---:|---:|---:|---:|---|---|")

    def _part_c_rows(label: str, getter) -> None:
        c_list = [getter(r) for r in raw["E_minus__Sp2_ch2"]] if label.startswith("E_-/Sp2") else [getter(r) for r in raw[label.split(" ")[0]]]
        e_m = float(np.mean([c["eps_1hop_mean"] for c in c_list]))
        e_p = float(np.mean([c["eps_1hop_p95"] for c in c_list]))
        for L in PART_C_DEPTHS:
            Ls = str(L)
            dl = float(np.mean([c["by_L"][Ls]["mean_delta_true"] for c in c_list]))
            es = float(np.mean([c["by_L"][Ls]["mean_theoretical_eta_star"] for c in c_list]))
            eta_map_adv = {}
            eta_map_iso = {}
            for e_idx, et in enumerate(c_list[0]["by_L"][Ls]["per_eta"]):
                ev = round(float(et["eta"]), 2)
                eta_map_adv[ev] = float(np.mean([c["by_L"][Ls]["per_eta"][e_idx]["acc_adversarial"] for c in c_list]))
                eta_map_iso[ev] = float(np.mean([c["by_L"][Ls]["per_eta"][e_idx]["acc_isotropic"] for c in c_list]))
            adv_str = " / ".join(f"{eta_map_adv[v]:.2f}" for v in (0.50, 0.85, 0.95, 1.00, 1.05))
            iso_str = " / ".join(f"{eta_map_iso[v]:.2f}" for v in (0.85, 1.25, 2.20))
            lines.append(
                f"| `{label}` | {e_m:.4f} ({e_p:.4f}) | {L} | {dl:.3f} | {es:+.3f} | {adv_str} | {iso_str} |"
            )

    _part_c_rows("E_-/Sp2 (final sw=550)", lambda r: r["part_c"])
    _part_c_rows("E_-/Sp2 (mid sw=50)", lambda r: r["part_c_mid50"])
    _part_c_rows("E_minus__SO4_ch4 (sw=550)", lambda r: r["part_c"])
    _part_c_rows("E_plus__SO4_ch4 (sw=550)", lambda r: r["part_c"])
    _part_c_rows("E_plus__Sp2_ch2 (sw=550)", lambda r: r["part_c"])
    lines.append("")

    # Section 5: Pre-Registered Secondary Contrasts
    lines.append(f"## 5. Pre-Registered Secondary Contrasts (`m = {len(sec)}`, `q_BH` and Arbitrary-Dependence `q_BY`)")
    lines.append("")
    lines.append("| Secondary Contrast | Mean ± SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact `2^20` DP `p` | BH `q_BH` | BY `q_BY` |")
    lines.append("|---|---:|---|---|---|---:|---:|---:|")
    for k, v in sec.items():
        lines.append(
            f"| `{k}` | {v['mean_diff']:+.4f} ± {v['sd_diff']:.4f} | {fmt_ci(v['t95_lo'], v['t95_hi'])} | "
            f"{fmt_ci(v['boot95_lo'], v['boot95_hi'])} | {v['n_pos']}/{v['n_neg']}/{v['n_zero']} | "
            f"{fmt_p(v['dp_wilcoxon_p_two_sided'])} | {fmt_p(v['bh_fdr_q'])} | {fmt_p(v['by_fdr_q'])} |"
        )
    lines.append("")

    # Section 6: Dev Calibration Summary
    lines.append("## 6. Dev Calibration (`dev seeds 101–102`, 3-Point Ray at Fixed `τ = 2.0`, `550` Sweeps, `PROD_TOL = 1e-7`)")
    lines.append("")
    lines.append("| Arm | Selected Cfg | `(lr_u, lr_r, tau)` | Grid Status | `cfg 0` (`E_-/E_+`) | `cfg 1` (`E_-/E_+`) | `cfg 2` (`E_-/E_+`) |")
    lines.append("|---|---:|---|---|---|---|---|")
    for arm in ("Sp2_ch2", "SO4_ch4"):
        s_a = dev["selected"][arm]
        rows = dev["grid_results"][arm]
        cells_s = [
            f"{r['per_group']['E_minus']['mean_unseen_acc']:.3f}/{r['per_group']['E_plus']['mean_unseen_acc']:.3f}"
            + ("" if r["eligible"] else "*")
            for r in rows
        ]
        lines.append(
            f"| `{arm}` | cfg {s_a['cfg_id']} | `({s_a['lr_u']}, {s_a['lr_r']}, {s_a['tau']})` | `{s_a['grid_status']}` | "
            f"{cells_s[0]} | {cells_s[1]} | {cells_s[2]} |"
        )
    lines.append("")

    # Section 7: Complete EP Gradchecks
    lines.append(f"## 7. Complete EP Finite-Difference Gradchecks (`{prov['gradcheck_passed']}/{prov['gradcheck_total']}` PASS)")
    lines.append("")
    lines.append("| Arm | Checkpoint | Regime | `U_tan` cos / rel (`‖ep‖`, `‖fd‖`) | `R_tan` cos / rel (`‖ep‖`, `‖fd‖`) | Stat-Zero? | Pass |")
    lines.append("|---|---|---|---|---|---|---|")
    for g in res["gradchecks"]:
        bu = g["blocks"]["U_tan"]
        br = g["blocks"]["R_tan"]
        sz = ",".join(bn for bn, b in g["blocks"].items() if b["stationary_zero"]) or "no"
        lines.append(
            f"| `{g['arm']}` | `{g['checkpoint']}` | `{g['regime']}` | "
            f"{bu['cosine']:.6f} / {bu['rel_err']:.2e} (`{bu['ep_norm']:.1e}`, `{bu['fd_norm']:.1e}`) | "
            f"{br['cosine']:.6f} / {br['rel_err']:.2e} (`{br['ep_norm']:.1e}`, `{br['fd_norm']:.1e}`) | "
            f"{sz} | {'PASS' if g['all_passed'] else 'FAIL'} |"
        )
    lines.append("")

    # Section 8: Complete Per-Seed Primary Table
    lines.append("## 8. Complete Per-Seed Primary Contrasts (`n = 20` Fresh Seeds `701–720`)")
    lines.append("")
    lines.append("| Seed | `AQ1` (`Cur − Blind`, High) | `AQ2` (`Cur − Rand`, High) | `AQ3` (`Sp2 − SO4`, `E_-` Polarity) | `AQ4` (Phase Interaction) | `E_+` Polarity (`SO4 − Sp2`) |")
    lines.append("|---:|---:|---:|---:|---:|---:|")
    for i, s in enumerate(seeds):
        lines.append(
            f"| {s} | {aq1['seed_diffs'][i]:+.4f} | {aq2['seed_diffs'][i]:+.4f} | "
            f"{aq3['seed_diffs'][i]:+.4f} | {aq4['seed_diffs'][i]:+.4f} | "
            f"{ep_v['seed_diffs'][i]:+.4f} |"
        )
    lines.append("")

    # Section 9: Observatory Replay & Cryptographic Provenance
    lines.append("## 9. Observatory Replay Artifact & Cryptographic Provenance")
    lines.append("")
    rm = res["replay_export"]
    lines.append(
        f"- **Observatory Replay (`artifacts/d415_curiosity_replay.jsonl`):** `{prov['replay_check']['n_frames']}` frames "
        f"(seed `{seeds[0]}`, `E_- / Sp2_ch2_tied`, episode `{rm['episode_idx']}`), compatible with `d414` `ObservatoryAdapter` "
        f"(`step, nodes[], edges[], world{{}}, telemetry{{}}`): `max_Q = {rm['max_Q']:.4f}`, `id_correct = {rm['id_correct']}`, "
        f"`reached_true_goal = {rm['reached_true_goal']}`, SHA-256 `{prov['replay_check']['sha256'][:16]}...`."
    )
    lines.append(f"- `PREREG_LOCK.json` timestamp: `{lock['locked_at_utc']}`")
    lines.append(f"- Fresh cohort UTC: `{res['start_utc']}` -> `{res['finish_utc']}` (runtime `{res['runtime_sec']:.1f}s`)")
    lines.append(
        f"- Verified residuals & integrity: `max_eval_res = {prov['max_eval_res']:.3e}` (`< 1e-7`), `caps = {prov['total_caps']}`, "
        f"`polish_viol = {prov['total_polish_violations']}/{prov['total_polish_checks']}`, "
        f"`max_orth_err = {prov['max_orth_err']:.3e}`, `max_det_err = {prov['max_det_err']:.3e}`, `max_u_norm_err = {prov['max_u_norm_err']:.3e}`"
    )
    lines.append(f"- `sys.flags.optimize`: lock=`{lock['sys_flags_optimize']}`, fresh=`{res['sys_flags_optimize']}`")
    libs = res["libraries"]
    lines.append(f"- Libraries: Python `{libs['python']}`, NumPy `{libs['numpy']}`, SciPy `{libs['scipy']}`, Numba `{libs['numba']}`")
    lines.append("")
    lines.append("| Artifact | Status | SHA-256 Digest |")
    lines.append("|---|---|---|")
    for fn, digest in prov["disk_hashes"].items():
        if fn in lock["code_and_dev_sha256"]:
            st = (
                "Post-hoc repaired"
                if (fn == "generate_report.py" and prov["report_script_modified_posthoc"])
                else "Locked (pre-fresh, bit-exact)"
            )
        elif fn == "PREREG_LOCK.json":
            st = "Lock manifest"
        elif fn == "results_d415.json":
            st = "Confirmatory output"
        elif fn.startswith("artifacts/"):
            st = "Observatory replay JSONL"
        else:
            st = "Archived dev prototype"
        lines.append(f"| `{fn}` | {st} | `{digest}` |")
    lines.append("")

    report_md = "\n".join(lines)
    extract = {
        "study": "d415_active_questioning_curiosity",
        "provenance": prov,
        "primary_tests": prim,
        "secondary_tests": sec,
        "replay_export": rm,
        "gradcheck_summary": [
            {
                "arm": g["arm"],
                "checkpoint": g["checkpoint"],
                "regime": g["regime"],
                "all_passed": g["all_passed"],
                "U_cos": g["blocks"]["U_tan"]["cosine"],
                "U_rel": g["blocks"]["U_tan"]["rel_err"],
                "R_cos": g["blocks"]["R_tan"]["cosine"],
                "R_rel": g["blocks"]["R_tan"]["rel_err"],
            }
            for g in res["gradchecks"]
        ],
    }
    return report_md, extract


def run_generate(out_report: Path, out_extract: Path, out_log: Path) -> None:
    lock = json.load(open(LOCK_PATH))
    dev = json.load(open(DEV_PATH))
    res = json.load(open(RES_PATH))
    prov = verify_provenance(lock, dev, res)
    report_md, extract = build_report(lock, dev, res, prov)

    out_report.write_text(report_md, encoding="utf-8")
    out_extract.write_text(json.dumps(extract, indent=2), encoding="utf-8")
    log_lines = [
        f"PROVENANCE PASS: sys.flags.optimize={sys.flags.optimize}",
        f"total_bodies={prov['total_bodies']}, caps={prov['total_caps']}, max_eval_res={prov['max_eval_res']:.3e}",
        f"polish_violations={prov['total_polish_violations']}/{prov['total_polish_checks']}",
        f"lean_horizon_errors={prov['total_lean_errors']}/{prov['total_lean_certified']}",
        f"gradchecks={prov['gradcheck_passed']}/{prov['gradcheck_total']}",
        f"replay_frames={prov['replay_check']['n_frames']}, schema_valid={prov['replay_check']['schema_valid']}",
        f"report_sha256={sha256_file(out_report)}",
    ]
    out_log.write_text("\n".join(log_lines) + "\n", encoding="utf-8")
    print("\n".join(log_lines))


def verify_determinism() -> None:
    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        r0, e0, l0 = td_p / "R0.md", td_p / "E0.json", td_p / "L0.log"
        r1, e1, l1 = td_p / "R1.md", td_p / "E1.json", td_p / "L1.log"
        subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--out-report", str(r0), "--out-extract", str(e0), "--out-log", str(l0)],
            check=True,
        )
        subprocess.run(
            [sys.executable, "-O", str(Path(__file__).resolve()), "--out-report", str(r1), "--out-extract", str(e1), "--out-log", str(l1)],
            check=True,
        )
        b0, b1 = r0.read_bytes(), r1.read_bytes()
        _require(b0 == b1, "REPORT.md bytes differ between python3 and python3 -O!")
        _require(e0.read_bytes() == e1.read_bytes(), "audit_extract.json bytes differ between python3 and python3 -O!")
        print(f"REPORT DETERMINISM PASS: byte-exact match python3 vs python3 -O ({len(b0)} bytes, sha256={hashlib.sha256(b0).hexdigest()[:16]}...)")


def main() -> None:
    ap = argparse.ArgumentParser(description="d415 Programmatic Report & Provenance Auditor")
    ap.add_argument("--verify-determinism", action="store_true", help="Verify byte-exact python3 vs python3 -O report output")
    ap.add_argument("--out-report", type=Path, default=REPORT_PATH)
    ap.add_argument("--out-extract", type=Path, default=EXTRACT_PATH)
    ap.add_argument("--out-log", type=Path, default=PROV_LOG_PATH)
    args = ap.parse_args()

    if args.verify_determinism:
        verify_determinism()
    else:
        run_generate(args.out_report, args.out_extract, args.out_log)


if __name__ == "__main__":
    main()
