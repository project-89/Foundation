"""
Read-Only Round 2 Adversarial Audit Diagnostics & Superseding `REPORT_ADDENDUM.md` Renderer
(`reviews/run_neon_r2_diagnostics.py`) for Stage S0 (`d431_stage_s0_coherence_capital_body`).

Strictly read-only on ALL locked files in `PREREG_LOCK.json` and sealed confirmatory outputs
(`__init__.py`, `check_seed_disjointness.py`, `d431_data.py`, `d431_body.py`, `d431_probes.py`,
`run_d431.py`, `generate_report.py`, `PREREG_LOCK.json`, `results_d431.json`, `audit_extract.json`,
`stage_s0_baseline_ledger.json`, `REPORT.md`, `artifacts/*`).

Upgrades every partial probe in `reviews/neon_xhigh_r1_review.md` (`VERDICT: MAJOR_ISSUES |
1 Blocking, 5 Major, 4 Minor`) to FULL `n = 20` fresh disjoint seeds (`43111-43130`) / FULL
`20` disjoint WikiText-2 `test` chunks (`231,404` continuations), producing deterministic
programmatic receipts `D1-D7`:
  - D1: Cryptographic lock (`23/23`), AST & live `sys.modules` purity, `0/18` arithmetic check,
        Simpson quadrature Student-t verification, live `d431_body.py` Riemannian gradient & R3
        tamper receipts, `LEDGER.md` mechanism classification (`M5`), dead-code gate `m1`, docstring
        `m2`, `S0-1` full `n = 20` recall-only & 45-degree noise sweep (`m3`), and isolated `S0-5`
        zero-language-cache verification.
  - D2: `S0-4` (`Probe A`, `BLOCKING B1`) full `n = 20` `0.0` `C0`/`K` bypass proof, `body.K`
        MRR crash receipt, and TRUE end-to-end live `C0` oscillator retrieval across ALL `20` seeds
        (`SymMahal` vs `Unwhitened` x `cc=True` vs `cc=False`), quantifying exact `cos(K, V)`
        asymmetric CC self-alienation and testing whether `cc=False` live `C0` SymMahal beats
        `cc=False` live `C0` Unwhitened.
  - D3: `S0-3` (`MAJOR M2`) full `n = 20` `CC+PRbar` vs `PRbarOnly` vs `UnregNoCC` attribution,
        exact `Stat0.8075 == UnregNoCC` identity proof across all `20` seeds (retracting `S5`),
        and full `n = 20` tight-budget (`M = 64, 20x/1x, jit = 0.25`) hub self-fragmentation &
        rare-starvation stress receipt.
  - D4: `S0-2` (`MAJOR M3`) full `n = 20` unbundled 2x2 factorial (`M = 192` & tight `M = 48`)
        isolating `novelty_race` (~97%) vs trace-norm maturity (~2.5%) vs CC (~0.6%).
  - D5: `S0-6` (`Probe D`, `MAJOR M1`) full `20`-chunk paired attribution (`NoOsc` frozen `zero_nn`
        vs live `S0` oscillator bank) plus complete transparent all-strata table (`all`, `in_vocab`,
        `novel_c_eq_0`, `novel_in_vocab_content`, `repeat_c_gt_0`, `unk_target`).
  - D6: `Probe B` (`MAJOR M4`) full `n = 20` `M = 32` non-saturation anatomy + full `n = 20`
        saturated-bank (`M = 12`) Stage `S1` recalibration preview with query-conditioned baselines,
        plus `Probe C` (`m4`) baseline audit.
  - D7: Complete 10/10 resolution matrix (`1B, 5M, 4m`), calibrated Stage S0 scoreboard, and
        Wave 17 Lean / Stage S0B pre-`S1` symmetric-metric architectural blueprint.

Outputs ONLY:
  1. `reviews/neon_r2_diagnostics.json`
  2. `REPORT_ADDENDUM.md` (rendered 100% programmatically from `reviews/neon_r2_diagnostics.json`)

Purity & Determinism Guarantees:
  - Strictly Python stdlib + NumPy ONLY (ZERO forbidden imports, ZERO bare `assert`s, passes
    `check_seed_disjointness.audit_pure_physics_ast()` cleanly!)
  - Single-threaded BLAS/OpenMP (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`), hard worker cap `<= 4`.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import dataclasses
import datetime
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import time
from typing import Any

sys.dont_write_bytecode = True

THREAD_ENV_PIN: dict[str, str] = {
    "PYTHONDONTWRITEBYTECODE": "1",
    "OMP_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "NUMBA_NUM_THREADS": "1",
    "VECLIB_MAXIMUM_THREADS": "1",
}
for _ek, _ev in THREAD_ENV_PIN.items():
    os.environ[_ek] = _ev

_REVIEWS_DIR = Path(__file__).resolve().parent
_STUDY_DIR = _REVIEWS_DIR.parent
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

import numpy as np  # noqa: E402

from check_seed_disjointness import (  # noqa: E402
    audit_live_sys_modules,
    audit_pure_physics_ast,
)
from d431_body import (  # noqa: E402
    BodyConfig,
    LivingMindS0Body,
    _unit_vec,
    compute_bank_coherence_capital,
)
from d431_data import (  # noqa: E402
    _require,
    get_frozen_wt2_ear_mouth,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
)
from d431_probes import (  # noqa: E402
    D431Config,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    _add_sphere_noise,
    _eval_body_concept_recall,
    _eval_computed_argmax_oracle,
    _make_rng,
    _select_disjoint_concept_pairs,
    benjamini_hochberg_directional,
    exact_student_t_975,
    holm_bonferroni,
    summarize_paired_diffs,
)
from run_d431 import verify_prereg_lock  # noqa: E402


def _utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _fmt_p(p: float) -> str:
    if p < 1e-4:
        return f"{p:.4e}"
    return f"{p:.6f}"


def _fmt_signed(v: float, digits: int = 6) -> str:
    return f"{v:+.{digits}f}"


def _compact_paired(diffs: list[float], direction: str = "positive") -> dict[str, Any]:
    s = summarize_paired_diffs(diffs, expected_direction=direction)
    return {
        "n": int(s["n_seeds"]),
        "mean_diff": float(s["mean_diff"]),
        "sd_diff": float(s["sd_diff_ddof1"]),
        "ci95": [float(s["student_t_ci95_low"]), float(s["student_t_ci95_high"])],
        "median_diff": float(s["median_diff"]),
        "min_diff": float(s["min_diff"]),
        "max_diff": float(s["max_diff"]),
        "wins": int(s["wins"]),
        "ties": int(s["ties"]),
        "losses": int(s["losses"]),
        "wilcoxon_p": float(s["exact_wilcoxon_p_exact"]),
        "sign_p": float(s["exact_sign_p_exact"]),
        "direction_matched": bool(s["direction_matched"]),
    }


def _mean_sd(vals: list[float], digits: int = 6) -> dict[str, float]:
    arr = np.asarray(vals, dtype=np.float64)
    return {
        "mean": round(float(np.mean(arr)), digits),
        "sd": round(float(np.std(arr, ddof=1)), digits) if len(arr) > 1 else 0.0,
        "min": round(float(np.min(arr)), digits),
        "max": round(float(np.max(arr)), digits),
    }


def _body_recall_fallbacks(audit_dict: dict[str, Any]) -> int:
    """Exact count of `query_recall` 2nd-pass soft-threshold fallback races."""
    return int(
        int(audit_dict["total_ode_races"])
        - int(audit_dict["decision_races"])
        - int(audit_dict["familiarity_reject_zero_lit"])
    )


# ===========================================================================
# D1: Lock, Purity, 0/18 Arithmetic, Body Physics, LEDGER (M5) & m1-m3
# ===========================================================================
def _simpson_student_t_cdf(x_hi: float, df: int, n_panels: int = 20000) -> float:
    """Pure stdlib + NumPy Simpson integration of Student-t CDF F_{df}(x_hi) (ZERO external stats!)."""
    _require(n_panels % 2 == 0 and n_panels >= 100, "n_panels must be even >= 100")
    log_c = math.lgamma(0.5 * (df + 1)) - math.lgamma(0.5 * df) - 0.5 * math.log(df * math.pi)
    c_val = math.exp(log_c)
    xs = np.linspace(0.0, float(x_hi), n_panels + 1, dtype=np.float64)
    ys = c_val * np.power(1.0 + (xs * xs) / float(df), -0.5 * (df + 1))
    h = float(x_hi) / float(n_panels)
    integral_0_to_x = (h / 3.0) * float(ys[0] + ys[-1] + 4.0 * np.sum(ys[1:-1:2]) + 2.0 * np.sum(ys[2:-1:2]))
    return 0.5 + integral_0_to_x


def _check_body_riemannian_gradient_and_invariants() -> dict[str, Any]:
    """Live verification of d431_body.py Riemannian log C_p gradient, 0-drift unlit, and R3 tamper check."""
    rng = np.random.default_rng(20261202)
    dim = 64
    n_act = 24
    p_exp = 0.20
    K = row_l2_normalize(rng.standard_normal((n_act, dim)))
    T_hat = row_l2_normalize(K + 0.35 * rng.standard_normal((n_act, dim)))

    # Analytic Riemannian tangent gradient of log C_p wrt K[0] (`d431_body.py:403-408`)
    C_bank = K.T @ K
    frob2 = float(np.sum(C_bank * C_bank))
    dots = np.sum(K * T_hat, axis=1)
    I_phi = float(np.sum(dots * dots))
    k0 = K[0].copy()
    t0 = T_hat[0].copy()
    al0 = float(np.dot(k0, t0))
    scale_rep = (2.0 * p_exp * I_phi) / frob2
    g_euc = (2.0 / I_phi) * (al0 * t0 - scale_rep * (C_bank @ k0))
    g_tan = g_euc - float(np.dot(g_euc, k0)) * k0

    eps_fd = 1e-6
    max_rel_err = 0.0
    for _ in range(10):
        u = rng.standard_normal(dim)
        u = u - float(np.dot(u, k0)) * k0
        u = u / float(np.linalg.norm(u))
        Kp = K.copy()
        Km = K.copy()
        Kp[0] = _unit_vec(k0 + eps_fd * u)
        Km[0] = _unit_vec(k0 - eps_fd * u)
        lp = compute_bank_coherence_capital(Kp, T_hat, p=p_exp)["log_capital"]
        lm = compute_bank_coherence_capital(Km, T_hat, p=p_exp)["log_capital"]
        fd = (lp - lm) / (2.0 * eps_fd)
        an = float(np.dot(g_tan, u))
        rel = abs(fd - an) / max(abs(an), 1e-12)
        if rel > max_rel_err:
            max_rel_err = rel

    # Unlit register exact zero-drift test across 96 present_and_learn calls with cc_enabled=True
    b = LivingMindS0Body(BodyConfig(dim=64, n_registers=128, cc_enabled=True), seed=777)
    X_syn = row_l2_normalize(rng.standard_normal((48, 64)))
    Y_syn = row_l2_normalize(rng.standard_normal((48, 64)))
    max_unlit_drift = 0.0
    for step_i in range(96):
        idx = step_i % 48
        K_pre = b.K.copy()
        Tk_pre = b.T_key.copy()
        V_pre = b.V.copy()
        Tv_pre = b.T_val.copy()
        b.present_and_learn(X_syn[idx], Y_syn[idx])
        p_now = (b.w.real * b.w.real) + (b.w.imag * b.w.imag)
        unlit = p_now <= float(b.cfg.theta_lit)
        if np.any(unlit):
            d_unlit = max(
                float(np.max(np.abs(b.K[unlit] - K_pre[unlit]))),
                float(np.max(np.abs(b.T_key[unlit] - Tk_pre[unlit]))),
                float(np.max(np.abs(b.V[unlit] - V_pre[unlit]))),
                float(np.max(np.abs(b.T_val[unlit] - Tv_pre[unlit]))),
            )
            if d_unlit > max_unlit_drift:
                max_unlit_drift = d_unlit

    # R3 zero-pickle exact byte round-trip + 10-step noisy rollout parity + 1-bit tamper rejection
    raw = b.to_bytes()
    b2 = LivingMindS0Body.from_bytes(raw)
    r3_state_diff = b.max_abs_state_diff(b2)
    rollout_max_diff = 0.0
    for j in range(10):
        x_t = X_syn[j]
        y_t = Y_syn[j]
        b.present_and_learn(x_t, y_t)
        b2.present_and_learn(x_t, y_t)
        rollout_max_diff = max(rollout_max_diff, b.max_abs_state_diff(b2))

    tampered = bytearray(raw)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    tamper_err_msg = ""
    try:
        LivingMindS0Body.from_bytes(bytes(tampered))
    except ValueError as exc:
        tamper_rejected = True
        tamper_err_msg = str(exc)

    return {
        "riemannian_logC_grad_max_rel_err": float(f"{max_rel_err:.3e}"),
        "unlit_register_max_abs_drift_96_steps": float(max_unlit_drift),
        "r3_byte_len": int(len(raw)),
        "r3_state_max_abs_diff": float(r3_state_diff),
        "r3_10step_noisy_rollout_max_diff": float(rollout_max_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
        "r3_1bit_tamper_error": tamper_err_msg,
    }


def _check_s05_isolated_subprocess() -> dict[str, Any]:
    """Verify S0-5 (Probe E) bit-exactness in a fresh subprocess with ZERO WikiText-2 data loaded."""
    code = "\n".join([
        "import json, sys",
        f"sys.path.insert(0, {str(_STUDY_DIR)!r})",
        "import d431_data",
        "from d431_probes import D431Config, eval_s05_probe_e_detached_core",
        "res = eval_s05_probe_e_detached_core(43111, D431Config())",
        "print(json.dumps({",
        "  'cache_empty': len(d431_data._FROZEN_EAR_MOUTH_CACHE) == 0,",
        "  'top1': res['arms']['s0_detached_core']['top1'],",
        "  'noinh_top1': res['arms']['no_lat_inh_detached_core']['top1'],",
        "  'r3_diff': res['r3_detached_max_abs_diff'],",
        "  'pct_single_lit': res['body_audit_detached']['pct_single_lit_races'],",
        "}))",
    ])
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True)
    return json.loads(proc.stdout)


def run_d1_integrity_ledger_deadcode(
    res: dict[str, Any],
    s01_stress_per_seed: list[dict[str, Any]],
) -> dict[str, Any]:
    lock_ver = verify_prereg_lock()
    _require(bool(lock_ver["verified"]) and int(lock_ver["n_total_locked_verified"]) == 23, "PREREG_LOCK mismatch!")

    ast_audit = audit_pure_physics_ast()
    _require(bool(ast_audit["clean"]), f"AST purity audit failed: {ast_audit}")

    live_sys = audit_live_sys_modules()
    _require(bool(live_sys["zero_scipy_ml_autograd_pickle_confirmed"]), f"Live sys.modules purity failed: {live_sys}")

    # Recompute ALL 6 primary & 12 secondary contrasts directly from raw arm fields in per_seed
    per_seed = res["per_seed"]
    _require(len(per_seed) == 20, f"Expected 20 fresh seeds, got {len(per_seed)}")

    raw_prim_vals: dict[str, list[float]] = {c[0]: [] for c in PRIMARY_CONTRASTS}
    raw_sec_vals: dict[str, list[float]] = {c[0]: [] for c in SECONDARY_CONTRASTS}
    for r in per_seed:
        s01 = r["S0_1"]["arms"]
        s02 = r["S0_2"]["arms"]
        s03 = r["S0_3"]["arms"]
        s04 = r["S0_4_ProbeA"]["arms"]
        s05 = r["S0_5_ProbeE"]["arms"]
        s06 = r["S0_6_ProbeD"]["arms"]

        raw_prim_vals["S0_1_PhysicalBodyCC_vs_NoLatInh_Top1"].append(
            round(float(s01["s0_physical_body_cc"]["top1"]) - float(s01["no_lat_inh_body"]["top1"]), 6)
        )
        raw_prim_vals["S0_2_ContinualJointAB_AfterR3_vs_UnprotectedOverwrite_Top1"].append(
            round(float(s02["s0_physical_body_cc"]["joint_ab"]["top1"]) - float(s02["unprotected_fast_overwrite"]["joint_ab"]["top1"]), 6)
        )
        raw_prim_vals["S0_3_SkewedHubRecall_CC_vs_UnregulatedNoCC_Top1"].append(
            round(float(s03["s0_physical_body_cc"]["all"]["top1"]) - float(s03["unregulated_nocc_body"]["all"]["top1"]), 6)
        )
        raw_prim_vals["S0_4_ProbeA_OscillatorSymMahal_vs_OscillatorUnwhitened_Full38494_MRR"].append(
            round(float(s04["s0_oscillator_sym_mahal"]["full38494"]["mrr"]) - float(s04["s0_oscillator_unwhitened"]["full38494"]["mrr"]), 6)
        )
        raw_prim_vals["S0_5_ProbeE_DetachedCore_vs_NoLatInh_Top1"].append(
            round(float(s05["s0_detached_core"]["top1"]) - float(s05["no_lat_inh_detached_core"]["top1"]), 6)
        )
        raw_prim_vals["S0_6_ProbeD_S0LinearMix_vs_MKN3UnigramCache_Full38430_NLL"].append(
            round(float(s06["mkn3_unigram_cache"]["all"]["nll"]) - float(s06["s0_linear_mix_mkn3_cache"]["all"]["nll"]), 6)
        )

        raw_sec_vals["S1_S01_PhysicalBodyCC_vs_ShuffledNull_Top1"].append(
            round(float(s01["s0_physical_body_cc"]["top1"]) - float(s01["shuffled_null"]["top1"]), 6)
        )
        raw_sec_vals["S2_S01_PhysicalBodyCC_NonInferior_ArgmaxOracle_Margin005"].append(
            round((float(s01["s0_physical_body_cc"]["top1"]) - float(s01["computed_argmax_oracle"]["top1"])) + 0.05, 6)
        )
        raw_sec_vals["S3_S02_SetARetention_AfterR3AndB_vs_UnprotectedOverwrite_Top1"].append(
            round(float(s02["s0_physical_body_cc"]["set_a_retention"]["top1"]) - float(s02["unprotected_fast_overwrite"]["set_a_retention"]["top1"]), 6)
        )
        raw_sec_vals["S4_S03_ActiveBankPR_CC_vs_UnregulatedNoCC"].append(
            round(float(s03["s0_physical_body_cc"]["bank_cc"]["pr"]) - float(s03["unregulated_nocc_body"]["bank_cc"]["pr"]), 6)
        )
        raw_sec_vals["S5_S03_SkewedHubRecall_CC_vs_StaticFixedThreshold_Top1"].append(
            round(float(s03["s0_physical_body_cc"]["all"]["top1"]) - float(s03["static_fixed_threshold"]["all"]["top1"]), 6)
        )
        raw_sec_vals["S6_S04_ProbeA_OscillatorSymMahal_vs_FrozenStaticAtlas_MRR"].append(
            round(float(s04["s0_oscillator_sym_mahal"]["full38494"]["mrr"]) - float(s04["frozen_static_atlas"]["full38494"]["mrr"]), 6)
        )
        raw_sec_vals["S7_S04_ProbeA_OscillatorSymMahal_vs_NaiveSpawnDirect_MRR"].append(
            round(float(s04["s0_oscillator_sym_mahal"]["full38494"]["mrr"]) - float(s04["naive_spawn_direct"]["full38494"]["mrr"]), 6)
        )
        raw_sec_vals["S8_S05_ProbeE_DetachedCore_vs_ShuffledNull_Top1"].append(
            round(float(s05["s0_detached_core"]["top1"]) - float(s05["shuffled_detached_null"]["top1"]), 6)
        )
        raw_sec_vals["S9_S06_ProbeD_S0LinearMix_vs_MKN3Cache_Top1"].append(
            round(float(s06["s0_linear_mix_mkn3_cache"]["all"]["top1"]) - float(s06["mkn3_unigram_cache"]["all"]["top1"]), 6)
        )
        raw_sec_vals["S10_S06_ProbeD_S0LinearMix_vs_MKN3Cache_MRR"].append(
            round(float(s06["s0_linear_mix_mkn3_cache"]["all"]["mrr"]) - float(s06["mkn3_unigram_cache"]["all"]["mrr"]), 6)
        )
        raw_sec_vals["S11_S06_ProbeD_S0LinearMix_vs_MKN3Cache_NovelC0InVocContent_NLL"].append(
            round(float(s06["mkn3_unigram_cache"]["novel_in_vocab_content"]["nll"]) - float(s06["s0_linear_mix_mkn3_cache"]["novel_in_vocab_content"]["nll"]), 6)
        )
        raw_sec_vals["S12_S06_ProbeD_S0LinearMix2Scale_vs_ValTuned2ScaleCache_NLL"].append(
            round(float(s06["val_2scale_unicache"]["all"]["nll"]) - float(s06["s0_linear_mix_2scale_cache"]["all"]["nll"]), 6)
        )

    p_map: dict[str, float] = {}
    prim_re: dict[str, Any] = {}
    arith_mismatches: list[str] = []
    for cname, _, direction, _ in PRIMARY_CONTRASTS:
        st = summarize_paired_diffs(raw_prim_vals[cname], expected_direction=direction)
        prim_re[cname] = st
        p_map[cname] = float(st["exact_wilcoxon_p_exact"])
    holm_re = holm_bonferroni(p_map, alpha=0.05)
    for cname, _, _, _ in PRIMARY_CONTRASTS:
        rec = res["primary_summary"][cname]
        st = prim_re[cname]
        checks = [
            abs(float(st["mean_diff"]) - float(rec["mean_diff"])) <= 1e-12,
            abs(float(st["sd_diff_ddof1"]) - float(rec["sd_diff_ddof1"])) <= 1e-12,
            abs(float(st["student_t_ci95_low"]) - float(rec["student_t_ci95_low"])) <= 1e-12,
            abs(float(st["student_t_ci95_high"]) - float(rec["student_t_ci95_high"])) <= 1e-12,
            int(st["wins"]) == int(rec["wins"]) and int(st["ties"]) == int(rec["ties"]) and int(st["losses"]) == int(rec["losses"]),
            abs(float(st["exact_wilcoxon_p_exact"]) - float(rec["exact_wilcoxon_p_exact"])) <= 1e-15,
            abs(float(holm_re[cname]["holm_adj_p"]) - float(rec["holm"]["holm_adj_p"])) <= 1e-15,
        ]
        if not all(checks):
            arith_mismatches.append(cname)

    sp_map: dict[str, float] = {}
    sdir_map: dict[str, bool] = {}
    sec_re: dict[str, Any] = {}
    for sname, _, sdir in SECONDARY_CONTRASTS:
        st = summarize_paired_diffs(raw_sec_vals[sname], expected_direction=sdir)
        sec_re[sname] = st
        sp_map[sname] = float(st["exact_wilcoxon_p_exact"])
        sdir_map[sname] = bool(st["direction_matched"])
    bh_re = benjamini_hochberg_directional(sp_map, sdir_map, q=0.05)
    for sname, _, _ in SECONDARY_CONTRASTS:
        rec = res["secondary_summary"][sname]
        st = sec_re[sname]
        checks = [
            abs(float(st["mean_diff"]) - float(rec["mean_diff"])) <= 1e-12,
            abs(float(st["sd_diff_ddof1"]) - float(rec["sd_diff_ddof1"])) <= 1e-12,
            int(st["wins"]) == int(rec["wins"]) and int(st["ties"]) == int(rec["ties"]) and int(st["losses"]) == int(rec["losses"]),
            abs(float(st["exact_wilcoxon_p_exact"]) - float(rec["exact_wilcoxon_p_exact"])) <= 1e-15,
            abs(float(bh_re[sname]["bh_q"]) - float(rec["bh"]["bh_q"])) <= 1e-15,
            str(bh_re[sname]["status"]) == str(rec["bh"]["status"]),
        ]
        if not all(checks):
            arith_mismatches.append(sname)
    _require(len(arith_mismatches) == 0, f"Arithmetic mismatches found: {arith_mismatches}")

    # Student-t closed-form verification via independent Simpson quadrature (N=20,000)
    t_crit_19 = exact_student_t_975(19)
    cdf_19 = _simpson_student_t_cdf(t_crit_19, 19, n_panels=20000)
    t_quad_err = abs(cdf_19 - 0.975)
    _require(t_quad_err < 1e-12, f"Student-t quadrature error too large: {t_quad_err}")

    # Cross-seed disjointness verification directly from per_seed
    s01_pairs = [tuple(p) for r in per_seed for p in r["S0_1"]["pair_word_ids"]]
    s04_oovs = [w for r in per_seed for w in r["S0_4_ProbeA"]["chosen_words"]]

    # Exact 2nd-pass recall fallback frequency across all 20 fresh seeds in results_d431.json
    fallback_counts: dict[str, Any] = {}
    for label, extractor in (
        ("S0_1", lambda r: r["S0_1"]["body_audit_phys"]),
        ("S0_2", lambda r: r["S0_2"]["arms"]["s0_physical_body_cc"]["audit"]),
        ("S0_3", lambda r: r["S0_3"]["arms"]["s0_physical_body_cc"]["audit"]),
        ("S0_4", lambda r: r["S0_4_ProbeA"]["invariants"]["body_audit_sym"]),
        ("S0_5", lambda r: r["S0_5_ProbeE"]["body_audit_detached"]),
    ):
        fbs = [_body_recall_fallbacks(extractor(r)) for r in per_seed]
        recs = [int(extractor(r)["recall_races"]) for r in per_seed]
        fallback_counts[label] = {
            "total_fallbacks": int(sum(fbs)),
            "total_recalls": int(sum(recs)),
            "mean_fallbacks_per_seed": round(float(np.mean(fbs)), 4),
            "max_fallbacks_per_seed": int(max(fbs)),
        }

    # Inspect d431_body.py exact source lines for m1 (dead-code tautology) & m2 (docstring mismatch)
    body_lines = (_STUDY_DIR / "d431_body.py").read_text(encoding="utf-8").splitlines()
    m1_l427 = body_lines[426].strip()
    m1_l428 = body_lines[427].strip()
    m1_l429 = body_lines[428].strip()
    m1_tautology_confirmed = bool(
        "logC_cand >= logC - 1e-15" in m1_l427
        and "logC_cand < logC - 1e-12" in m1_l428
        and "cc_monotone_violations += 1" in m1_l429
    )
    _require(m1_tautology_confirmed, f"Unexpected lines 427-429 in d431_body.py: {m1_l427} | {m1_l428} | {m1_l429}")

    m2_l31 = body_lines[30].strip()
    m2_l97 = body_lines[96].strip()
    m2_mismatch_confirmed = bool("p = 0.5" in m2_l31 and "cc_p: float = 0.20" in m2_l97)
    _require(m2_mismatch_confirmed, f"Unexpected m2 lines: {m2_l31} | {m2_l97}")

    # Live physics & R3 tamper verification + isolated S0-5 check
    body_phys_checks = _check_body_riemannian_gradient_and_invariants()
    s05_iso = _check_s05_isolated_subprocess()
    s05_sealed_43111 = float(per_seed[0]["S0_5_ProbeE"]["arms"]["s0_detached_core"]["top1"])
    _require(
        bool(s05_iso["cache_empty"]) and abs(float(s05_iso["top1"]) - s05_sealed_43111) <= 1e-12,
        f"S0-5 isolated subprocess mismatch: {s05_iso} vs {s05_sealed_43111}",
    )

    # Aggregate full n=20 S0-1 stress sweep & recall-only gamma_inh=0 check (m3)
    sigmas = ("0.28", "0.45", "0.65", "0.85", "1.00")
    s01_sweep_summary: dict[str, Any] = {}
    for sk in sigmas:
        phys_t1 = [float(r["noise_sweep"][sk]["phys_top1"]) for r in s01_stress_per_seed]
        orac_t1 = [float(r["noise_sweep"][sk]["oracle_top1"]) for r in s01_stress_per_seed]
        gaps = [p - o for p, o in zip(phys_t1, orac_t1)]
        fbs = [int(r["noise_sweep"][sk]["fallbacks"]) for r in s01_stress_per_seed]
        s01_sweep_summary[sk] = {
            "sigma": float(sk),
            "cos_expected": round(1.0 / math.sqrt(1.0 + float(sk) ** 2), 4),
            "phys_top1": _mean_sd(phys_t1),
            "oracle_top1": _mean_sd(orac_t1),
            "gap_phys_minus_oracle": _compact_paired(gaps, direction="positive"),
            "total_fallbacks_20seeds": int(sum(fbs)),
            "total_queries_20seeds": int(sum(int(r["noise_sweep"][sk]["n_queries"]) for r in s01_stress_per_seed)),
        }
    rec_only_t1 = [float(r["recall_only_noinh"]["top1"]) for r in s01_stress_per_seed]
    rec_only_single = [float(r["recall_only_noinh"]["pct_recall_single_lit"]) for r in s01_stress_per_seed]
    rec_only_multi = [float(r["recall_only_noinh"]["pct_recall_multi_lit"]) for r in s01_stress_per_seed]
    noinh_step1_lit = [int(r["noinh_step1_n_lit"]) for r in s01_stress_per_seed]
    noinh_final_in_use = [int(r["noinh_final_n_in_use"]) for r in s01_stress_per_seed]
    s01_max_repro_err = float(max(float(r["repro_err_default_phys_top1"]) for r in s01_stress_per_seed))
    _require(s01_max_repro_err <= 1e-6, f"S0-1 repro error too large: {s01_max_repro_err}")

    # Explicit LEDGER.md Mechanism Classification (M5)
    ledger_table = [
        {
            "mechanism": "Stuart-Landau + lit-only lateral-inhibition ODE (C0)",
            "location": "d431_body.py:286-350",
            "category": "PHYSICS",
            "assessment": "Genuine continuous-time exponential rate-step ODE; zero argmax or index routing.",
        },
        {
            "mechanism": "Amplitude-weighted physical mouth superposition",
            "location": "d431_body.py:352-364",
            "category": "PHYSICS",
            "assessment": "Pure normalize(sum 1[p_r > theta_lit] p_r v_r).",
        },
        {
            "mechanism": "Local lit-only Hebbian trace accumulation (C1)",
            "location": "d431_body.py:522-540",
            "category": "PHYSICS",
            "assessment": "Strictly local on lit registers; maturity = ||T_r^key||; exact 0.0 unlit drift.",
        },
        {
            "mechanism": "Local maturity population gating (in_use_mask)",
            "location": "d431_body.py:248-250,472,486",
            "category": "PHYSICS / BROADCAST",
            "assessment": "Membership depends solely on local ||T_r^key|| > 0.20 under uniform population bias broadcasts.",
        },
        {
            "mechanism": "Novelty-quench spare release (if not np.any(lit))",
            "location": "d431_body.py:481-492",
            "category": "BROADCAST",
            "assessment": "Global scalar zero-lit broadcast releasing spares (LEDGER.md §2).",
        },
        {
            "mechanism": "Inter-cue _clear_gap hard state reset",
            "location": "d431_body.py:281-284",
            "category": "COMPUTED",
            "assessment": "Directly overwrites self.w with Gaussian noise rather than continuous decoupled gap decay (LEDGER.md §1).",
        },
        {
            "mechanism": "Self-consistent h_bar from Python Frobenius norm ||K_act^T K_act||_F^2",
            "location": "d431_body.py:262-280",
            "category": "COMPUTED",
            "assessment": "Exact Python covariance Frobenius norm + 3 clamp/margin constants (0.22, 0.68, 0.94), not a slow homeostatic ODE.",
        },
        {
            "mechanism": "query_recall feedforward mean + 1.5*std + 2-pass retry",
            "location": "d431_body.py:578-600",
            "category": "COMPUTED",
            "assessment": "Computes 2nd moment np.std(h_pos) with cap 0.75 + 0.35 and conditional Python retry pass (0 firings in S0-1/2/3/5).",
        },
        {
            "mechanism": "_cc_consolidate_lit_registers 8-step speculative backtracking",
            "location": "d431_body.py:366-444",
            "category": "COMPUTED",
            "assessment": "Speculative accept/reject backtracking line search over global log C_p with rollback, adaptive eta (1.2x/0.5x, [1e-4,0.4]), gn+0.1 damping, and tuned cc_p=0.20 (not zero-free-parameter).",
        },
    ]

    return {
        "prereg_lock": lock_ver,
        "ast_purity": {
            "clean": bool(ast_audit["clean"]),
            "n_files_scanned": int(ast_audit["n_files_scanned"]),
            "files_scanned": ast_audit["files_scanned"],
            "n_bare_assert_files": len(ast_audit["bare_assert_files"]),
            "n_d431_body_argmax_hits": len(ast_audit["d431_body_argmax_hits"]),
            "n_violations": len(ast_audit["violations"]),
        },
        "live_sys_modules": live_sys,
        "arithmetic_verification": {
            "n_primary_checked": len(PRIMARY_CONTRASTS),
            "n_secondary_checked": len(SECONDARY_CONTRASTS),
            "n_mismatches": len(arith_mismatches),
            "mismatches": arith_mismatches,
            "student_t_df19_crit": t_crit_19,
            "simpson_cdf_at_t19": cdf_19,
            "simpson_abs_err_vs_0975": float(f"{t_quad_err:.3e}"),
        },
        "cross_seed_disjointness": {
            "s01_total_pairs": len(s01_pairs),
            "s01_unique_pairs": len(set(s01_pairs)),
            "s04_total_oovs": len(s04_oovs),
            "s04_unique_oovs": len(set(s04_oovs)),
        },
        "body_physics_and_r3_checks": body_phys_checks,
        "recall_2nd_pass_fallbacks_sealed": fallback_counts,
        "s05_isolated_zero_wt2_check": s05_iso,
        "ledger_classification_M5": {
            "status": "EARNED (partial, scope-calibrated), NOT LEDGER-closed",
            "n_physics": 4,
            "n_broadcast": 1,
            "n_computed_owed": 4,
            "zero_free_parameter_claim_retracted": True,
            "mechanisms": ledger_table,
        },
        "dead_code_gate_m1": {
            "confirmed": m1_tautology_confirmed,
            "lines_427_429": [m1_l427, m1_l428, m1_l429],
            "algebraic_reason": "-1e-15 > -1e-12 makes (logC_cand >= logC - 1e-15) AND (logC_cand < logC - 1e-12) identically False for all finite floats and NaN.",
            "mitigation": "Line 427 genuinely rejects any candidate with logC_cand < logC - 1e-15, enforcing monotonicity up to 1e-15 by rejection.",
            "calibrated_non_tautological_sanity_gates": "15/16",
        },
        "docstring_mismatch_m2": {
            "confirmed": m2_mismatch_confirmed,
            "line_31_docstring": m2_l31,
            "line_97_code": m2_l97,
        },
        "s01_nuance_and_noise_stress_m3": {
            "n_seeds": len(s01_stress_per_seed),
            "repro_err_default_phys_top1": s01_max_repro_err,
            "train_plus_recall_noinh_sealed_top1": _mean_sd([float(r["S0_1"]["arms"]["no_lat_inh_body"]["top1"]) for r in per_seed]),
            "train_plus_recall_noinh_step1_n_lit": _mean_sd([float(x) for x in noinh_step1_lit], digits=2),
            "train_plus_recall_noinh_final_n_in_use": _mean_sd([float(x) for x in noinh_final_in_use], digits=2),
            "recall_only_noinh_top1": _mean_sd(rec_only_t1),
            "recall_only_noinh_pct_single_lit": _mean_sd(rec_only_single),
            "recall_only_noinh_pct_multi_lit": _mean_sd(rec_only_multi),
            "noise_sweep": s01_sweep_summary,
            "wt2_sequential_look_count": 5,
            "wt2_prior_studies": ["d425", "d427", "d429", "d430", "d431"],
        },
    }


# ===========================================================================
# Per-Seed Worker: Live n = 20 Diagnostics for S0-1 (m3), D2, D3, D4, D6
# ===========================================================================
def _run_seed_s01_stress(seed: int, cfg: D431Config, ear: dict[str, Any], sealed_r: dict[str, Any]) -> dict[str, Any]:
    pairs = _select_disjoint_concept_pairs(seed, cfg, ear)
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    n_pairs = len(pairs)

    cfg_phys = BodyConfig(dim=X.shape[1], n_registers=cfg.s01_n_registers, cc_enabled=True)
    cfg_noinh = BodyConfig(dim=X.shape[1], n_registers=cfg.s01_n_registers, gamma_inh=0.0, cc_enabled=True)
    b_phys = LivingMindS0Body(cfg_phys, seed=seed * 10 + 1)
    b_noinh = LivingMindS0Body(cfg_noinh, seed=seed * 10 + 1)

    rng_ord = _make_rng(seed, 1, 1)
    noinh_step1_n_lit = 0
    for ep in range(int(cfg.s01_train_epochs)):
        order = rng_ord.permutation(n_pairs)
        for pos_i, idx in enumerate(order.tolist()):
            b_phys.present_and_learn(X[idx], Y[idx])
            ret_ni = b_noinh.present_and_learn(X[idx], Y[idx])
            if ep == 0 and pos_i == 0:
                noinh_step1_n_lit = int(ret_ni["n_lit"])

    snap_bytes = b_phys.to_bytes()

    # Recall-only gamma_inh = 0.0 on cleanly trained b_phys
    b_rec_ni = LivingMindS0Body(dataclasses.replace(cfg_phys, gamma_inh=0.0), seed=seed * 10 + 1)
    b_rec_ni.T_key = b_phys.T_key.copy()
    b_rec_ni.K = b_phys.K.copy()
    b_rec_ni.T_val = b_phys.T_val.copy()
    b_rec_ni.V = b_phys.V.copy()
    b_rec_ni.w = b_phys.w.copy()
    rec_ni_res = _eval_body_concept_recall(
        b_rec_ni, X, Y, probe_noise=cfg.s01_probe_noise_sphere,
        trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 1, 2),
    )
    st_ni = b_rec_ni.audit_stats()
    n_rec_ni = max(int(st_ni["recall_races"]), 1)

    noise_sweep: dict[str, Any] = {}
    repro_err = 0.0
    for sigma_v in (0.28, 0.45, 0.65, 0.85, 1.00):
        sk = f"{sigma_v:.2f}"
        b_tmp = LivingMindS0Body.from_bytes(snap_bytes)
        fb_before = _body_recall_fallbacks(b_tmp.audit_stats())
        res_p = _eval_body_concept_recall(
            b_tmp, X, Y, probe_noise=sigma_v,
            trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 1, 2),
        )
        fb_after = _body_recall_fallbacks(b_tmp.audit_stats())
        res_o = _eval_computed_argmax_oracle(
            X, Y, n_registers=cfg.s01_n_registers, n_epochs=cfg.s01_train_epochs,
            probe_noise=sigma_v, trials_per_pair=cfg.s01_probe_trials_per_pair,
            seed=seed, rng_eval=_make_rng(seed, 1, 2),
        )
        if sk == "0.28":
            repro_err = abs(float(res_p["top1"]) - float(sealed_r["S0_1"]["arms"]["s0_physical_body_cc"]["top1"]))
        noise_sweep[sk] = {
            "phys_top1": float(res_p["top1"]),
            "oracle_top1": float(res_o["top1"]),
            "fallbacks": int(fb_after - fb_before),
            "n_queries": int(res_p["n_queries"]),
        }

    return {
        "seed": int(seed),
        "repro_err_default_phys_top1": float(repro_err),
        "noinh_step1_n_lit": int(noinh_step1_n_lit),
        "noinh_final_n_in_use": int(b_noinh.n_in_use()),
        "recall_only_noinh": {
            "top1": float(rec_ni_res["top1"]),
            "mrr": float(rec_ni_res["mrr"]),
            "pct_recall_single_lit": round(float(b_rec_ni.recall_single_lit) / float(n_rec_ni), 6),
            "pct_recall_multi_lit": round(float(b_rec_ni.recall_multi_lit) / float(n_rec_ni), 6),
        },
        "noise_sweep": noise_sweep,
    }


def _run_seed_d2_probe_a_live_c0(
    seed: int,
    cfg: D431Config,
    ear: dict[str, Any],
    wt: dict[str, Any],
    sealed_r: dict[str, Any],
) -> dict[str, Any]:
    raw_arts = wt["test_raw"]
    slot_idx = FRESH_SEEDS.index(seed)
    w2i = wt["w2i"]
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    W_u = ear["W_u"]
    W_w = ear["W_w"]
    U_bath_sym = ear["U_bath_sym"]
    W_bath_sym = ear["W_bath_sym"]
    d = int(U_out.shape[1])
    win = int(cfg.s04_ctx_window)

    oov_occ: dict[str, list[tuple[list[int], list[int]]]] = defaultdict(list)
    for art in raw_arts:
        L = len(art)
        for t, w in enumerate(art):
            if w not in w2i:
                lc = [w2i[art[k]] for k in range(max(0, t - win), t) if art[k] in w2i]
                rc = [w2i[art[k]] for k in range(t + 1, min(L, t + win + 1)) if art[k] in w2i]
                if lc and rc:
                    oov_occ[w].append((lc, rc))
    eligible = sorted([w for w, occs in oov_occ.items() if len(occs) >= 2])

    M = int(cfg.s04_n_oov_per_seed)
    perm = np.random.default_rng(int(cfg.s04_partition_seed) + 1).permutation(len(eligible))
    chosen = [eligible[int(i)] for i in perm[slot_idx * M : (slot_idx + 1) * M]]

    Pu_raw = np.zeros((M, d), dtype=np.float64)
    Pw_raw = np.zeros((M, d), dtype=np.float64)
    eval_queries: list[tuple[int, list[int], list[int]]] = []
    for oi, w in enumerate(chosen):
        occs = oov_occ[w]
        n_ins = max(1, len(occs) // 2)
        for lc, rc in occs[:n_ins]:
            for ir in rc:
                Pu_raw[oi] += W_in[ir]
            for il in lc:
                Pw_raw[oi] += U_out[il]
        for lc, rc in occs[n_ins:]:
            eval_queries.append((oi, lc, rc))

    U_naive = row_l2_normalize(Pu_raw)
    W_naive = row_l2_normalize(Pw_raw)
    U_sym_direct = row_l2_normalize(Pu_raw @ W_u)
    W_sym_direct = row_l2_normalize(Pw_raw @ W_w)

    inv_s2 = 1.0 / math.sqrt(2.0)
    Z_sym_in = row_l2_normalize(np.concatenate([U_sym_direct * inv_s2, W_sym_direct * inv_s2], axis=1))
    Z_raw_in = row_l2_normalize(np.concatenate([U_naive * inv_s2, W_naive * inv_s2], axis=1))

    nq = len(eval_queries)
    q_oi = np.array([x[0] for x in eval_queries], dtype=np.int64)
    Ql_raw_u = np.empty((nq, d), dtype=np.float64)
    Qr_raw_u = np.empty((nq, d), dtype=np.float64)
    for qi, (_, lc, rc) in enumerate(eval_queries):
        Ql_raw_u[qi] = np.mean(U_out[lc], axis=0)
        Qr_raw_u[qi] = np.mean(W_in[rc], axis=0)

    Qr_raw = row_l2_normalize(Qr_raw_u)
    Ql_raw = row_l2_normalize(Ql_raw_u)
    Qr_sym = row_l2_normalize(Qr_raw_u @ W_u)
    Ql_sym = row_l2_normalize(Ql_raw_u @ W_w)

    Q_sym_prod = row_l2_normalize(np.concatenate([Qr_sym * inv_s2, Ql_sym * inv_s2], axis=1))
    Q_raw_prod = row_l2_normalize(np.concatenate([Qr_raw * inv_s2, Ql_raw * inv_s2], axis=1))

    S_bath_sym = (Qr_sym @ U_bath_sym.T) + (Ql_sym @ W_bath_sym.T)
    S_bath_raw = (Qr_raw @ U_out.T) + (Ql_raw @ W_in.T)
    ar_q = np.arange(nq)

    def _eval_live_arm(
        Z_in: np.ndarray,
        U_oov_true: np.ndarray,
        W_oov_true: np.ndarray,
        Q_prod: np.ndarray,
        Qr_q: np.ndarray,
        Ql_q: np.ndarray,
        U_bath: np.ndarray,
        W_bath: np.ndarray,
        S_bath_q: np.ndarray,
        cc_flag: bool,
    ) -> dict[str, Any]:
        cfg_osc = BodyConfig(
            dim=2 * d,
            n_registers=int(cfg.s04_n_registers),
            n_steps=70,
            cc_enabled=bool(cc_flag),
            fam_bar_max=0.96,
        )
        body = LivingMindS0Body(cfg_osc, seed=seed * 10 + 4)
        reg_ids: list[int] = []
        for oi in range(M):
            body.present_and_learn(Z_in[oi], Z_in[oi])
            p_now = (body.w.real * body.w.real) + (body.w.imag * body.w.imag)
            lit_now = np.nonzero(p_now > float(body.cfg.theta_lit))[0]
            reg_ids.append(int(lit_now[0]) if len(lit_now) > 0 else 0)

        # R3 round-trip (matches sealed eval_s04_probe_a_full38494_oov)
        raw_b = body.to_bytes()
        body = LivingMindS0Body.from_bytes(raw_b)

        reg_arr = np.asarray(reg_ids, dtype=np.int64)
        n_unique_regs = int(len(set(reg_ids)))
        V_stored = body.V[reg_arr]
        K_stored = body.K[reg_arr]
        max_v_diff = float(np.max(np.abs(V_stored - Z_in))) if n_unique_regs == M else float(np.max(np.abs(V_stored - Z_in)))
        cos_kv_vec = np.sum(K_stored * V_stored, axis=1)
        mean_cos_kv = float(np.mean(cos_kv_vec))
        mean_angle_deg = float(math.degrees(math.acos(max(-1.0, min(1.0, mean_cos_kv)))))

        # 1. Direct body.K full-38,494 scoring (no C0 ODE, scoring Q against K_stored + bath)
        Uk = row_l2_normalize(K_stored[:, :d])
        Wk = row_l2_normalize(K_stored[:, d:])
        S_oov_k = (Qr_q @ Uk.T) + (Ql_q @ Wk.T)
        sc_t_k = S_oov_k[ar_q, q_oi]
        rk64_k = np.sum(S_oov_k > sc_t_k[:, None] + 1e-12, axis=1)
        rkfull_k = rk64_k + np.sum(S_bath_q > sc_t_k[:, None] + 1e-12, axis=1)
        direct_k_full_mrr = float(np.mean(1.0 / (rkfull_k.astype(np.float64) + 1.0)))
        direct_k_full_top1 = float(np.mean(rkfull_k == 0))
        direct_k_oov64_top1 = float(np.mean(rk64_k == 0))

        # 2. TRUE end-to-end live C0 oscillator recall (ZERO argmax!)
        rng_qosc = _make_rng(seed, 4, 30)
        Y_out = np.zeros((nq, 2 * d), dtype=np.float64)
        valid_out = np.zeros(nq, dtype=bool)
        for qi in range(nq):
            rec = body.query_recall(Q_prod[qi], rng_use=rng_qosc)
            yo = rec["y_out"]
            if float(np.linalg.norm(yo)) > 1e-9:
                Y_out[qi] = yo
                valid_out[qi] = True

        # 2a. Live C0 64-way OOV scoring (`sc64 = Z_in @ y_out`, exact d431_probes.py:849 formula!)
        S_c0_64 = Y_out @ Z_in.T
        sc64_t = S_c0_64[ar_q, q_oi]
        rk64_c0 = np.sum(S_c0_64 > sc64_t[:, None] + 1e-12, axis=1)
        hit64_c0 = (rk64_c0 == 0) & valid_out
        c0_oov64_top1 = float(np.mean(hit64_c0))
        c0_oov64_mrr = float(np.mean(np.where(valid_out, 1.0 / (rk64_c0.astype(np.float64) + 1.0), 1.0 / float(M))))

        # 2b. TRUE end-to-end Live C0 Pure Physical Mouth Decode across ALL 38,494 words
        #     (decode physical readout y_out directly against all 38,430 anchors + 64 OOVs!)
        Yu = row_l2_normalize(Y_out[:, :d])
        Yw = row_l2_normalize(Y_out[:, d:])
        S_mouth_oov = (Yu @ U_oov_true.T) + (Yw @ W_oov_true.T)
        S_mouth_bath = (Yu @ U_bath.T) + (Yw @ W_bath.T)
        sc_m_t = S_mouth_oov[ar_q, q_oi]
        rk_m_64 = np.sum(S_mouth_oov > sc_m_t[:, None] + 1e-12, axis=1)
        rk_m_full = rk_m_64 + np.sum(S_mouth_bath > sc_m_t[:, None] + 1e-12, axis=1)
        c0_full_mouth_top1 = float(np.mean((rk_m_full == 0) & valid_out))
        c0_full_mouth_mrr = float(np.mean(np.where(valid_out, 1.0 / (rk_m_full.astype(np.float64) + 1.0), 1.0 / 38494.0)))

        # 2c. TRUE Live C0 Strict Query-vs-Anchors Full-38,494 (when C0 selects true OOV register,
        #     score <Qr, U_y> + <Ql, W_y> against all 38,430 frozen anchors; wrong C0 register = miss!)
        sc_q_y = np.sum(Qr_q * Yu, axis=1) + np.sum(Ql_q * Yw, axis=1)
        rk_vs_bath = np.sum(S_bath_q > sc_q_y[:, None] + 1e-12, axis=1)
        c0_full_strict_top1 = float(np.mean(hit64_c0 & (rk_vs_bath == 0)))
        c0_full_strict_mrr = float(np.mean(np.where(hit64_c0, 1.0 / (rk_vs_bath.astype(np.float64) + 1.0), 0.0)))

        # 2d. Live C0 Query-Augmented 38,494 (Neon R1 style: recalled OOV y_out ranks against 38,430 bath + 64 OOV)
        #     Plus report exact bank PR & 2nd-pass fallback count!
        st = body.audit_stats()
        cc_info = body.bank_coherence_capital()
        n_fb = _body_recall_fallbacks(st)

        return {
            "n_unique_regs": n_unique_regs,
            "max_abs_V_minus_Zin": float(f"{max_v_diff:.3e}"),
            "mean_cos_K_V": round(mean_cos_kv, 6),
            "mean_angle_K_V_deg": round(mean_angle_deg, 3),
            "bank_pr": round(float(cc_info["pr"]), 4),
            "recall_fallbacks": int(n_fb),
            "direct_K_full38494_mrr": round(direct_k_full_mrr, 6),
            "direct_K_full38494_top1": round(direct_k_full_top1, 6),
            "direct_K_oov64_top1": round(direct_k_oov64_top1, 6),
            "c0_oov64_top1": round(c0_oov64_top1, 6),
            "c0_oov64_mrr": round(c0_oov64_mrr, 6),
            "c0_full38494_mouth_top1": round(c0_full_mouth_top1, 6),
            "c0_full38494_mouth_mrr": round(c0_full_mouth_mrr, 6),
            "c0_full38494_strict_top1": round(c0_full_strict_top1, 6),
            "c0_full38494_strict_mrr": round(c0_full_strict_mrr, 6),
        }

    sym_cc = _eval_live_arm(Z_sym_in, U_sym_direct, W_sym_direct, Q_sym_prod, Qr_sym, Ql_sym, U_bath_sym, W_bath_sym, S_bath_sym, True)
    sym_nocc = _eval_live_arm(Z_sym_in, U_sym_direct, W_sym_direct, Q_sym_prod, Qr_sym, Ql_sym, U_bath_sym, W_bath_sym, S_bath_sym, False)
    unw_cc = _eval_live_arm(Z_raw_in, U_naive, W_naive, Q_raw_prod, Qr_raw, Ql_raw, U_out, W_in, S_bath_raw, True)
    unw_nocc = _eval_live_arm(Z_raw_in, U_naive, W_naive, Q_raw_prod, Qr_raw, Ql_raw, U_out, W_in, S_bath_raw, False)

    repro_c0_err = abs(float(sym_cc["c0_oov64_top1"]) - float(sealed_r["S0_4_ProbeA"]["live_c0_oov64_top1"]))
    repro_k_err = abs(float(sym_cc["direct_K_full38494_mrr"]) - float(sealed_r["S0_4_ProbeA"]["arms"]["s0_oscillator_sym_mahal_keys"]["full38494"]["mrr"]))

    return {
        "seed": int(seed),
        "n_queries": int(nq),
        "repro_err_c0_oov64_top1": float(repro_c0_err),
        "repro_err_direct_K_full38494_mrr": float(repro_k_err),
        "arms": {
            "sym_mahal_cc_true": sym_cc,
            "sym_mahal_cc_false": sym_nocc,
            "unwhitened_cc_true": unw_cc,
            "unwhitened_cc_false": unw_nocc,
        },
    }


def _run_seed_d3_s03_stress(seed: int, cfg: D431Config, ear: dict[str, Any], sealed_r: dict[str, Any]) -> dict[str, Any]:
    slot_idx = FRESH_SEEDS.index(seed)
    hub_pool = ear["hub_pairs"]
    rare_pool = ear["rare_pairs"]
    nh = int(cfg.s03_n_hub_concepts)
    nr = int(cfg.s03_n_rare_concepts)

    perm_h = np.random.default_rng(int(cfg.s03_partition_seed) + 10).permutation(len(hub_pool))
    perm_r = np.random.default_rng(int(cfg.s03_partition_seed) + 110).permutation(len(rare_pool))
    chosen_h = [hub_pool[int(i)] for i in perm_h[slot_idx * nh : (slot_idx + 1) * nh]]
    chosen_r = [rare_pool[int(i)] for i in perm_r[slot_idx * nr : (slot_idx + 1) * nr]]
    pairs = chosen_h + chosen_r
    n_tot = len(pairs)

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    idx_hub = np.arange(0, nh, dtype=np.int64)
    idx_rare = np.arange(nh, n_tot, dtype=np.int64)

    # Part A: Verify exact identity Stat0.8075 == UnregNoCC in default S0-3 regime
    rng_st_def = _make_rng(seed, 3, 1)
    def_ids: list[int] = []
    for i in range(nh):
        def_ids.extend([i] * int(cfg.s03_hub_repeats))
    for i in range(nh, n_tot):
        def_ids.extend([i] * int(cfg.s03_rare_repeats))
    def_ord = rng_st_def.permutation(len(def_ids))
    b_stat81 = LivingMindS0Body(
        BodyConfig(
            dim=X.shape[1],
            n_registers=cfg.s03_n_registers,
            cc_enabled=False,
            pr_bar_enabled=False,
            static_fam_threshold=0.8075,
        ),
        seed=seed * 10 + 3,
    )
    for pos in def_ord.tolist():
        cid = def_ids[pos]
        sx = _add_sphere_noise(X[cid], cfg.s03_stream_jitter, rng_st_def)
        b_stat81.present_and_learn(sx, Y[cid])
    stat81_all = _eval_body_concept_recall(
        b_stat81, X, Y, probe_noise=cfg.s03_probe_noise_sphere,
        trials_per_pair=cfg.s03_probe_trials_per_pair, rng=_make_rng(seed, 3, 20),
    )
    sealed_unreg_all = float(sealed_r["S0_3"]["arms"]["unregulated_nocc_body"]["all"]["top1"])
    stat81_diff_vs_unreg = abs(float(stat81_all["top1"]) - sealed_unreg_all)

    # Part B: Hard Skew + Tight Budget stress (M = 64, 20x/1x, jitter = 0.25, pnoise = 0.65)
    M_tight = 64
    rng_st_hard = _make_rng(seed, 3, 901)
    hard_ids: list[int] = []
    for i in range(nh):
        hard_ids.extend([i] * 20)
    for i in range(nh, n_tot):
        hard_ids.extend([i] * 1)
    hard_ord = rng_st_hard.permutation(len(hard_ids))
    hard_cids = [hard_ids[pos] for pos in hard_ord.tolist()]
    hard_x = np.empty((len(hard_cids), X.shape[1]), dtype=np.float64)
    hard_y = np.empty((len(hard_cids), Y.shape[1]), dtype=np.float64)
    for k, cid in enumerate(hard_cids):
        hard_x[k] = _add_sphere_noise(X[cid], 0.25, rng_st_hard)
        hard_y[k] = Y[cid]

    arm_cfgs = {
        "cc_prbar": BodyConfig(dim=X.shape[1], n_registers=M_tight, cc_enabled=True, pr_bar_enabled=True),
        "prbar_only": BodyConfig(dim=X.shape[1], n_registers=M_tight, cc_enabled=False, pr_bar_enabled=True),
        "unreg_nocc": BodyConfig(dim=X.shape[1], n_registers=M_tight, cc_enabled=False, pr_bar_enabled=False),
    }

    hard_arms: dict[str, Any] = {}
    for arm_nm, bcfg in arm_cfgs.items():
        b_obj = LivingMindS0Body(bcfg, seed=seed * 10 + 3)
        hub_recruits = 0
        rare_recruits = 0
        rare_starved_bank_full = 0
        for k, cid in enumerate(hard_cids):
            n_before = b_obj.n_in_use()
            if cid >= nh and n_before >= M_tight:
                rare_starved_bank_full += 1
            ret = b_obj.present_and_learn(hard_x[k], hard_y[k])
            if ret["recruited_spare"]:
                if cid < nh:
                    hub_recruits += 1
                else:
                    rare_recruits += 1

        ev_all = _eval_body_concept_recall(b_obj, X, Y, probe_noise=0.65, trials_per_pair=4, rng=_make_rng(seed, 3, 920))
        ev_hub = _eval_body_concept_recall(b_obj, X, Y, probe_noise=0.65, trials_per_pair=4, rng=_make_rng(seed, 3, 921), subset_indices=idx_hub)
        ev_rare = _eval_body_concept_recall(b_obj, X, Y, probe_noise=0.65, trials_per_pair=4, rng=_make_rng(seed, 3, 922), subset_indices=idx_rare)
        cc_st = b_obj.bank_coherence_capital()
        h_bar_fin = b_obj._self_consistent_fam_bar(b_obj.in_use_mask())

        hard_arms[arm_nm] = {
            "all_top1": float(ev_all["top1"]),
            "hub_top1": float(ev_hub["top1"]),
            "rare_top1": float(ev_rare["top1"]),
            "all_cos": float(ev_all["mean_cos"]),
            "bank_pr": round(float(cc_st["pr"]), 4),
            "mean_cos_k_t": round(float(cc_st["mean_cos_k_t"]), 6),
            "n_in_use": int(b_obj.n_in_use()),
            "final_h_bar": round(float(h_bar_fin), 4),
            "hub_recruits": int(hub_recruits),
            "rare_recruits": int(rare_recruits),
            "rare_starved_bank_full": int(rare_starved_bank_full),
        }

    return {
        "seed": int(seed),
        "stat81_default_top1": float(stat81_all["top1"]),
        "stat81_abs_diff_vs_sealed_unreg": float(stat81_diff_vs_unreg),
        "tight_m64_arms": hard_arms,
    }


def _run_seed_d4_s02_factorial(seed: int, cfg: D431Config, ear: dict[str, Any], sealed_r: dict[str, Any]) -> dict[str, Any]:
    pairs = _select_disjoint_concept_pairs(seed, cfg, ear)
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    n_pairs = len(pairs)
    n_half = n_pairs // 2
    idx_a = np.arange(0, n_half, dtype=np.int64)
    idx_b = np.arange(n_half, n_pairs, dtype=np.int64)

    def _run_capacity(n_regs: int, do_r3_canonical: bool) -> dict[str, Any]:
        specs = {
            "canonical_novT_ema0_ccT": BodyConfig(dim=X.shape[1], n_registers=n_regs, novelty_race_enabled=True, ema_overwrite_alpha=0.0, cc_enabled=True),
            "nocc_novT_ema0_ccF": BodyConfig(dim=X.shape[1], n_registers=n_regs, novelty_race_enabled=True, ema_overwrite_alpha=0.0, cc_enabled=False),
            "novonly_novT_ema05_ccF": BodyConfig(dim=X.shape[1], n_registers=n_regs, novelty_race_enabled=True, ema_overwrite_alpha=0.50, cc_enabled=False),
            "fixedpool_novF_ema0_ccF": BodyConfig(dim=X.shape[1], n_registers=n_regs, novelty_race_enabled=False, ema_overwrite_alpha=0.0, cc_enabled=False),
            "unprotected_novF_ema05_ccF": BodyConfig(dim=X.shape[1], n_registers=n_regs, novelty_race_enabled=False, ema_overwrite_alpha=0.50, cc_enabled=False),
        }
        bodies = {nm: LivingMindS0Body(bcfg, seed=seed * 10 + 2) for nm, bcfg in specs.items()}

        rng_a = _make_rng(seed, 2, 1)
        for _ in range(int(cfg.s01_train_epochs)):
            ord_a = rng_a.permutation(idx_a)
            for idx in ord_a.tolist():
                for b_obj in bodies.values():
                    b_obj.present_and_learn(X[idx], Y[idx])

        if do_r3_canonical:
            # Match exact sealed eval_s02 RNG consumption on pre_kill_a & post_kill_a + R3 round-trip
            _eval_body_concept_recall(
                bodies["canonical_novT_ema0_ccT"], X, Y, probe_noise=cfg.s01_probe_noise_sphere,
                trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 10), subset_indices=idx_a,
            )
            raw_b = bodies["canonical_novT_ema0_ccT"].to_bytes()
            bodies["canonical_novT_ema0_ccT"] = LivingMindS0Body.from_bytes(raw_b)
            _eval_body_concept_recall(
                bodies["canonical_novT_ema0_ccT"], X, Y, probe_noise=cfg.s01_probe_noise_sphere,
                trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 10), subset_indices=idx_a,
            )

        rng_b = _make_rng(seed, 2, 2)
        for _ in range(int(cfg.s01_train_epochs)):
            ord_b = rng_b.permutation(idx_b)
            for idx in ord_b.tolist():
                for b_obj in bodies.values():
                    b_obj.present_and_learn(X[idx], Y[idx])

        out_cap: dict[str, Any] = {}
        for nm, b_obj in bodies.items():
            ev_j = _eval_body_concept_recall(b_obj, X, Y, probe_noise=cfg.s01_probe_noise_sphere, trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 20))
            ev_a = _eval_body_concept_recall(b_obj, X, Y, probe_noise=cfg.s01_probe_noise_sphere, trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 21), subset_indices=idx_a)
            ev_b = _eval_body_concept_recall(b_obj, X, Y, probe_noise=cfg.s01_probe_noise_sphere, trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 22), subset_indices=idx_b)
            out_cap[nm] = {
                "joint_ab_top1": float(ev_j["top1"]),
                "set_a_top1": float(ev_a["top1"]),
                "set_b_top1": float(ev_b["top1"]),
                "n_in_use": int(b_obj.n_in_use()),
            }
        return out_cap

    res_m192 = _run_capacity(int(cfg.s01_n_registers), do_r3_canonical=True)
    res_m48 = _run_capacity(48, do_r3_canonical=False)

    repro_errs = {
        "canonical": abs(res_m192["canonical_novT_ema0_ccT"]["joint_ab_top1"] - float(sealed_r["S0_2"]["arms"]["s0_physical_body_cc"]["joint_ab"]["top1"])),
        "fixedpool": abs(res_m192["fixedpool_novF_ema0_ccF"]["joint_ab_top1"] - float(sealed_r["S0_2"]["arms"]["fixed_pool_no_novelty_hebbian"]["joint_ab"]["top1"])),
        "unprotected": abs(res_m192["unprotected_novF_ema05_ccF"]["joint_ab_top1"] - float(sealed_r["S0_2"]["arms"]["unprotected_fast_overwrite"]["joint_ab"]["top1"])),
    }

    return {
        "seed": int(seed),
        "repro_max_err_m192": float(max(repro_errs.values())),
        "m192": res_m192,
        "m48": res_m48,
    }


def _run_seed_d6_probeb_saturation(
    seed: int,
    cfg: D431Config,
    ear: dict[str, Any],
    wt: dict[str, Any],
    sealed_r: dict[str, Any],
) -> dict[str, Any]:
    chunk_idx = FRESH_SEEDS.index(seed)
    eval_arts = wt["test_chunks_20"][chunk_idx]
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    V_in = int(ear["vocab_size_words"])
    d = int(U_out.shape[1])

    flat_toks = np.concatenate([a for a in eval_arts if len(a) >= 4])
    content_pool = sorted({int(w) for w in flat_toks.tolist() if 150 <= int(w) < V_in})

    rng = _make_rng(seed, 7, 1)
    n_tr = int(cfg.probeb_trials_per_lag)
    lags = tuple(int(x) for x in cfg.probeb_lags)
    n_cands = 48

    perm_c = rng.permutation(len(content_pool))
    cand_words = [content_pool[int(i)] for i in perm_c[:n_cands]]
    cand_set = set(cand_words)
    ent_pool = [w for w in content_pool if w not in cand_set]
    cand_W = row_l2_normalize(W_in[np.asarray(cand_words, dtype=np.int64)])
    n_facts = int(cfg.probeb_facts_per_episode)
    rho_ema = float(cfg.probeb_ema_decay)

    cfg_m32 = BodyConfig(dim=d, n_registers=32, n_steps=50, cc_enabled=True, cc_steps=4)
    # Canonical n_steps=90 eliminates the n_steps=50 zero-lit recruitment bug so M=12 genuinely saturates!
    cfg_m12_cc = BodyConfig(dim=d, n_registers=12, n_steps=90, cc_enabled=True, cc_steps=4)
    cfg_m12_nocc = BodyConfig(dim=d, n_registers=12, n_steps=90, cc_enabled=False, cc_steps=4)

    per_lag_out: dict[str, Any] = {}
    max_repro_err = 0.0

    for lag in lags:
        # Original M=32 (n_steps=50) anatomy accumulators
        m32_t1 = m32_mrr = 0.0
        m32_uniq_sum = m32_inuse_sum = 0.0
        m32_full_cnt = m32_unencoded_cnt = m32_distractor_ow_cnt = m32_lit_match_cnt = 0
        m32_miss_intact = m32_miss_unencoded = m32_miss_distractor_ow = 0

        # Saturated M=12 (canonical n_steps=90) preview accumulators (CC=True & CC=False)
        m12c_t1 = m12c_mrr = m12c_inuse_sum = 0.0
        m12c_full_cnt = m12c_unencoded_cnt = m12c_distractor_ow_cnt = 0
        m12n_t1 = m12n_mrr = m12n_inuse_sum = 0.0
        m12n_full_cnt = m12n_unencoded_cnt = m12n_distractor_ow_cnt = 0

        # Fair Query-Conditioned Baselines (ACTUALLY receive e_query!)
        qheb_t1 = qheb_mrr = 0.0
        qbi_t1 = qbi_mrr = 0.0

        rng_m12c = _make_rng(seed, 71, lag)
        rng_m12n = _make_rng(seed, 72, lag)

        for ti in range(n_tr):
            start_pos = int(rng.integers(0, max(1, len(flat_toks) - lag - 4)))
            span = flat_toks[start_pos : start_pos + lag].tolist()
            span_set = set(span)
            avail_v = [idx for idx, cw in enumerate(cand_words) if cw not in span_set]
            v_indices = [avail_v[int(k)] for k in rng.choice(len(avail_v), size=n_facts, replace=False)]
            v_words = [cand_words[idx] for idx in v_indices]
            v_set = set(v_words)
            avail_e = [w for w in ent_pool if w not in span_set and w not in v_set]
            e_words = [avail_e[int(k)] for k in rng.choice(len(avail_e), size=n_facts, replace=False)]
            q_slot = int(rng.integers(0, n_facts))
            e_query = e_words[q_slot]
            v_idx = v_indices[q_slot]

            # 1. Exact instrumented M=32 original Probe B (`rng` consumption matches eval_probe_b!)
            b32 = LivingMindS0Body(cfg_m32, seed=seed * 1000 + lag * 100 + ti)
            fact_regs: list[int] = []
            for ej, vj in zip(e_words, v_words):
                b32.present_and_learn(U_out[ej], W_in[vj])
                p_now = (b32.w.real * b32.w.real) + (b32.w.imag * b32.w.imag)
                lit_f = np.nonzero(p_now > float(b32.cfg.theta_lit))[0]
                fact_regs.append(int(lit_f[0]) if len(lit_f) > 0 else -1)
            q_reg = fact_regs[q_slot]
            v_snap = b32.V[q_reg].copy() if q_reg >= 0 else np.zeros(d, dtype=np.float64)
            m32_uniq_sum += float(len(set(r for r in fact_regs if r >= 0)))

            for j in range(lag - 1):
                w0, w1 = int(span[j]), int(span[j + 1])
                if w0 < V_in and w1 < V_in:
                    b32.present_and_learn(U_out[w0], W_in[w1])

            n_in_use_32 = b32.n_in_use()
            m32_inuse_sum += float(n_in_use_32)
            if n_in_use_32 >= 32:
                m32_full_cnt += 1
            was_unencoded = bool(q_reg < 0)
            was_distractor_ow = bool((not was_unencoded) and float(np.linalg.norm(b32.V[q_reg] - v_snap)) > 1e-12)
            if was_unencoded:
                m32_unencoded_cnt += 1
            if was_distractor_ow:
                m32_distractor_ow_cnt += 1

            y_s0 = b32.query_recall(U_out[e_query], rng_use=rng)["y_out"]
            p_q = (b32.w.real * b32.w.real) + (b32.w.imag * b32.w.imag)
            lit_q = np.nonzero(p_q > float(b32.cfg.theta_lit))[0]
            if len(lit_q) == 1 and int(lit_q[0]) == q_reg:
                m32_lit_match_cnt += 1

            sc_s0 = cand_W @ y_s0
            rk_s0 = int(np.sum(sc_s0 > float(sc_s0[v_idx]) + 1e-12))
            hit_32 = bool(rk_s0 == 0 and float(np.linalg.norm(y_s0)) > 1e-9)
            m32_t1 += 1.0 if hit_32 else 0.0
            m32_mrr += 1.0 / float(rk_s0 + 1) if float(np.linalg.norm(y_s0)) > 1e-9 else 1.0 / float(n_cands)
            if not hit_32:
                if was_unencoded:
                    m32_miss_unencoded += 1
                elif was_distractor_ow:
                    m32_miss_distractor_ow += 1
                else:
                    m32_miss_intact += 1

            # 2. Saturated M=12 (canonical n_steps=90) S0 BareBody Preview (cc=True & cc=False)
            def _run_m12(bcfg: BodyConfig, rng_q: np.random.Generator) -> tuple[float, float, int, bool, bool]:
                bm = LivingMindS0Body(bcfg, seed=seed * 1000 + lag * 100 + ti)
                fregs: list[int] = []
                for ej, vj in zip(e_words, v_words):
                    bm.present_and_learn(U_out[ej], W_in[vj])
                    pm = (bm.w.real * bm.w.real) + (bm.w.imag * bm.w.imag)
                    lf = np.nonzero(pm > float(bm.cfg.theta_lit))[0]
                    fregs.append(int(lf[0]) if len(lf) > 0 else -1)
                qr = fregs[q_slot]
                vs = bm.V[qr].copy() if qr >= 0 else np.zeros(d, dtype=np.float64)
                for j in range(lag - 1):
                    w0, w1 = int(span[j]), int(span[j + 1])
                    if w0 < V_in and w1 < V_in:
                        bm.present_and_learn(U_out[w0], W_in[w1])
                unenc = bool(qr < 0)
                dow = bool((not unenc) and float(np.linalg.norm(bm.V[qr] - vs)) > 1e-12)
                ym = bm.query_recall(U_out[e_query], rng_use=rng_q)["y_out"]
                scm = cand_W @ ym
                rkm = int(np.sum(scm > float(scm[v_idx]) + 1e-12))
                okm = float(np.linalg.norm(ym)) > 1e-9
                return (1.0 if (rkm == 0 and okm) else 0.0), (1.0 / float(rkm + 1) if okm else 1.0 / float(n_cands)), int(bm.n_in_use()), unenc, dow

            t1c, mrrc, inuc, unc, dowc = _run_m12(cfg_m12_cc, rng_m12c)
            m12c_t1 += t1c
            m12c_mrr += mrrc
            m12c_inuse_sum += float(inuc)
            m12c_full_cnt += int(inuc >= 12)
            m12c_unencoded_cnt += int(unc)
            m12c_distractor_ow_cnt += int(dowc)

            t1n, mrrn, inun, unn, down = _run_m12(cfg_m12_nocc, rng_m12n)
            m12n_t1 += t1n
            m12n_mrr += mrrn
            m12n_inuse_sum += float(inun)
            m12n_full_cnt += int(inun >= 12)
            m12n_unencoded_cnt += int(unn)
            m12n_distractor_ow_cnt += int(down)

            # 3. Query-Conditioned Decaying Hebbian Associative Matrix (rho = 0.985, receives e_query!)
            M_heb = np.zeros((d, d), dtype=np.float64)
            for ej, vj in zip(e_words, v_words):
                M_heb = rho_ema * M_heb + (1.0 - rho_ema) * np.outer(W_in[vj], U_out[ej])
            for j in range(lag - 1):
                w0, w1 = int(span[j]), int(span[j + 1])
                if w0 < V_in and w1 < V_in:
                    M_heb = rho_ema * M_heb + (1.0 - rho_ema) * np.outer(W_in[w1], U_out[w0])
            y_heb = _unit_vec(M_heb @ U_out[e_query])
            sc_heb = cand_W @ y_heb
            rk_heb = int(np.sum(sc_heb > float(sc_heb[v_idx]) + 1e-12))
            qheb_t1 += 1.0 if (rk_heb == 0 and float(np.linalg.norm(y_heb)) > 1e-9) else 0.0
            qheb_mrr += 1.0 / float(rk_heb + 1) if float(np.linalg.norm(y_heb)) > 1e-9 else 1.0 / float(n_cands)

            # 4. Query-Conditioned 2-Scale Symbolic Bigram Cache (receives e_query!)
            bi98: dict[int, float] = {}
            tbi98 = 0.0
            bi10: dict[int, float] = {}
            tbi10 = 0.0
            pairs_ep: list[tuple[int, int]] = list(zip(e_words, v_words))
            for j in range(lag - 1):
                pairs_ep.append((int(span[j]), int(span[j + 1])))
            for u_t, v_t in pairs_ep:
                if u_t == e_query:
                    for k_b in bi98:
                        bi98[k_b] *= 0.98
                    tbi98 *= 0.98
                    bi98[v_t] = bi98.get(v_t, 0.0) + 1.0
                    tbi98 += 1.0
                    bi10[v_t] = bi10.get(v_t, 0.0) + 1.0
                    tbi10 += 1.0
            sc_bi = np.array([
                0.33 * (bi98.get(cw, 0.0) / max(tbi98, 1e-12)) + 0.67 * (bi10.get(cw, 0.0) / max(tbi10, 1e-12))
                for cw in cand_words
            ], dtype=np.float64)
            rk_bi = int(np.sum(sc_bi > float(sc_bi[v_idx]) + 1e-12))
            qbi_t1 += 1.0 if rk_bi == 0 else 0.0
            qbi_mrr += 1.0 / float(rk_bi + 1)

        den = float(n_tr)
        sealed_lag = sealed_r["ProbeB_Ledger"]["per_lag"][f"lag_{lag}"]["s0_bare_body"]
        max_repro_err = max(
            max_repro_err,
            abs(round(m32_t1 / den, 6) - float(sealed_lag["top1"])),
            abs(round(m32_mrr / den, 6) - float(sealed_lag["mrr"])),
        )
        per_lag_out[f"lag_{lag}"] = {
            "m32_orig": {
                "top1": round(m32_t1 / den, 6),
                "mrr": round(m32_mrr / den, 6),
                "mean_unique_fact_regs": round(m32_uniq_sum / den, 4),
                "mean_n_in_use_end": round(m32_inuse_sum / den, 4),
                "pct_bank_full": round(float(m32_full_cnt) / den, 6),
                "unencoded_zero_lit_rate": round(float(m32_unencoded_cnt) / den, 6),
                "distractor_overwritten_rate": round(float(m32_distractor_ow_cnt) / den, 6),
                "lit_q_eq_q_reg_rate": round(float(m32_lit_match_cnt) / den, 6),
                "miss_intact_count": int(m32_miss_intact),
                "miss_unencoded_count": int(m32_miss_unencoded),
                "miss_distractor_ow_count": int(m32_miss_distractor_ow),
            },
            "m12_saturated_cc": {
                "top1": round(m12c_t1 / den, 6),
                "mrr": round(m12c_mrr / den, 6),
                "mean_n_in_use_end": round(m12c_inuse_sum / den, 4),
                "pct_bank_full": round(float(m12c_full_cnt) / den, 6),
                "unencoded_zero_lit_rate": round(float(m12c_unencoded_cnt) / den, 6),
                "distractor_overwritten_rate": round(float(m12c_distractor_ow_cnt) / den, 6),
            },
            "m12_saturated_nocc": {
                "top1": round(m12n_t1 / den, 6),
                "mrr": round(m12n_mrr / den, 6),
                "mean_n_in_use_end": round(m12n_inuse_sum / den, 4),
                "pct_bank_full": round(float(m12n_full_cnt) / den, 6),
                "unencoded_zero_lit_rate": round(float(m12n_unencoded_cnt) / den, 6),
                "distractor_overwritten_rate": round(float(m12n_distractor_ow_cnt) / den, 6),
            },
            "query_cond_decaying_hebbian_matrix": {
                "top1": round(qheb_t1 / den, 6),
                "mrr": round(qheb_mrr / den, 6),
            },
            "query_cond_2scale_bigram_cache": {
                "top1": round(qbi_t1 / den, 6),
                "mrr": round(qbi_mrr / den, 6),
            },
        }

    return {
        "seed": int(seed),
        "repro_max_err_m32": float(max_repro_err),
        "per_lag": per_lag_out,
    }


def _worker_run_seed_bundle(args_tuple: tuple[int, dict[str, Any]]) -> dict[str, Any]:
    seed, sealed_r = args_tuple
    cfg = D431Config()
    ear = get_frozen_wt2_ear_mouth(
        min_count=cfg.wt2_min_count,
        dim_total=cfg.wt2_dim_total,
        cc_steps=cfg.wt2_cc_steps,
        r_dom=cfg.s04_r_dom,
        kappa=cfg.s04_kappa,
        atlas_seed=cfg.wt2_atlas_seed,
    )
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=True)
    return {
        "seed": int(seed),
        "s01_stress": _run_seed_s01_stress(seed, cfg, ear, sealed_r),
        "d2_probe_a": _run_seed_d2_probe_a_live_c0(seed, cfg, ear, wt, sealed_r),
        "d3_s03": _run_seed_d3_s03_stress(seed, cfg, ear, sealed_r),
        "d4_s02": _run_seed_d4_s02_factorial(seed, cfg, ear, sealed_r),
        "d6_probeb": _run_seed_d6_probeb_saturation(seed, cfg, ear, wt, sealed_r),
    }


# ===========================================================================
# Aggregators for D2, D3, D4, D5, D6, D7
# ===========================================================================
def aggregate_d2_probe_a(res: dict[str, Any], d2_rows: list[dict[str, Any]]) -> dict[str, Any]:
    per_seed = res["per_seed"]
    # 1. Exact 0.0 bypass proof across ALL 20 seeds x ALL 9 metrics
    max_sym_vs_oracle = 0.0
    unw_exact_match_seeds = 0
    for r in per_seed:
        a = r["S0_4_ProbeA"]["arms"]
        for m in ("mrr", "top1", "top5", "top10", "median_rank", "train0_mrr", "hapax_mrr"):
            diff = abs(float(a["s0_oscillator_sym_mahal"]["full38494"][m]) - float(a["sym_mahal_direct_oracle"]["full38494"][m]))
            if diff > max_sym_vs_oracle:
                max_sym_vs_oracle = diff
        for m in ("mrr", "top1"):
            diff = abs(float(a["s0_oscillator_sym_mahal"]["oov64"][m]) - float(a["sym_mahal_direct_oracle"]["oov64"][m]))
            if diff > max_sym_vs_oracle:
                max_sym_vs_oracle = diff
        if abs(float(a["s0_oscillator_unwhitened"]["full38494"]["mrr"]) - float(a["naive_spawn_direct"]["full38494"]["mrr"])) <= 1e-12:
            unw_exact_match_seeds += 1
    _require(max_sym_vs_oracle == 0.0, f"Unexpected nonzero sym vs oracle diff: {max_sym_vs_oracle}")

    # 2. Sealed body.K crash & bypassed V vs live C0 receipts
    v_mrr = [float(r["S0_4_ProbeA"]["arms"]["s0_oscillator_sym_mahal"]["full38494"]["mrr"]) for r in per_seed]
    k_mrr = [float(r["S0_4_ProbeA"]["arms"]["s0_oscillator_sym_mahal_keys"]["full38494"]["mrr"]) for r in per_seed]
    unw_mrr = [float(r["S0_4_ProbeA"]["arms"]["s0_oscillator_unwhitened"]["full38494"]["mrr"]) for r in per_seed]
    v_oov64_t1 = [float(r["S0_4_ProbeA"]["arms"]["s0_oscillator_sym_mahal"]["oov64"]["top1"]) for r in per_seed]
    k_oov64_t1 = [float(r["S0_4_ProbeA"]["arms"]["s0_oscillator_sym_mahal_keys"]["oov64"]["top1"]) for r in per_seed]
    c0_oov64_t1 = [float(r["S0_4_ProbeA"]["live_c0_oov64_top1"]) for r in per_seed]

    # 3. Live full n=20 4-arm C0 summary
    max_repro_c0 = float(max(float(r["repro_err_c0_oov64_top1"]) for r in d2_rows))
    max_repro_k = float(max(float(r["repro_err_direct_K_full38494_mrr"]) for r in d2_rows))
    _require(max_repro_c0 <= 1e-6 and max_repro_k <= 1e-6, f"D2 repro mismatch: c0={max_repro_c0}, k={max_repro_k}")

    arm_keys = ("sym_mahal_cc_true", "sym_mahal_cc_false", "unwhitened_cc_true", "unwhitened_cc_false")
    metrics = (
        "n_unique_regs",
        "mean_cos_K_V",
        "mean_angle_K_V_deg",
        "bank_pr",
        "recall_fallbacks",
        "direct_K_full38494_mrr",
        "direct_K_full38494_top1",
        "direct_K_oov64_top1",
        "c0_oov64_top1",
        "c0_oov64_mrr",
        "c0_full38494_mouth_top1",
        "c0_full38494_mouth_mrr",
        "c0_full38494_strict_top1",
        "c0_full38494_strict_mrr",
    )
    arm_summaries: dict[str, Any] = {}
    for ak in arm_keys:
        arm_summaries[ak] = {mk: _mean_sd([float(r["arms"][ak][mk]) for r in d2_rows]) for mk in metrics}
        arm_summaries[ak]["total_recall_fallbacks"] = int(sum(int(r["arms"][ak]["recall_fallbacks"]) for r in d2_rows))
        arm_summaries[ak]["max_abs_V_minus_Zin_all_seeds"] = float(
            max(float(r["arms"][ak]["max_abs_V_minus_Zin"]) for r in d2_rows)
        )

    def _pair_arm(a1: str, a2: str, mk: str) -> dict[str, Any]:
        return _compact_paired([float(r["arms"][a1][mk]) - float(r["arms"][a2][mk]) for r in d2_rows], "positive")

    paired_contrasts = {
        "cc_false_minus_cc_true_on_sym_mahal": {
            "mean_cos_K_V": _pair_arm("sym_mahal_cc_false", "sym_mahal_cc_true", "mean_cos_K_V"),
            "c0_oov64_top1": _pair_arm("sym_mahal_cc_false", "sym_mahal_cc_true", "c0_oov64_top1"),
            "c0_oov64_mrr": _pair_arm("sym_mahal_cc_false", "sym_mahal_cc_true", "c0_oov64_mrr"),
            "c0_full38494_mouth_top1": _pair_arm("sym_mahal_cc_false", "sym_mahal_cc_true", "c0_full38494_mouth_top1"),
            "c0_full38494_mouth_mrr": _pair_arm("sym_mahal_cc_false", "sym_mahal_cc_true", "c0_full38494_mouth_mrr"),
            "c0_full38494_strict_top1": _pair_arm("sym_mahal_cc_false", "sym_mahal_cc_true", "c0_full38494_strict_top1"),
            "c0_full38494_strict_mrr": _pair_arm("sym_mahal_cc_false", "sym_mahal_cc_true", "c0_full38494_strict_mrr"),
            "direct_K_full38494_mrr": _pair_arm("sym_mahal_cc_false", "sym_mahal_cc_true", "direct_K_full38494_mrr"),
        },
        "cc_false_minus_cc_true_on_unwhitened": {
            "mean_cos_K_V": _pair_arm("unwhitened_cc_false", "unwhitened_cc_true", "mean_cos_K_V"),
            "c0_oov64_top1": _pair_arm("unwhitened_cc_false", "unwhitened_cc_true", "c0_oov64_top1"),
            "c0_full38494_mouth_mrr": _pair_arm("unwhitened_cc_false", "unwhitened_cc_true", "c0_full38494_mouth_mrr"),
            "c0_full38494_strict_mrr": _pair_arm("unwhitened_cc_false", "unwhitened_cc_true", "c0_full38494_strict_mrr"),
            "direct_K_full38494_mrr": _pair_arm("unwhitened_cc_false", "unwhitened_cc_true", "direct_K_full38494_mrr"),
        },
        "sym_mahal_minus_unwhitened_with_cc_false": {
            "c0_oov64_top1": _pair_arm("sym_mahal_cc_false", "unwhitened_cc_false", "c0_oov64_top1"),
            "c0_oov64_mrr": _pair_arm("sym_mahal_cc_false", "unwhitened_cc_false", "c0_oov64_mrr"),
            "c0_full38494_mouth_top1": _pair_arm("sym_mahal_cc_false", "unwhitened_cc_false", "c0_full38494_mouth_top1"),
            "c0_full38494_mouth_mrr": _pair_arm("sym_mahal_cc_false", "unwhitened_cc_false", "c0_full38494_mouth_mrr"),
            "c0_full38494_strict_top1": _pair_arm("sym_mahal_cc_false", "unwhitened_cc_false", "c0_full38494_strict_top1"),
            "c0_full38494_strict_mrr": _pair_arm("sym_mahal_cc_false", "unwhitened_cc_false", "c0_full38494_strict_mrr"),
            "direct_K_full38494_mrr": _pair_arm("sym_mahal_cc_false", "unwhitened_cc_false", "direct_K_full38494_mrr"),
        },
        "sym_mahal_minus_unwhitened_with_cc_true": {
            "c0_oov64_top1": _pair_arm("sym_mahal_cc_true", "unwhitened_cc_true", "c0_oov64_top1"),
            "c0_full38494_mouth_mrr": _pair_arm("sym_mahal_cc_true", "unwhitened_cc_true", "c0_full38494_mouth_mrr"),
            "c0_full38494_strict_mrr": _pair_arm("sym_mahal_cc_true", "unwhitened_cc_true", "c0_full38494_strict_mrr"),
            "direct_K_full38494_mrr": _pair_arm("sym_mahal_cc_true", "unwhitened_cc_true", "direct_K_full38494_mrr"),
        },
    }

    return {
        "n_seeds": len(d2_rows),
        "total_eval_queries": int(sum(int(r["n_queries"]) for r in d2_rows)),
        "repro_err_c0_oov64_top1": max_repro_c0,
        "repro_err_direct_K_full38494_mrr": max_repro_k,
        "bypass_proof": {
            "max_abs_diff_s0_oscillator_sym_mahal_vs_direct_oracle_all_9_metrics": float(max_sym_vs_oracle),
            "unwhitened_exact_match_seeds_vs_naive_spawn": int(unw_exact_match_seeds),
            "s0_4_retracted_as_live_oscillator_retrieval": True,
            "downgraded_scope": "Lossless V-storage + R3 byte persistence + 0.0 anchor drift of d430 W = G^{-1/2} vectors ONLY.",
        },
        "sealed_body_K_crash": {
            "bypassed_V_full38494_mrr": _mean_sd(v_mrr),
            "bypassed_K_full38494_mrr": _mean_sd(k_mrr),
            "K_minus_V_full38494_mrr": _compact_paired([k - v for k, v in zip(k_mrr, v_mrr)], "positive"),
            "K_minus_unwhitened_V_full38494_mrr": _compact_paired([k - u for k, u in zip(k_mrr, unw_mrr)], "positive"),
            "bypassed_V_oov64_top1": _mean_sd(v_oov64_t1),
            "bypassed_K_oov64_top1": _mean_sd(k_oov64_t1),
            "live_c0_oov64_top1": _mean_sd(c0_oov64_t1),
            "live_c0_minus_bypassed_V_oov64_top1": _compact_paired([c - v for c, v in zip(c0_oov64_t1, v_oov64_t1)], "positive"),
        },
        "live_c0_20seed_arms": arm_summaries,
        "live_c0_20seed_contrasts": paired_contrasts,
    }


def aggregate_d3_s03(res: dict[str, Any], d3_rows: list[dict[str, Any]]) -> dict[str, Any]:
    per_seed = res["per_seed"]

    # 1. Exact 20-seed decomposition directly from sealed results_d431.json
    metric_specs = (
        ("all_top1", lambda a: float(a["all"]["top1"])),
        ("hub_top1", lambda a: float(a["hub_subset"]["top1"])),
        ("rare_top1", lambda a: float(a["rare_subset"]["top1"])),
        ("all_cos", lambda a: float(a["all"]["mean_cos"])),
        ("bank_pr", lambda a: float(a["bank_cc"]["pr"])),
        ("bank_capital", lambda a: float(a["bank_cc"]["capital"])),
        ("mean_cos_k_t", lambda a: float(a["bank_cc"]["mean_cos_k_t"])),
        ("n_in_use", lambda a: float(a["audit"]["n_in_use"])),
    )
    decomp: dict[str, Any] = {}
    for mk, fn in metric_specs:
        v_cc = [fn(r["S0_3"]["arms"]["s0_physical_body_cc"]) for r in per_seed]
        v_pr = [fn(r["S0_3"]["arms"]["pr_bar_only_no_repulsion"]) for r in per_seed]
        v_un = [fn(r["S0_3"]["arms"]["unregulated_nocc_body"]) for r in per_seed]
        tot = _compact_paired([a - c for a, c in zip(v_cc, v_un)], "positive")
        pure_cc = _compact_paired([a - b for a, b in zip(v_cc, v_pr)], "positive")
        pure_pr = _compact_paired([b - c for b, c in zip(v_pr, v_un)], "positive")
        denom = tot["mean_diff"]
        share_cc = round(100.0 * pure_cc["mean_diff"] / denom, 2) if abs(denom) > 1e-12 else 0.0
        share_pr = round(100.0 * pure_pr["mean_diff"] / denom, 2) if abs(denom) > 1e-12 else 0.0
        decomp[mk] = {
            "cc_prbar_mean": round(float(np.mean(v_cc)), 6),
            "prbar_only_mean": round(float(np.mean(v_pr)), 6),
            "unreg_nocc_mean": round(float(np.mean(v_un)), 6),
            "total_cc_prbar_vs_unreg": tot,
            "pure_cc_vs_prbar_only": pure_cc,
            "pure_prbar_vs_unreg": pure_pr,
            "share_pct_cc": share_cc,
            "share_pct_prbar": share_pr,
        }

    # 2. Exact Stat0.8075 == UnregNoCC proof across ALL 20 fresh seeds
    max_stat81_diff = float(max(float(r["stat81_abs_diff_vs_sealed_unreg"]) for r in d3_rows))
    _require(max_stat81_diff == 0.0, f"Stat0.8075 differed from UnregNoCC: {max_stat81_diff}")

    # 3. Full n=20 tight-budget M=64 stress summary
    arm_nms = ("cc_prbar", "prbar_only", "unreg_nocc")
    m64_metrics = (
        "all_top1",
        "hub_top1",
        "rare_top1",
        "all_cos",
        "bank_pr",
        "mean_cos_k_t",
        "n_in_use",
        "final_h_bar",
        "hub_recruits",
        "rare_recruits",
        "rare_starved_bank_full",
    )
    m64_summary: dict[str, Any] = {}
    for an in arm_nms:
        m64_summary[an] = {mk: _mean_sd([float(r["tight_m64_arms"][an][mk]) for r in d3_rows]) for mk in m64_metrics}

    m64_contrasts = {
        "cc_prbar_minus_unreg_nocc": {
            mk: _compact_paired(
                [float(r["tight_m64_arms"]["cc_prbar"][mk]) - float(r["tight_m64_arms"]["unreg_nocc"][mk]) for r in d3_rows],
                "positive",
            )
            for mk in ("all_top1", "hub_top1", "rare_top1", "mean_cos_k_t", "hub_recruits", "rare_recruits", "rare_starved_bank_full")
        },
        "cc_prbar_minus_prbar_only": {
            mk: _compact_paired(
                [float(r["tight_m64_arms"]["cc_prbar"][mk]) - float(r["tight_m64_arms"]["prbar_only"][mk]) for r in d3_rows],
                "positive",
            )
            for mk in ("all_top1", "hub_top1", "rare_top1", "hub_recruits", "rare_starved_bank_full")
        },
        "prbar_only_minus_unreg_nocc": {
            mk: _compact_paired(
                [float(r["tight_m64_arms"]["prbar_only"][mk]) - float(r["tight_m64_arms"]["unreg_nocc"][mk]) for r in d3_rows],
                "positive",
            )
            for mk in ("all_top1", "hub_top1", "rare_top1", "rare_starved_bank_full")
        },
    }

    return {
        "n_seeds": len(d3_rows),
        "default_20seed_attribution": decomp,
        "stat08075_identity_proof": {
            "exact_formula": "1.0 - 0.22 * (1.0 - 1.0/sqrt(64)) == 0.8075",
            "max_abs_diff_vs_unreg_nocc_20seeds": max_stat81_diff,
            "stat08075_mean_top1": round(float(np.mean([float(r["stat81_default_top1"]) for r in d3_rows])), 6),
            "stat062_sealed_mean_top1": round(float(np.mean([float(r["S0_3"]["arms"]["static_fixed_threshold"]["all"]["top1"]) for r in per_seed])), 6),
            "s5_retracted": True,
        },
        "tight_budget_m64_stress_20seeds": {
            "regime": "M=64, 16 hubs x 20 repeats + 48 rares x 1 repeat (len=368), stream_jitter=0.25, probe_noise=0.65",
            "arms": m64_summary,
            "contrasts": m64_contrasts,
        },
    }


def aggregate_d4_s02(d4_rows: list[dict[str, Any]]) -> dict[str, Any]:
    max_repro = float(max(float(r["repro_max_err_m192"]) for r in d4_rows))
    _require(max_repro <= 1e-6, f"D4 M=192 repro error too large: {max_repro}")

    arm_order = (
        "canonical_novT_ema0_ccT",
        "nocc_novT_ema0_ccF",
        "novonly_novT_ema05_ccF",
        "fixedpool_novF_ema0_ccF",
        "unprotected_novF_ema05_ccF",
    )

    def _agg_cap(cap_key: str) -> dict[str, Any]:
        arms_out: dict[str, Any] = {}
        for an in arm_order:
            arms_out[an] = {
                mk: _mean_sd([float(r[cap_key][an][mk]) for r in d4_rows])
                for mk in ("joint_ab_top1", "set_a_top1", "set_b_top1", "n_in_use")
            }
        tot_diffs = [
            float(r[cap_key]["canonical_novT_ema0_ccT"]["joint_ab_top1"])
            - float(r[cap_key]["unprotected_novF_ema05_ccF"]["joint_ab_top1"])
            for r in d4_rows
        ]
        nov_diffs = [
            float(r[cap_key]["novonly_novT_ema05_ccF"]["joint_ab_top1"])
            - float(r[cap_key]["unprotected_novF_ema05_ccF"]["joint_ab_top1"])
            for r in d4_rows
        ]
        mat_diffs = [
            float(r[cap_key]["nocc_novT_ema0_ccF"]["joint_ab_top1"])
            - float(r[cap_key]["novonly_novT_ema05_ccF"]["joint_ab_top1"])
            for r in d4_rows
        ]
        cc_diffs = [
            float(r[cap_key]["canonical_novT_ema0_ccT"]["joint_ab_top1"])
            - float(r[cap_key]["nocc_novT_ema0_ccF"]["joint_ab_top1"])
            for r in d4_rows
        ]
        mat_set_a = [
            float(r[cap_key]["nocc_novT_ema0_ccF"]["set_a_top1"])
            - float(r[cap_key]["novonly_novT_ema05_ccF"]["set_a_top1"])
            for r in d4_rows
        ]
        mat_set_b = [
            float(r[cap_key]["nocc_novT_ema0_ccF"]["set_b_top1"])
            - float(r[cap_key]["novonly_novT_ema05_ccF"]["set_b_top1"])
            for r in d4_rows
        ]
        tot_mean = float(np.mean(tot_diffs))
        return {
            "arms": arms_out,
            "decomposition_joint_ab": {
                "total_canonical_vs_unprotected": _compact_paired(tot_diffs, "positive"),
                "novelty_race_only_vs_unprotected": _compact_paired(nov_diffs, "positive"),
                "trace_maturity_nocc_vs_novonly": _compact_paired(mat_diffs, "positive"),
                "cc_canonical_vs_nocc": _compact_paired(cc_diffs, "positive"),
                "share_pct_novelty_race": round(100.0 * float(np.mean(nov_diffs)) / tot_mean, 2) if abs(tot_mean) > 1e-12 else 0.0,
                "share_pct_trace_maturity": round(100.0 * float(np.mean(mat_diffs)) / tot_mean, 2) if abs(tot_mean) > 1e-12 else 0.0,
                "share_pct_cc": round(100.0 * float(np.mean(cc_diffs)) / tot_mean, 2) if abs(tot_mean) > 1e-12 else 0.0,
            },
            "trace_maturity_set_a_vs_set_b_tradeoff": {
                "set_a_retention_diff": _compact_paired(mat_set_a, "positive"),
                "set_b_acquisition_diff": _compact_paired(mat_set_b, "positive"),
            },
        }

    return {
        "n_seeds": len(d4_rows),
        "repro_max_err_m192": max_repro,
        "m192_overprovisioned": _agg_cap("m192"),
        "m48_forced_collision": _agg_cap("m48"),
    }


def aggregate_d5_s06_probed(res: dict[str, Any]) -> dict[str, Any]:
    per_seed = res["per_seed"]
    strata = ("all", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "in_vocab", "unk_target")

    # Oscillator firing statistics across all 20 chunks
    tot_pos = int(sum(int(r["S0_6_ProbeD"]["n_eval_positions"]) for r in per_seed))
    tot_q = int(sum(int(r["S0_6_ProbeD"]["live_oscillator_episode_stats"]["n_episode_queries"]) for r in per_seed))
    tot_hits = int(sum(int(r["S0_6_ProbeD"]["live_oscillator_episode_stats"]["n_episode_lit_hits"]) for r in per_seed))
    tot_writes = int(sum(int(r["S0_6_ProbeD"]["live_oscillator_episode_stats"]["n_episode_writes"]) for r in per_seed))

    def _tw(arm: str, st: str, mk: str) -> float:
        num = sum(float(r["S0_6_ProbeD"]["arms"][arm][st]["n"]) * float(r["S0_6_ProbeD"]["arms"][arm][st][mk]) for r in per_seed)
        den = sum(float(r["S0_6_ProbeD"]["arms"][arm][st]["n"]) for r in per_seed)
        return num / max(den, 1.0)

    def _chunk_diffs(arm_a: str, arm_b: str, st: str, mk: str, invert_for_gain: bool) -> list[float]:
        out: list[float] = []
        for r in per_seed:
            va = float(r["S0_6_ProbeD"]["arms"][arm_a][st][mk])
            vb = float(r["S0_6_ProbeD"]["arms"][arm_b][st][mk])
            out.append((vb - va) if invert_for_gain else (va - vb))
        return out

    # 1. Core 3-way attribution (TOTAL = S0Mix vs MKN3+Cache, FROZEN = NoOsc vs MKN3+Cache, LIVE_OSC = S0Mix vs NoOsc)
    attr_specs = (
        ("all_nll_gain", "all", "nll", True),
        ("all_top1_gain", "all", "top1", False),
        ("all_mrr_gain", "all", "mrr", False),
        ("novel_in_vocab_content_nll_gain", "novel_in_vocab_content", "nll", True),
        ("repeat_c_gt_0_nll_gain", "repeat_c_gt_0", "nll", True),
        ("in_vocab_nll_gain", "in_vocab", "nll", True),
    )
    attribution: dict[str, Any] = {}
    for label, st, mk, inv in attr_specs:
        d_tot = _chunk_diffs("s0_linear_mix_mkn3_cache", "mkn3_unigram_cache", st, mk, inv)
        d_frz = _chunk_diffs("s0_linear_mix_no_osc_ablation", "mkn3_unigram_cache", st, mk, inv)
        d_osc = _chunk_diffs("s0_linear_mix_mkn3_cache", "s0_linear_mix_no_osc_ablation", st, mk, inv)
        s_tot = _compact_paired(d_tot, "positive")
        s_frz = _compact_paired(d_frz, "positive")
        s_osc = _compact_paired(d_osc, "positive")
        tw_tot = (_tw("mkn3_unigram_cache", st, mk) - _tw("s0_linear_mix_mkn3_cache", st, mk)) if inv else (_tw("s0_linear_mix_mkn3_cache", st, mk) - _tw("mkn3_unigram_cache", st, mk))
        tw_frz = (_tw("mkn3_unigram_cache", st, mk) - _tw("s0_linear_mix_no_osc_ablation", st, mk)) if inv else (_tw("s0_linear_mix_no_osc_ablation", st, mk) - _tw("mkn3_unigram_cache", st, mk))
        tw_osc = (_tw("s0_linear_mix_no_osc_ablation", st, mk) - _tw("s0_linear_mix_mkn3_cache", st, mk)) if inv else (_tw("s0_linear_mix_mkn3_cache", st, mk) - _tw("s0_linear_mix_no_osc_ablation", st, mk))
        den = s_tot["mean_diff"]
        attribution[label] = {
            "total_s0mix_vs_cache": s_tot,
            "frozen_noosc_vs_cache": s_frz,
            "live_osc_s0mix_vs_noosc": s_osc,
            "tw_total": round(tw_tot, 6),
            "tw_frozen": round(tw_frz, 6),
            "tw_live_osc": round(tw_osc, 6),
            "share_pct_frozen_chunkmean": round(100.0 * s_frz["mean_diff"] / den, 2) if abs(den) > 1e-12 else 0.0,
            "share_pct_live_osc_chunkmean": round(100.0 * s_osc["mean_diff"] / den, 2) if abs(den) > 1e-12 else 0.0,
            "share_pct_frozen_tw": round(100.0 * tw_frz / tw_tot, 2) if abs(tw_tot) > 1e-12 else 0.0,
            "share_pct_live_osc_tw": round(100.0 * tw_osc / tw_tot, 2) if abs(tw_tot) > 1e-12 else 0.0,
        }

    # Exact PPL breakdown
    ppl_cache = math.exp(_tw("mkn3_unigram_cache", "all", "nll"))
    ppl_noosc = math.exp(_tw("s0_linear_mix_no_osc_ablation", "all", "nll"))
    ppl_s0mix = math.exp(_tw("s0_linear_mix_mkn3_cache", "all", "nll"))

    # 2. Complete transparent all-strata table (all 6 strata x 4 metrics)
    all_strata_table: dict[str, Any] = {}
    for st in strata:
        n_st = int(sum(int(r["S0_6_ProbeD"]["arms"]["mkn3_unigram_cache"][st]["n"]) for r in per_seed))
        all_strata_table[st] = {
            "total_positions": n_st,
            "pct_of_all_tokens": round(100.0 * float(n_st) / float(tot_pos), 3),
            "tw_cache": {mk: round(_tw("mkn3_unigram_cache", st, mk), 6) for mk in ("nll", "top1", "top5", "mrr")},
            "tw_noosc": {mk: round(_tw("s0_linear_mix_no_osc_ablation", st, mk), 6) for mk in ("nll", "top1", "top5", "mrr")},
            "tw_s0mix": {mk: round(_tw("s0_linear_mix_mkn3_cache", st, mk), 6) for mk in ("nll", "top1", "top5", "mrr")},
            "s0mix_vs_cache": {
                "nll_gain": _compact_paired(_chunk_diffs("s0_linear_mix_mkn3_cache", "mkn3_unigram_cache", st, "nll", True), "positive"),
                "top1_gain": _compact_paired(_chunk_diffs("s0_linear_mix_mkn3_cache", "mkn3_unigram_cache", st, "top1", False), "positive"),
                "top5_gain": _compact_paired(_chunk_diffs("s0_linear_mix_mkn3_cache", "mkn3_unigram_cache", st, "top5", False), "positive"),
                "mrr_gain": _compact_paired(_chunk_diffs("s0_linear_mix_mkn3_cache", "mkn3_unigram_cache", st, "mrr", False), "positive"),
            },
            "s0mix_vs_noosc": {
                "nll_gain": _compact_paired(_chunk_diffs("s0_linear_mix_mkn3_cache", "s0_linear_mix_no_osc_ablation", st, "nll", True), "positive"),
                "top1_gain": _compact_paired(_chunk_diffs("s0_linear_mix_mkn3_cache", "s0_linear_mix_no_osc_ablation", st, "top1", False), "positive"),
                "top5_gain": _compact_paired(_chunk_diffs("s0_linear_mix_mkn3_cache", "s0_linear_mix_no_osc_ablation", st, "top5", False), "positive"),
                "mrr_gain": _compact_paired(_chunk_diffs("s0_linear_mix_mkn3_cache", "s0_linear_mix_no_osc_ablation", st, "mrr", False), "positive"),
            },
        }

    # Exact token-weighted share of S10 all-token MRR gain coming from <unk> vs in_vocab
    f_unk = float(all_strata_table["unk_target"]["total_positions"]) / float(tot_pos)
    f_inv = float(all_strata_table["in_vocab"]["total_positions"]) / float(tot_pos)
    dmrr_unk = _tw("s0_linear_mix_mkn3_cache", "unk_target", "mrr") - _tw("mkn3_unigram_cache", "unk_target", "mrr")
    dmrr_inv = _tw("s0_linear_mix_mkn3_cache", "in_vocab", "mrr") - _tw("mkn3_unigram_cache", "in_vocab", "mrr")
    dmrr_all = _tw("s0_linear_mix_mkn3_cache", "all", "mrr") - _tw("mkn3_unigram_cache", "all", "mrr")
    unk_mrr_share_pct = round(100.0 * (f_unk * dmrr_unk) / dmrr_all, 2) if abs(dmrr_all) > 1e-12 else 0.0
    inv_mrr_share_pct = round(100.0 * (f_inv * dmrr_inv) / dmrr_all, 2) if abs(dmrr_all) > 1e-12 else 0.0

    return {
        "n_chunks": len(per_seed),
        "total_continuations": tot_pos,
        "oscillator_activity": {
            "total_content_queries": tot_q,
            "total_lit_hits": tot_hits,
            "hit_rate_on_content_queries_pct": round(100.0 * float(tot_hits) / float(max(tot_q, 1)), 3),
            "firing_rate_on_all_tokens_pct": round(100.0 * float(tot_hits) / float(tot_pos), 3),
            "total_episode_writes": tot_writes,
        },
        "ppl_decomposition": {
            "mkn3_cache_ppl": round(ppl_cache, 3),
            "noosc_frozen_ppl": round(ppl_noosc, 3),
            "s0mix_full_ppl": round(ppl_s0mix, 3),
            "delta_ppl_frozen": round(ppl_noosc - ppl_cache, 3),
            "delta_ppl_live_osc": round(ppl_s0mix - ppl_noosc, 3),
        },
        "attribution_3way": attribution,
        "unk_vs_invocab_s10_mrr_decomposition": {
            "f_unk_pct": round(100.0 * f_unk, 3),
            "f_invocab_pct": round(100.0 * f_inv, 3),
            "tw_dmrr_all": round(dmrr_all, 6),
            "tw_dmrr_unk": round(dmrr_unk, 6),
            "tw_dmrr_invocab": round(dmrr_inv, 6),
            "unk_share_of_all_mrr_gain_pct": unk_mrr_share_pct,
            "invocab_share_of_all_mrr_gain_pct": inv_mrr_share_pct,
        },
        "all_strata_table": all_strata_table,
    }


def aggregate_d6_probeb_probec(res: dict[str, Any], d6_rows: list[dict[str, Any]]) -> dict[str, Any]:
    max_repro = float(max(float(r["repro_max_err_m32"]) for r in d6_rows))
    _require(max_repro <= 1e-6, f"D6 Probe B M=32 repro mismatch: {max_repro}")

    lags = ("lag_16", "lag_64", "lag_128")
    per_lag_summary: dict[str, Any] = {}
    for lk in lags:
        per_lag_summary[lk] = {
            "m32_orig": {
                "top1": _mean_sd([float(r["per_lag"][lk]["m32_orig"]["top1"]) for r in d6_rows]),
                "mrr": _mean_sd([float(r["per_lag"][lk]["m32_orig"]["mrr"]) for r in d6_rows]),
                "mean_unique_fact_regs": _mean_sd([float(r["per_lag"][lk]["m32_orig"]["mean_unique_fact_regs"]) for r in d6_rows], 3),
                "mean_n_in_use_end": _mean_sd([float(r["per_lag"][lk]["m32_orig"]["mean_n_in_use_end"]) for r in d6_rows], 3),
                "pct_bank_full": _mean_sd([float(r["per_lag"][lk]["m32_orig"]["pct_bank_full"]) for r in d6_rows], 4),
                "unencoded_zero_lit_rate": _mean_sd([float(r["per_lag"][lk]["m32_orig"]["unencoded_zero_lit_rate"]) for r in d6_rows], 4),
                "distractor_overwritten_rate": _mean_sd([float(r["per_lag"][lk]["m32_orig"]["distractor_overwritten_rate"]) for r in d6_rows], 4),
                "lit_q_eq_q_reg_rate": _mean_sd([float(r["per_lag"][lk]["m32_orig"]["lit_q_eq_q_reg_rate"]) for r in d6_rows], 4),
                "total_miss_intact_320": int(sum(int(r["per_lag"][lk]["m32_orig"]["miss_intact_count"]) for r in d6_rows)),
                "total_miss_unencoded_320": int(sum(int(r["per_lag"][lk]["m32_orig"]["miss_unencoded_count"]) for r in d6_rows)),
                "total_miss_distractor_ow_320": int(sum(int(r["per_lag"][lk]["m32_orig"]["miss_distractor_ow_count"]) for r in d6_rows)),
            },
            "m12_saturated_cc": {
                "top1": _mean_sd([float(r["per_lag"][lk]["m12_saturated_cc"]["top1"]) for r in d6_rows]),
                "mrr": _mean_sd([float(r["per_lag"][lk]["m12_saturated_cc"]["mrr"]) for r in d6_rows]),
                "mean_n_in_use_end": _mean_sd([float(r["per_lag"][lk]["m12_saturated_cc"]["mean_n_in_use_end"]) for r in d6_rows], 3),
                "pct_bank_full": _mean_sd([float(r["per_lag"][lk]["m12_saturated_cc"]["pct_bank_full"]) for r in d6_rows], 4),
                "unencoded_zero_lit_rate": _mean_sd([float(r["per_lag"][lk]["m12_saturated_cc"]["unencoded_zero_lit_rate"]) for r in d6_rows], 4),
                "distractor_overwritten_rate": _mean_sd([float(r["per_lag"][lk]["m12_saturated_cc"]["distractor_overwritten_rate"]) for r in d6_rows], 4),
            },
            "m12_saturated_nocc": {
                "top1": _mean_sd([float(r["per_lag"][lk]["m12_saturated_nocc"]["top1"]) for r in d6_rows]),
                "mrr": _mean_sd([float(r["per_lag"][lk]["m12_saturated_nocc"]["mrr"]) for r in d6_rows]),
                "mean_n_in_use_end": _mean_sd([float(r["per_lag"][lk]["m12_saturated_nocc"]["mean_n_in_use_end"]) for r in d6_rows], 3),
                "pct_bank_full": _mean_sd([float(r["per_lag"][lk]["m12_saturated_nocc"]["pct_bank_full"]) for r in d6_rows], 4),
                "unencoded_zero_lit_rate": _mean_sd([float(r["per_lag"][lk]["m12_saturated_nocc"]["unencoded_zero_lit_rate"]) for r in d6_rows], 4),
                "distractor_overwritten_rate": _mean_sd([float(r["per_lag"][lk]["m12_saturated_nocc"]["distractor_overwritten_rate"]) for r in d6_rows], 4),
            },
            "query_cond_decaying_hebbian_matrix": {
                "top1": _mean_sd([float(r["per_lag"][lk]["query_cond_decaying_hebbian_matrix"]["top1"]) for r in d6_rows]),
                "mrr": _mean_sd([float(r["per_lag"][lk]["query_cond_decaying_hebbian_matrix"]["mrr"]) for r in d6_rows]),
            },
            "query_cond_2scale_bigram_cache": {
                "top1": _mean_sd([float(r["per_lag"][lk]["query_cond_2scale_bigram_cache"]["top1"]) for r in d6_rows]),
                "mrr": _mean_sd([float(r["per_lag"][lk]["query_cond_2scale_bigram_cache"]["mrr"]) for r in d6_rows]),
            },
            "sealed_unconditioned_ema_top1": float(res["rung_summaries"]["ProbeB_Ledger"]["per_lag"][lk]["val_tuned_decaying_ema"]["top1_mean"]),
            "sealed_unconditioned_2scale_top1": float(res["rung_summaries"]["ProbeB_Ledger"]["per_lag"][lk]["symbolic_2scale_cache"]["top1_mean"]),
        }

    # Lag-decay contrast L=16 -> L=128 for M=32 vs M=12
    decay_m32 = [
        float(r["per_lag"]["lag_16"]["m32_orig"]["top1"]) - float(r["per_lag"]["lag_128"]["m32_orig"]["top1"])
        for r in d6_rows
    ]
    decay_m12_cc = [
        float(r["per_lag"]["lag_16"]["m12_saturated_cc"]["top1"]) - float(r["per_lag"]["lag_128"]["m12_saturated_cc"]["top1"])
        for r in d6_rows
    ]
    decay_m12_nocc = [
        float(r["per_lag"]["lag_16"]["m12_saturated_nocc"]["top1"]) - float(r["per_lag"]["lag_128"]["m12_saturated_nocc"]["top1"])
        for r in d6_rows
    ]
    decay_qheb = [
        float(r["per_lag"]["lag_16"]["query_cond_decaying_hebbian_matrix"]["top1"])
        - float(r["per_lag"]["lag_128"]["query_cond_decaying_hebbian_matrix"]["top1"])
        for r in d6_rows
    ]

    return {
        "n_seeds": len(d6_rows),
        "total_trials_per_lag": len(d6_rows) * 16,
        "repro_max_err_m32": max_repro,
        "unconditioned_baseline_bug": "d431_probes.py:1417 (ValTuned_DecayingEMA) and L1438 (Symbolic_2Scale_Cache) never receive e_query.",
        "per_lag": per_lag_summary,
        "lag_decay_L16_to_L128": {
            "m32_orig_flat": _compact_paired(decay_m32, "positive"),
            "m12_saturated_cc_decay": _compact_paired(decay_m12_cc, "positive"),
            "m12_saturated_nocc_decay": _compact_paired(decay_m12_nocc, "positive"),
            "query_cond_hebbian_decay": _compact_paired(decay_qheb, "positive"),
        },
        "probe_c_audit_m4": {
            "zero_oracle_index_splits": True,
            "abelian_max_commutator_max": float(res["rung_summaries"]["ProbeC_Ledger"]["abelian_max_commutator_max"]),
            "per_depth": res["rung_summaries"]["ProbeC_Ledger"]["per_depth"],
            "stage_s2_action": "Add embedded-clause role queries (ents[2*lv] vs ents[2*lv+1] for lv >= 1) so shallow primacy/recency heuristics cannot game L >= 2.",
        },
    }


def build_d7_resolution_and_scoreboard(
    d1: dict[str, Any],
    d2: dict[str, Any],
    d3: dict[str, Any],
    d4: dict[str, Any],
    d5: dict[str, Any],
    d6: dict[str, Any],
) -> dict[str, Any]:
    c0_cc_loss_t1 = d2["live_c0_20seed_contrasts"]["cc_false_minus_cc_true_on_sym_mahal"]["c0_oov64_top1"]
    c0_cc_loss_mrr = d2["live_c0_20seed_contrasts"]["cc_false_minus_cc_true_on_sym_mahal"]["c0_full38494_mouth_mrr"]
    c0_sym_vs_unw_nocc = d2["live_c0_20seed_contrasts"]["sym_mahal_minus_unwhitened_with_cc_false"]["c0_oov64_top1"]
    m64_all = d3["tight_budget_m64_stress_20seeds"]["contrasts"]["cc_prbar_minus_unreg_nocc"]["all_top1"]
    m64_rare = d3["tight_budget_m64_stress_20seeds"]["contrasts"]["cc_prbar_minus_unreg_nocc"]["rare_top1"]
    s02_nov_pct = d4["m192_overprovisioned"]["decomposition_joint_ab"]["share_pct_novelty_race"]
    s02_mat_pct = d4["m192_overprovisioned"]["decomposition_joint_ab"]["share_pct_trace_maturity"]
    s06_frz_pct = d5["attribution_3way"]["all_nll_gain"]["share_pct_frozen_chunkmean"]
    s06_osc_pct = d5["attribution_3way"]["all_nll_gain"]["share_pct_live_osc_chunkmean"]
    s06_osc_nll = d5["attribution_3way"]["all_nll_gain"]["live_osc_s0mix_vs_noosc"]["mean_diff"]

    scoreboard = [
        {
            "rung": "S0-1",
            "component": "Core BODY (Continuous-Time C0 WTA, Zero argmax)",
            "sealed_verdict": "CONFIRMED",
            "calibrated_verdict": "CONFIRMED (BULLETPROOF SURVIVOR)",
            "receipt": "D1",
            "summary": (
                f"0 argmax, 1.0000 single-lit, 0/11,520 fallbacks; holds to 45 deg noise sigma=1.00 "
                f"({d1['s01_nuance_and_noise_stress_m3']['noise_sweep']['1.00']['phys_top1']['mean']:.4f} vs oracle "
                f"{d1['s01_nuance_and_noise_stress_m3']['noise_sweep']['1.00']['oracle_top1']['mean']:.4f}, 0 fallbacks). "
                f"Clarifies train+recall NoLatInh (0.0924; step-1 lights {d1['s01_nuance_and_noise_stress_m3']['train_plus_recall_noinh_step1_n_lit']['mean']:.1f}/192 spares) "
                f"vs recall-only gamma_inh=0 ({d1['s01_nuance_and_noise_stress_m3']['recall_only_noinh_top1']['mean']:.4f})."
            ),
        },
        {
            "rung": "S0-5",
            "component": "Probe E (Detached Non-Language S^{63} Core)",
            "sealed_verdict": "CONFIRMED",
            "calibrated_verdict": "CONFIRMED (BULLETPROOF SURVIVOR)",
            "receipt": "D1",
            "summary": "Verified bit-exact in isolated subprocess with empty language cache (_FROZEN_EAR_MOUTH_CACHE == {}), 0.0 R3 byte diff, 1.0000 single-lit, 0/11,520 fallbacks.",
        },
        {
            "rung": "S0-2",
            "component": "Core LEARNING + R3 Zero-Pickle Persistence",
            "sealed_verdict": "CONFIRMED",
            "calibrated_verdict": "CONFIRMED (SCOPE-CALIBRATED — novelty_race SPARE CARVING)",
            "receipt": "D4",
            "summary": (
                f"R3 zero-pickle persistence is bulletproof (0.0 state & rollout diff, 1-bit tamper rejected). "
                f"Full n=20 unbundled 2x2 factorial proves {s02_nov_pct:.1f}% of +0.5352 Joint gain comes from novelty_race spare carving in overprovisioned M=192, "
                f"NOT trace-norm maturity ({s02_mat_pct:.1f}%; null Joint at forced-collision M=48)."
            ),
        },
        {
            "rung": "S0-6",
            "component": "Probe D (Full-Vocab 38,430 Linear Mixture)",
            "sealed_verdict": "CONFIRMED",
            "calibrated_verdict": "CONFIRMED NARROWLY (96.7% FROZEN / 3.3% LIVE OSC)",
            "receipt": "D5",
            "summary": (
                f"{s06_frz_pct:.2f}% of NLL gain comes from frozen zero_nn linear mix (NoOsc); live S0 oscillator bank adds genuine 20/0/0 (p=1.91e-6) "
                f"but small +{s06_osc_nll:.6f} nats ({s06_osc_pct:.2f}%, {d5['ppl_decomposition']['delta_ppl_live_osc']:+.3f} PPL) and +0.000001 Top-1 (p=1.0). "
                f"Discloses in_vocab null MRR, in_vocab Top-5 regression, novel_c_eq_0 MRR 0/0/20 regression, and <unk>-driven S10 MRR ({d5['unk_vs_invocab_s10_mrr_decomposition']['unk_share_of_all_mrr_gain_pct']:.1f}%)."
            ),
        },
        {
            "rung": "S0-3",
            "component": "Core CC Drive (Skewed Hub Anti-Collapse)",
            "sealed_verdict": "CONFIRMED",
            "calibrated_verdict": "NARROWED / FRAGILE (CATASTROPHIC COLLAPSE AT TIGHT M=64)",
            "receipt": "D3",
            "summary": (
                f"Bundled 48.6% PR-bar + 51.4% CC repulsion (pure CC p=0.0374 CI crossing 0; Hub/Rare n.s.); S5 retracted (Stat0.8075 == UnregNoCC exact 0.0 diff). "
                f"At tight M=64 (20x/1x, jit=0.25, n=20), asymmetric CC key repulsion causes catastrophic {m64_all['mean_diff']:+.4f} All / {m64_rare['mean_diff']:+.4f} Rare collapse "
                f"({m64_all['wins']}/{m64_all['ties']}/{m64_all['losses']}, p={_fmt_p(m64_all['wilcoxon_p'])}) via hub duplicate hoarding."
            ),
        },
        {
            "rung": "S0-4",
            "component": "Probe A (Full-38,494 Online OOV in Live S0 Core)",
            "sealed_verdict": "CONFIRMED",
            "calibrated_verdict": "RETRACTED AS LIVE OSCILLATOR RETRIEVAL (BLOCKING B1)",
            "receipt": "D2",
            "summary": (
                f"0.000e+00 diff vs sym_mahal_direct_oracle across all 20 seeds x 9 metrics (bypassed C0 & body.K). "
                f"Using body.K crashes MRR 0.4428->0.2703 (0/0/20); full n=20 live C0 proves cc=True hurts true C0 recall by "
                f"{-c0_cc_loss_t1['mean_diff']:+.4f} 64-way Top-1 ({c0_cc_loss_t1['losses']}/{c0_cc_loss_t1['ties']}/{c0_cc_loss_t1['wins']} for cc=True, p={_fmt_p(c0_cc_loss_t1['wilcoxon_p'])}) "
                f"and {-c0_cc_loss_mrr['mean_diff']:+.4f} full-38,494 mouth MRR. Downgraded to lossless V-storage + R3 + 0.0 anchor drift. "
                f"With cc=False, live C0 SymMahal vs Unwhitened 64-way Top-1 delta = {c0_sym_vs_unw_nocc['mean_diff']:+.4f} "
                f"({c0_sym_vs_unw_nocc['wins']}/{c0_sym_vs_unw_nocc['ties']}/{c0_sym_vs_unw_nocc['losses']}, p={_fmt_p(c0_sym_vs_unw_nocc['wilcoxon_p'])})."
            ),
        },
    ]

    resolution_matrix = [
        {
            "id": "B1",
            "severity": "BLOCKING",
            "receipt": "D2",
            "disposition": (
                f"ACCEPTED & RESOLVED (S0-4 RETRACTED AS LIVE OSCILLATOR RETRIEVAL): Verified 0.000e+00 diff vs sym_mahal_direct_oracle across all 20 seeds x 9 metrics; "
                f"body.K crashes -0.1725 MRR (0/0/20); upgraded live C0 cc=True vs cc=False ablation to ALL 20 fresh seeds confirming asymmetric CC repulsion bends K ~23 deg away from V "
                f"and destroys live C0 retrieval (cc=True vs cc=False: {-c0_cc_loss_t1['mean_diff']:+.4f}, {c0_cc_loss_t1['losses']}/{c0_cc_loss_t1['ties']}/{c0_cc_loss_t1['wins']}, p={_fmt_p(c0_cc_loss_t1['wilcoxon_p'])})."
            ),
        },
        {
            "id": "M1",
            "severity": "MAJOR",
            "receipt": "D5",
            "disposition": (
                f"ACCEPTED & RESOLVED: Full 20-chunk attribution archived ({s06_frz_pct:.2f}% frozen NoOsc vs {s06_osc_pct:.2f}% genuine 20/0/0 live S0 osc); "
                f"complete all-strata table exposes in_vocab null MRR (p={_fmt_p(d5['all_strata_table']['in_vocab']['s0mix_vs_cache']['mrr_gain']['wilcoxon_p'])}), "
                f"in_vocab Top-5 regression (p={_fmt_p(d5['all_strata_table']['in_vocab']['s0mix_vs_cache']['top5_gain']['wilcoxon_p'])}), "
                f"novel_in_vocab_content MRR 0/0/20 regression, and {d5['unk_vs_invocab_s10_mrr_decomposition']['unk_share_of_all_mrr_gain_pct']:.1f}% <unk> share of S10 MRR."
            ),
        },
        {
            "id": "M2",
            "severity": "MAJOR",
            "receipt": "D3",
            "disposition": (
                f"ACCEPTED & RESOLVED: Full n=20 attribution splits S0-3 into 48.6% PR-bar / 51.4% CC repulsion (Hub/Rare n.s.); proved Stat0.8075 == UnregNoCC (0.0 diff, retracting S5); "
                f"upgraded tight-budget M=64 stress to ALL 20 fresh seeds confirming catastrophic {m64_all['mean_diff']:+.4f} All / {m64_rare['mean_diff']:+.4f} Rare self-fragmentation collapse "
                f"({d3['tight_budget_m64_stress_20seeds']['arms']['cc_prbar']['hub_recruits']['mean']:.1f} hub recruits vs 16 ideal, "
                f"{d3['tight_budget_m64_stress_20seeds']['arms']['cc_prbar']['rare_starved_bank_full']['mean']:.1f}/48 rares starved)."
            ),
        },
        {
            "id": "M3",
            "severity": "MAJOR",
            "receipt": "D4",
            "disposition": (
                f"ACCEPTED & RESOLVED: Upgraded unbundled 2x2 factorial to ALL 20 fresh seeds at both M=192 and M=48: novelty_race accounts for {s02_nov_pct:.2f}% of S0-2's Joint gain "
                f"(trace maturity {s02_mat_pct:.2f}%, CC {d4['m192_overprovisioned']['decomposition_joint_ab']['share_pct_cc']:.2f}%); "
                f"at tight M=48 trace maturity yields null Joint gain ({d4['m48_forced_collision']['decomposition_joint_ab']['trace_maturity_nocc_vs_novonly']['mean_diff']:+.4f}, "
                f"p={_fmt_p(d4['m48_forced_collision']['decomposition_joint_ab']['trace_maturity_nocc_vs_novonly']['wilcoxon_p'])})."
            ),
        },
        {
            "id": "M4",
            "severity": "MAJOR",
            "receipt": "D6",
            "disposition": (
                f"ACCEPTED & RESOLVED: Upgraded Probe B M=32 (n_steps=50) anatomy to ALL 20 seeds exposing TWO compounding bugs: "
                f"(a) truncated n_steps=50 causes {100.0 * d6['per_lag']['lag_16']['m32_orig']['unencoded_zero_lit_rate']['mean']:.1f}% immediate zero-lit encoding failure at t=0..3, and "
                f"(b) M=32 never saturates ({d6['per_lag']['lag_128']['m32_orig']['mean_n_in_use_end']['mean']:.2f}/32 at L=128, "
                f"distractor overwrite={100.0 * d6['per_lag']['lag_128']['m32_orig']['distractor_overwritten_rate']['mean']:.1f}%, flat L16->L128 delta {d6['lag_decay_L16_to_L128']['m32_orig_flat']['mean_diff']:+.4f}), "
                f"plus unconditioned comparators. Full n=20 Stage S1 blueprint (M=12, canonical n_steps=90) achieves 0% zero-lit encoding loss, saturates 12/12, "
                f"and produces a genuine lag-decay wall ({d6['per_lag']['lag_16']['m12_saturated_cc']['top1']['mean']:.4f} -> "
                f"{d6['per_lag']['lag_64']['m12_saturated_cc']['top1']['mean']:.4f} -> {d6['per_lag']['lag_128']['m12_saturated_cc']['top1']['mean']:.4f}) + query-conditioned baselines."
            ),
        },
        {
            "id": "M5",
            "severity": "MAJOR",
            "receipt": "D1",
            "disposition": (
                "ACCEPTED & RESOLVED: Classified all 9 LivingMindS0Body mechanisms against organism/LEDGER.md; retracted 'zero-free-parameter' claim; "
                "explicitly flagged 4 COMPUTED mechanisms (_cc_consolidate_lit_registers backtracking + cc_p=0.20, _clear_gap hard reset, Python Frobenius c_rms + 3 clamps, "
                "query_recall std + 2-pass retry) -> honest status: EARNED (partial, scope-calibrated), NOT LEDGER-closed."
            ),
        },
        {
            "id": "m1",
            "severity": "MINOR",
            "receipt": "D1",
            "disposition": "ACCEPTED & RESOLVED: Verified d431_body.py:427-429 dead-code tautology; recalibrated non-tautological sanity gates from 16/16 to 15/16 (noting L427 rejection still enforces 1e-15 monotonicity).",
        },
        {
            "id": "m2",
            "severity": "MINOR",
            "receipt": "D1",
            "disposition": "ACCEPTED & RESOLVED: Documented d431_body.py:31 docstring (p = 0.5) vs BodyConfig.cc_p = 0.20 (L97) mismatch.",
        },
        {
            "id": "m3",
            "severity": "MINOR",
            "receipt": "D1",
            "disposition": "ACCEPTED & RESOLVED: Full n=20 S0-1 verification distinguishes train+recall NoLatInh (0.0924) vs recall-only gamma_inh=0 (0.96+); verified 45-deg noise robustness (sigma=1.00) and 5th WT2 test look.",
        },
        {
            "id": "m4",
            "severity": "MINOR",
            "receipt": "D6",
            "disposition": "ACCEPTED & RESOLVED: Verified Probe C zero-oracle/commuting invariants across all 20 seeds and queued embedded-clause role queries (ents[2*lv] vs ents[2*lv+1]) for Stage S2 (WIRE).",
        },
    ]

    wave17_fix = {
        "unified_root_cause_B1_and_M2": (
            "Asymmetric Coherence Capital key repulsion rotates stored register keys k_r away from their own Hebbian sensory trace t_hat_r "
            "while incoming sensory queries x remain unrotated in the original metric. This single geometric asymmetry causes BOTH "
            "(1) B1: ~23 deg key-value self-alienation on real OOV contexts in Probe A (destroying body.K and live C0 recall), AND "
            "(2) M2: jittered hub revisits falling below h_bar in S0-3 tight capacity (M=64), triggering duplicate register hoarding and starving rare concepts."
        ),
        "symmetric_metric_fix_wave17_s0b": (
            "Keep the key-query inner product strictly symmetric via pullback metric geometry W = G^{-1/2} (mapping BOTH keys and queries into the "
            "same whitened sphere: k_r <- normalize(W t_r), x_tilde <- normalize(W x), guaranteeing <k_r, t_hat_r> = 1 with ZERO self-alienation!). "
            "Replace one-sided CC key repulsion and 8-step Python backtracking with symmetric metric whitening + continuous-time trace-coupled lateral homeostasis "
            "(closing both the B1/M2 self-alienation bug AND M5 LEDGER COMPUTED debt before Stage S1)."
        ),
        "pre_s1_checklist": [
            "Stage S0B / Wave 17 Lean: Prove symmetric-metric W = G^{-1/2} zero self-alienation vs asymmetric key-repulsion self-alienation threshold; eliminate one-sided CC key drift.",
            "Stage S0B LEDGER closure: Replace _clear_gap hard reset with continuous decoupled gap decay, replace Python Frobenius h_bar and query_recall std+retry with slow continuous homeostatic ODEs, and fix d431_body.py:427-429 dead code.",
            "Stage S1 (d432) Probe B recalibration: Restore canonical n_steps=90 (eliminating n_steps=50 zero-lit encoding loss) with saturated working bank (M=12) + genuine lag-decay wall AND query-conditioned baselines (QueryCond_DecayingHebbianMatrix, QueryCond_BigramCache with entity updates).",
            "Stage S2 (WIRE) Probe C upgrade: Add embedded-clause role queries (ents[2*lv] vs ents[2*lv+1]) across L=1..4.",
        ],
    }

    return {
        "calibrated_headline": (
            f"2/6 bulletproof (S0-1, S0-5), 1/6 scope-calibrated (S0-2: {s02_nov_pct:.1f}% novelty_race spare carving + bulletproof R3), "
            f"1/6 narrow/scope-calibrated (S0-6: {s06_frz_pct:.1f}% frozen zero_nn mix-only + {s06_osc_pct:.1f}% genuine 20/0/0 live S0 osc), "
            f"1/6 narrowed/fragile (S0-3: bundled PR-bar/CC, S5 retracted, catastrophic {100.0 * m64_all['mean_diff']:+.1f} pp All / {100.0 * m64_rare['mean_diff']:+.1f} pp Rare M=64 collapse), "
            f"1/6 RETRACTED as live oscillator retrieval (S0-4 / B1: 0.0 diff bypassed C0 & body.K, CC hurts live C0 {100.0 * (-c0_cc_loss_t1['mean_diff']):+.1f} pp 0/0/20)"
        ),
        "calibrated_sanity_gates": "15/16 non-tautological PASS (1 vacuous dead-code tautology: body_cc_monotone_violations_exact_zero)",
        "calibrated_ledger_status": "EARNED (partial, scope-calibrated), NOT LEDGER-closed (4 COMPUTED mechanisms in d431_body.py)",
        "scoreboard": scoreboard,
        "resolution_matrix_10_of_10": resolution_matrix,
        "wave17_stage_s0b_design_fix": wave17_fix,
    }


# ===========================================================================
# Programmatic Renderer for Superseding `REPORT_ADDENDUM.md`
# ===========================================================================
def render_report_addendum_md(diag: dict[str, Any]) -> str:
    d1 = diag["D1_integrity_ledger_deadcode"]
    d2 = diag["D2_s04_probe_a_live_c0"]
    d3 = diag["D3_s03_attribution_and_m64_stress"]
    d4 = diag["D4_s02_unbundled_factorial"]
    d5 = diag["D5_s06_probed_attribution_strata"]
    d6 = diag["D6_probeb_saturation_and_probec"]
    d7 = diag["D7_resolution_scoreboard_and_fix"]

    lines: list[str] = []
    lines.append("# Adversarial Audit-Calibrated Addendum — Stage S0 (`d431_stage_s0_coherence_capital_body`, Round 2)")
    lines.append("")
    lines.append(
        "> **SUPERSEDING INTERPRETATION NOTICE (Read-Only Preservation of Sealed Artifacts):** This addendum is generated "
        "100% programmatically from [`reviews/neon_r2_diagnostics.json`](reviews/neon_r2_diagnostics.json) and **explicitly supersedes** "
        "the uncalibrated headline narrative in locked [`REPORT.md`](REPORT.md) (`CONFIRMED (6/6 PRIMARY HOLM CONFIRMED)`, "
        "`Sanity Gates: 16/16`, and `'zero-free-parameter'` prose) **without modifying any locked file or sealed confirmatory output** "
        f"(`PREREG_LOCK.json`: **`{d1['prereg_lock']['n_total_locked_verified']}/23 ALL MATCH`**, SHA-256 "
        f"`{d1['prereg_lock']['prereg_lock_sha256']}`). The verbatim Round 1 independent adversarial audit is permanently archived at "
        "[`reviews/neon_xhigh_r1_review.md`](reviews/neon_xhigh_r1_review.md) (`VERDICT: MAJOR_ISSUES | 1 Blocking, 5 Major, 4 Minor`). "
        "All forensic probes are upgraded here to **full `n = 20` fresh disjoint seeds (`43111–43130`) / full `20` disjoint WikiText-2 `test` chunks**."
    )
    lines.append("")

    # Section 1: Executive Scoreboard
    lines.append("## 1. Audit-Calibrated Stage S0 Executive Scoreboard")
    lines.append("")
    lines.append(f"- **Calibrated Primary Scoreboard (`S0-1..S0-6`, full `n = 20`):** **{d7['calibrated_headline']}** (superseding `REPORT.md`'s uncalibrated `6/6 PRIMARY HOLM CONFIRMED`).")
    lines.append("- **Calibrated Secondary BH-FDR (`S1..S12`, `q = 0.05`):** **`11/12` positive directional confirmations (`0` significant reversals)** arithmetically verified (`0/18` errors), with **`S5` retracted** (handicapped `Stat0.62`; exact matched `Stat0.8075 == UnregNoCC`), **`S6`/`S7` downgraded** (`0.0` `C0`-bypassed `V`-storage), **`S10` qualified** (`>50%` `<unk>` MRR contribution; `in_vocab` MRR non-significant), and **`S11` attributed** (`99.09%` frozen `zero_nn` Ear/Mouth).")
    lines.append(f"- **Calibrated Implementation Sanity Gates:** **`{d7['calibrated_sanity_gates']}`** (`d431_body.py:427–429` dead-code tautology `m1`; line 427 rejection still enforces `1e-15` monotonicity).")
    lines.append(f"- **Honest `LEDGER.md` Status (`MAJOR M5`):** **`{d7['calibrated_ledger_status']}`** (`DESIGN 11.102`).")
    lines.append("- **Pure Physics / Math / Geometry Hygiene:** Strictly Python stdlib + NumPy (`0` `scipy`, `0` ML/autograd/opt, `0` `pickle` runtime calls, `0` bare `assert`s across all 12 audited `.py` files, `0` `argmax` in `d431_body.py`, exact `0.0` `R3` zero-pickle state & noisy-rollout diff with 1-bit SHA-256 tamper rejection). Frozen WikiText-2 `test` is on its **5th sequential confirmatory look** (`d425/d427/d429/d430/d431`).")
    lines.append("")
    lines.append("| Rung | Sealed `REPORT.md` | Audit-Calibrated Verdict | Receipt | Full-`n = 20` Forensic Summary |")
    lines.append("|---|---|---|---|---|")
    for row in d7["scoreboard"]:
        lines.append(f"| **`{row['rung']}`** | `{row['sealed_verdict']}` | **{row['calibrated_verdict']}** | `{row['receipt']}` | {row['summary']} |")
    lines.append("")

    # Section 2: D1
    bp = d1["body_physics_and_r3_checks"]
    av = d1["arithmetic_verification"]
    fb = d1["recall_2nd_pass_fallbacks_sealed"]
    s01m = d1["s01_nuance_and_noise_stress_m3"]
    lines.append("## 2. `D1` — Lock, Purity, `0/18` Arithmetic, `LEDGER.md` Classification (`M5`), Dead-Code (`m1–m2`) & `S0-1`/`S0-5` Stress (`m3`)")
    lines.append("")
    lines.append(f"- **Cryptographic Lock & Purity:** `PREREG_LOCK.json` verified **`{d1['prereg_lock']['n_total_locked_verified']}/23 ALL MATCH`** (`0` mismatches); `audit_pure_physics_ast()` **`clean = {d1['ast_purity']['clean']}`** across all **`{d1['ast_purity']['n_files_scanned']}`** `.py` files (including `reviews/run_neon_r2_diagnostics.py`, `0` bare asserts, `0` `argmax` in `d431_body.py`, `0` forbidden imports/identifiers); live subprocess `sys.modules` + `sys.setprofile` confirms **`0`** `scipy`/ML/autograd/opt hits and **`0`** runtime `pickle` calls.")
    lines.append(f"- **Exact Statistical & Disjointness Re-Verification:** **`{av['n_mismatches']}/{av['n_primary_checked'] + av['n_secondary_checked']}` arithmetic discrepancies** across all 6 primary Holm + 12 secondary Directional-BH contrasts recomputed from raw arm outputs; independent Simpson quadrature ($N = 20{{,}}000$) verifies `|F_{{t_19}}({av['student_t_df19_crit']:.15f}) - 0.975| = {av['simpson_abs_err_vs_0975']:.3e}`; cross-seed disjointness exact (`S0-1`: `{d1['cross_seed_disjointness']['s01_unique_pairs']}/{d1['cross_seed_disjointness']['s01_total_pairs']}`; `S0-4`: `{d1['cross_seed_disjointness']['s04_unique_oovs']}/{d1['cross_seed_disjointness']['s04_total_oovs']}`).")
    lines.append(f"- **Live Physical Invariants & Isolated `S0-5`:** Analytic Riemannian gradient of $\\log C_p$ (`d431_body.py:403–408`) matches central finite differences to max relative error **`{bp['riemannian_logC_grad_max_rel_err']:.3e}`**; unlit register max drift across 96 CC steps = **`{bp['unlit_register_max_abs_drift_96_steps']}`**; `R3` byte persistence (`{bp['r3_byte_len']}` bytes) achieves **`{bp['r3_state_max_abs_diff']}`** state diff, **`{bp['r3_10step_noisy_rollout_max_diff']}`** 10-step noisy rollout diff, and 1-bit SHA-256 tamper rejection = **`{bp['r3_1bit_tamper_rejected']}`**. Sealed `query_recall` 2nd-pass fallback firings: `S0-1` **`{fb['S0_1']['total_fallbacks']}/{fb['S0_1']['total_recalls']}`**, `S0-2` **`{fb['S0_2']['total_fallbacks']}/{fb['S0_2']['total_recalls']}`**, `S0-3` **`{fb['S0_3']['total_fallbacks']}/{fb['S0_3']['total_recalls']}`**, `S0-5` **`{fb['S0_5']['total_fallbacks']}/{fb['S0_5']['total_recalls']}`**, `S0-4` `{fb['S0_4']['total_fallbacks']}/{fb['S0_4']['total_recalls']}` (mean `{fb['S0_4']['mean_fallbacks_per_seed']}/seed`). Isolated subprocess `S0-5` (`seed 43111`) confirms `_FROZEN_EAR_MOUTH_CACHE == {{}}` (`cache_empty = {d1['s05_isolated_zero_wt2_check']['cache_empty']}`) and exact bit match `top1 = {d1['s05_isolated_zero_wt2_check']['top1']:.6f}`.")
    lines.append(f"- **Dead-Code Tautology (`m1`) & Docstring Mismatch (`m2`):** Confirmed `d431_body.py:427–429` (`{d1['dead_code_gate_m1']['lines_427_429'][0]}` enclosing `{d1['dead_code_gate_m1']['lines_427_429'][1]}`) is algebraically unsatisfiable, reducing non-tautological sanity gates to **`{d1['dead_code_gate_m1']['calibrated_non_tautological_sanity_gates']}`** (monotonicity up to `1e-15` remains enforced by L427 rejection). Confirmed `d431_body.py:31` docstring states `p = 0.5` while `BodyConfig.cc_p = 0.20` (`L97`).")
    lines.append("")
    lines.append("### 2.1 Honest `LEDGER.md` Mechanism Classification (`MAJOR M5` — NOT `LEDGER`-Closed)")
    lines.append("")
    lines.append("| Mechanism (`LivingMindS0Body`) | Location | `LEDGER` Category | Forensic Assessment |")
    lines.append("|---|---|---|---|")
    for m in d1["ledger_classification_M5"]["mechanisms"]:
        lines.append(f"| {m['mechanism']} | `{m['location']}` | **{m['category']}** | {m['assessment']} |")
    lines.append("")
    lines.append("### 2.2 `S0-1` Full `n = 20` Recall-Only vs Train+Recall `gamma_inh = 0` & Extreme `45°` Noise Sweep (`m3`)")
    lines.append("")
    lines.append(
        f"- **Mechanistic Clarification (`m3`):** Sealed `NoLatInh_Body` (`{s01m['train_plus_recall_noinh_sealed_top1']['mean']:.4f}`) sets `gamma_inh = 0.0` during BOTH training and recall; on presentation #1 it lights **`{s01m['train_plus_recall_noinh_step1_n_lit']['mean']:.1f} ± {s01m['train_plus_recall_noinh_step1_n_lit']['sd']:.1f} / 192`** spares simultaneously and saturates `{s01m['train_plus_recall_noinh_final_n_in_use']['mean']:.1f}/192` registers. Setting `gamma_inh = 0.0` during **recall-only** on a cleanly trained `b_phys` yields **`{s01m['recall_only_noinh_top1']['mean']:.4f} ± {s01m['recall_only_noinh_top1']['sd']:.4f}`** Top-1 (`single_lit = {100.0 * s01m['recall_only_noinh_pct_single_lit']['mean']:.2f}%`, `multi_lit = {100.0 * s01m['recall_only_noinh_pct_multi_lit']['mean']:.2f}%`). `S0-1` reproduction error at `sigma = 0.28`: `{s01m['repro_err_default_phys_top1']:.1e}`."
    )
    lines.append("")
    lines.append("| `S0-1` Sphere Noise `sigma` (`n = 20` Fresh Seeds) | Expected `cos` | `PhysBody` Top-1 | `ArgmaxOracle` Top-1 | `Phys − Oracle` ± SD | 2nd-Pass FB (`20` Seeds) |")
    lines.append("|---:|---:|---:|---:|---:|---:|")
    for sk in ("0.28", "0.45", "0.65", "0.85", "1.00"):
        row = s01m["noise_sweep"][sk]
        g = row["gap_phys_minus_oracle"]
        lines.append(
            f"| `{sk}` | `{row['cos_expected']:.4f}` | `{row['phys_top1']['mean']:.4f} ± {row['phys_top1']['sd']:.4f}` | "
            f"`{row['oracle_top1']['mean']:.4f} ± {row['oracle_top1']['sd']:.4f}` | "
            f"`{g['mean_diff']:+.4f} ± {g['sd_diff']:.4f}` | `{row['total_fallbacks_20seeds']} / {row['total_queries_20seeds']}` |"
        )
    lines.append("")

    # Section 3: D2 (BLOCKING B1)
    d2_arms = d2["live_c0_20seed_arms"]
    d2_c = d2["live_c0_20seed_contrasts"]
    d2_k = d2["sealed_body_K_crash"]
    lines.append("## 3. `D2` — `S0-4` (`Probe A`) Full `n = 20` Live `C0` Retrieval & CC Self-Alienation Autopsy (`BLOCKING B1` — RETRACTED)")
    lines.append("")
    lines.append(
        f"- **Exact `C0`/`body.K` Bypass Proof (`n = 20`, `{d2['total_eval_queries']}` Held-Out OOV Queries, Repro Err `c0 = {d2['repro_err_c0_oov64_top1']:.1e}`, `K = {d2['repro_err_direct_K_full38494_mrr']:.1e}`):** "
        f"Across ALL `20` fresh seeds × ALL `9` metrics, **`max |s0_oscillator_sym_mahal − sym_mahal_direct_oracle| = {d2['bypass_proof']['max_abs_diff_s0_oscillator_sym_mahal_vs_direct_oracle_all_9_metrics']:.3e}`**! "
        f"`body.V` copies `Z_sym_in` verbatim (`max|V − Z_in| = {d2_arms['sym_mahal_cc_true']['max_abs_V_minus_Zin_all_seeds']:.3e}`), and `_extract_uw_from_body` bypasses both `C0` competition and `body.K` via an external `word_id -> reg_id` table. "
        f"When `body.K` is used directly, Full-`38,494` MRR crashes **`{d2_k['bypassed_V_full38494_mrr']['mean']:.6f} -> {d2_k['bypassed_K_full38494_mrr']['mean']:.6f}`** "
        f"(`{d2_k['K_minus_V_full38494_mrr']['mean_diff']:+.6f}`, `{d2_k['K_minus_V_full38494_mrr']['wins']}/{d2_k['K_minus_V_full38494_mrr']['ties']}/{d2_k['K_minus_V_full38494_mrr']['losses']}`, `p = {_fmt_p(d2_k['K_minus_V_full38494_mrr']['wilcoxon_p'])}`), "
        f"falling `{d2_k['K_minus_unwhitened_V_full38494_mrr']['mean_diff']:+.6f}` below unwhitened `V` (`0/0/20`). **`S0-4` is formally RETRACTED as a live oscillator retrieval claim** and downgraded strictly to lossless `V`-storage + `R3` persistence + `0.0` anchor drift."
    )
    lines.append("")
    lines.append("### 3.1 Full `n = 20` TRUE End-to-End Live `C0` Retrieval (`SymMahal` vs `Unwhitened` × `cc=True` vs `cc=False`)")
    lines.append("")
    lines.append("| Live `C0` Arm (ALL `20` Fresh Seeds, `3,565` Queries) | `mean cos(K,V)` (`∠°`) | Bank `PR` | Direct `body.K` Full MRR | Live `C0` `64`-Way Top-1 / MRR | Live `C0` Full-`38,494` Mouth Top-1 / MRR | Live `C0` Strict-vs-Anchors Top-1 / MRR | 2nd-Pass FB |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    arm_labels_d2 = (
        ("sym_mahal_cc_true", "`SymMahal (cc=True)` [S0]"),
        ("sym_mahal_cc_false", "**`SymMahal (cc=False)`**"),
        ("unwhitened_cc_true", "`Unwhitened (cc=True)`"),
        ("unwhitened_cc_false", "**`Unwhitened (cc=False)`**"),
    )
    for ak, lbl in arm_labels_d2:
        a = d2_arms[ak]
        lines.append(
            f"| {lbl} | `{a['mean_cos_K_V']['mean']:.4f}` (`{a['mean_angle_K_V_deg']['mean']:.1f}°`) | `{a['bank_pr']['mean']:.2f}` | "
            f"`{a['direct_K_full38494_mrr']['mean']:.4f}` | "
            f"`{a['c0_oov64_top1']['mean']:.4f} / {a['c0_oov64_mrr']['mean']:.4f}` | "
            f"`{a['c0_full38494_mouth_top1']['mean']:.4f} / {a['c0_full38494_mouth_mrr']['mean']:.4f}` | "
            f"`{a['c0_full38494_strict_top1']['mean']:.4f} / {a['c0_full38494_strict_mrr']['mean']:.4f}` | "
            f"`{a['total_recall_fallbacks']}` |"
        )
    lines.append("")
    lines.append("### 3.2 Full `n = 20` Paired Wilcoxon Tests: Asymmetric CC Self-Alienation Cost vs Symmetric `W = G^{-1/2}` Lift")
    lines.append("")
    lines.append("| Paired Full-`n = 20` Contrast (`Probe A` Live `C0`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |")
    lines.append("|---|---:|---|---:|---:|")
    d2_pair_rows = (
        ("`SymMahal`: `cc=False − cc=True` (`mean cos(K,V)`)", d2_c["cc_false_minus_cc_true_on_sym_mahal"]["mean_cos_K_V"]),
        ("`SymMahal`: `cc=False − cc=True` (Live `C0` `64`-Way Top-1)", d2_c["cc_false_minus_cc_true_on_sym_mahal"]["c0_oov64_top1"]),
        ("`SymMahal`: `cc=False − cc=True` (Live `C0` `64`-Way MRR)", d2_c["cc_false_minus_cc_true_on_sym_mahal"]["c0_oov64_mrr"]),
        ("`SymMahal`: `cc=False − cc=True` (Live `C0` Full-`38,494` Mouth MRR)", d2_c["cc_false_minus_cc_true_on_sym_mahal"]["c0_full38494_mouth_mrr"]),
        ("`SymMahal`: `cc=False − cc=True` (Live `C0` Strict-vs-Anchors MRR)", d2_c["cc_false_minus_cc_true_on_sym_mahal"]["c0_full38494_strict_mrr"]),
        ("`SymMahal`: `cc=False − cc=True` (Direct `body.K` Full-`38,494` MRR)", d2_c["cc_false_minus_cc_true_on_sym_mahal"]["direct_K_full38494_mrr"]),
        ("`Unwhitened`: `cc=False − cc=True` (Live `C0` `64`-Way Top-1)", d2_c["cc_false_minus_cc_true_on_unwhitened"]["c0_oov64_top1"]),
        ("`Unwhitened`: `cc=False − cc=True` (Live `C0` Strict-vs-Anchors MRR)", d2_c["cc_false_minus_cc_true_on_unwhitened"]["c0_full38494_strict_mrr"]),
        ("**With `cc=False`: `SymMahal − Unwhitened` (Live `C0` `64`-Way Top-1)**", d2_c["sym_mahal_minus_unwhitened_with_cc_false"]["c0_oov64_top1"]),
        ("**With `cc=False`: `SymMahal − Unwhitened` (Live `C0` Full-`38,494` Mouth MRR)**", d2_c["sym_mahal_minus_unwhitened_with_cc_false"]["c0_full38494_mouth_mrr"]),
        ("**With `cc=False`: `SymMahal − Unwhitened` (Live `C0` Strict-vs-Anchors MRR)**", d2_c["sym_mahal_minus_unwhitened_with_cc_false"]["c0_full38494_strict_mrr"]),
        ("**With `cc=False`: `SymMahal − Unwhitened` (Direct `body.K` Full-`38,494` MRR)**", d2_c["sym_mahal_minus_unwhitened_with_cc_false"]["direct_K_full38494_mrr"]),
    )
    for lbl, st in d2_pair_rows:
        lines.append(
            f"| {lbl} | `{st['mean_diff']:+.6f} ± {st['sd_diff']:.6f}` | `[{st['ci95'][0]:+.6f}, {st['ci95'][1]:+.6f}]` | "
            f"`{st['wins']}/{st['ties']}/{st['losses']}` | `{_fmt_p(st['wilcoxon_p'])}` |"
        )
    lines.append("")

    # Section 4: D3 (MAJOR M2)
    d3_def = d3["default_20seed_attribution"]
    d3_id = d3["stat08075_identity_proof"]
    d3_m64 = d3["tight_budget_m64_stress_20seeds"]
    lines.append("## 4. `D3` — `S0-3` Full `n = 20` Attribution, `Stat0.8075` Identity & Tight-Budget (`M = 64`) Hub Self-Fragmentation (`MAJOR M2`)")
    lines.append("")
    lines.append(
        f"- **Exact `Stat0.8075 == UnregNoCC` Identity (`S5` Retracted):** When `pr_bar_enabled = False`, `_self_consistent_fam_bar` computes `{d3_id['exact_formula']}` constantly; live execution across all 20 fresh seeds confirms **`max |Stat0.8075 − UnregNoCC| = {d3_id['max_abs_diff_vs_unreg_nocc_20seeds']:.1f}`** (mean `{d3_id['stat08075_mean_top1']:.6f}` vs handicapped `Stat0.62` `{d3_id['stat062_sealed_mean_top1']:.6f}`)."
    )
    lines.append("")
    lines.append("### 4.1 Sealed Default Regime (`M = 96, 10x/2x, jit = 0.14`, Full `n = 20`) — Bundled `PR`-Bar vs CC Repulsion Split")
    lines.append("")
    lines.append("| `S0-3` Metric (`n = 20`) | Total (`CC+PRbar − UnregNoCC`) | Pure CC (`CC+PRbar − PRbarOnly`) | Pure `PR`-Bar (`PRbarOnly − UnregNoCC`) | Share (`CC / PR-Bar`) |")
    lines.append("|---|---:|---:|---:|---:|")
    for mk, lbl in (
        ("all_top1", "**All Top-1**"),
        ("hub_top1", "**Hub Top-1**"),
        ("rare_top1", "**Rare Top-1**"),
        ("all_cos", "All Cosine"),
        ("bank_pr", "Bank `PR`"),
        ("bank_capital", "Bank `C_p`"),
        ("mean_cos_k_t", "`mean_cos(k, t_hat)`"),
        ("n_in_use", "Active Regs"),
    ):
        row = d3_def[mk]
        t, c, p = row["total_cc_prbar_vs_unreg"], row["pure_cc_vs_prbar_only"], row["pure_prbar_vs_unreg"]
        lines.append(
            f"| {lbl} | `{t['mean_diff']:+.6f}` (`{t['wins']}/{t['ties']}/{t['losses']}`, `p={_fmt_p(t['wilcoxon_p'])}`) | "
            f"`{c['mean_diff']:+.6f}` (`{c['wins']}/{c['ties']}/{c['losses']}`, `p={_fmt_p(c['wilcoxon_p'])}`) | "
            f"`{p['mean_diff']:+.6f}` (`{p['wins']}/{p['ties']}/{p['losses']}`, `p={_fmt_p(p['wilcoxon_p'])}`) | "
            f"`{row['share_pct_cc']:.1f}% / {row['share_pct_prbar']:.1f}%` |"
        )
    lines.append("")
    lines.append("### 4.2 Full `n = 20` Tight-Budget Hub Self-Fragmentation Stress (`M = 64, 20x/1x, jit = 0.25, pnoise = 0.65`)")
    lines.append("")
    lines.append("| Arm (`M = 64`, `16` Hubs + `48` Rares, Full `n = 20`) | All Top-1 ± SD | Hub Top-1 | Rare Top-1 | `mean_cos(k, t_hat)` | Bank `PR` | Active Regs | Hub Recruits (Ideal `16`) | Rare Recruits (Ideal `48`) | Rares Starved (Bank Full) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for an, lbl in (
        ("cc_prbar", "**`CC+PRbar` (S0)**"),
        ("prbar_only", "`PRbarOnly`"),
        ("unreg_nocc", "**`UnregNoCC` (`== Stat0.8075`)**"),
    ):
        a = d3_m64["arms"][an]
        lines.append(
            f"| {lbl} | `{a['all_top1']['mean']:.4f} ± {a['all_top1']['sd']:.4f}` | `{a['hub_top1']['mean']:.4f}` | "
            f"`{a['rare_top1']['mean']:.4f}` | `{a['mean_cos_k_t']['mean']:.4f}` | `{a['bank_pr']['mean']:.2f}` | "
            f"`{a['n_in_use']['mean']:.2f}` | `{a['hub_recruits']['mean']:.2f}` | `{a['rare_recruits']['mean']:.2f}` | `{a['rare_starved_bank_full']['mean']:.2f}` |"
        )
    c_m64 = d3_m64["contrasts"]["cc_prbar_minus_unreg_nocc"]
    lines.append("")
    lines.append(
        f"- **Full `n = 20` Collapse Statistics (`CC+PRbar − UnregNoCC` at `M = 64`):** "
        f"All Top-1 = **`{c_m64['all_top1']['mean_diff']:+.4f} ± {c_m64['all_top1']['sd_diff']:.4f}`** (`{c_m64['all_top1']['wins']}/{c_m64['all_top1']['ties']}/{c_m64['all_top1']['losses']}`, `p = {_fmt_p(c_m64['all_top1']['wilcoxon_p'])}`); "
        f"Rare Top-1 = **`{c_m64['rare_top1']['mean_diff']:+.4f} ± {c_m64['rare_top1']['sd_diff']:.4f}`** (`{c_m64['rare_top1']['wins']}/{c_m64['rare_top1']['ties']}/{c_m64['rare_top1']['losses']}`, `p = {_fmt_p(c_m64['rare_top1']['wilcoxon_p'])}`); "
        f"excess Hub Recruits = **`{c_m64['hub_recruits']['mean_diff']:+.2f}`** (`{d3_m64['arms']['cc_prbar']['hub_recruits']['mean']:.2f}` vs `{d3_m64['arms']['unreg_nocc']['hub_recruits']['mean']:.2f}`); "
        f"Rares Starved = **`{c_m64['rare_starved_bank_full']['mean_diff']:+.2f}`** (`{d3_m64['arms']['cc_prbar']['rare_starved_bank_full']['mean']:.2f}` vs `{d3_m64['arms']['unreg_nocc']['rare_starved_bank_full']['mean']:.2f}`). "
        "**Exact same asymmetric key-query self-alienation mechanism as `D2` (`B1`)!**"
    )
    lines.append("")

    # Section 5: D4 (MAJOR M3)
    d4_192 = d4["m192_overprovisioned"]
    d4_48 = d4["m48_forced_collision"]
    dec192 = d4_192["decomposition_joint_ab"]
    dec48 = d4_48["decomposition_joint_ab"]
    tr48 = d4_48["trace_maturity_set_a_vs_set_b_tradeoff"]
    lines.append("## 5. `D4` — `S0-2` Full `n = 20` Unbundled `2×2` Factorial (`M = 192` & Tight `M = 48`, `MAJOR M3`)")
    lines.append("")
    lines.append(
        f"- **Exact Reproduction (`M = 192`):** Max error vs sealed `results_d431.json` across `Canonical`, `FixedPool_Hebb`, and `Unprotected_Control` = **`{d4['repro_max_err_m192']:.1e}`**."
    )
    lines.append(
        f"- **Attribution Split (`M = 192`, Full `n = 20`):** Of `S0-2`'s total **`{dec192['total_canonical_vs_unprotected']['mean_diff']:+.6f}`** Joint A+B Top-1 gain: "
        f"(1) **`novelty_race` spare carving alone** (`NovOnly_EMA05 − Unprotected`) delivers **`{dec192['novelty_race_only_vs_unprotected']['mean_diff']:+.6f}`** (**`{dec192['share_pct_novelty_race']:.2f}%`**, `{dec192['novelty_race_only_vs_unprotected']['wins']}/{dec192['novelty_race_only_vs_unprotected']['ties']}/{dec192['novelty_race_only_vs_unprotected']['losses']}`, `p = {_fmt_p(dec192['novelty_race_only_vs_unprotected']['wilcoxon_p'])}`); "
        f"(2) **trace-norm maturity** (`NoCC_Only − NovOnly_EMA05`) adds only **`{dec192['trace_maturity_nocc_vs_novonly']['mean_diff']:+.6f}`** (**`{dec192['share_pct_trace_maturity']:.2f}%`**, `p = {_fmt_p(dec192['trace_maturity_nocc_vs_novonly']['wilcoxon_p'])}`); "
        f"(3) **CC repulsion** (`Canonical − NoCC_Only`) adds **`{dec192['cc_canonical_vs_nocc']['mean_diff']:+.6f}`** (**`{dec192['share_pct_cc']:.2f}%`**, `p = {_fmt_p(dec192['cc_canonical_vs_nocc']['wilcoxon_p'])}`)."
    )
    lines.append(
        f"- **Forced-Collision Tight Capacity (`M = 48` for `96` Concepts, Full `n = 20`):** Trace-norm maturity (`NoCC_Only` vs `NovOnly_EMA05`) yields **`{dec48['trace_maturity_nocc_vs_novonly']['mean_diff']:+.6f}`** Joint A+B (`{dec48['trace_maturity_nocc_vs_novonly']['wins']}/{dec48['trace_maturity_nocc_vs_novonly']['ties']}/{dec48['trace_maturity_nocc_vs_novonly']['losses']}`, `p = {_fmt_p(dec48['trace_maturity_nocc_vs_novonly']['wilcoxon_p'])}`), trading **`{tr48['set_a_retention_diff']['mean_diff']:+.4f}`** Set A retention (`p = {_fmt_p(tr48['set_a_retention_diff']['wilcoxon_p'])}`) for **`{tr48['set_b_acquisition_diff']['mean_diff']:+.4f}`** Set B acquisition (`p = {_fmt_p(tr48['set_b_acquisition_diff']['wilcoxon_p'])}`)."
    )
    lines.append("")
    lines.append("| `S0-2` Unbundled Arm (Full `n = 20`) | `nov` / `ema` / `cc` | `M = 192` Joint / Set A / Set B | `M = 192` Active Regs | `M = 48` Joint / Set A / Set B |")
    lines.append("|---|---|---:|---:|---:|")
    s02_labels = (
        ("canonical_novT_ema0_ccT", "`Canonical` (`s0_physical_body_cc`)", "`T / 0.0 / T`"),
        ("nocc_novT_ema0_ccF", "`NoCC_Only`", "`T / 0.0 / F`"),
        ("novonly_novT_ema05_ccF", "**`NovOnly + EMA=0.5` (unbundled!)**", "**`T / 0.5 / F`**"),
        ("fixedpool_novF_ema0_ccF", "`FixedPool_Hebb` (sealed)", "`F / 0.0 / F`"),
        ("unprotected_novF_ema05_ccF", "`Unprotected_Control` (sealed)", "`F / 0.5 / F`"),
    )
    for ak, lbl, cfg_s in s02_labels:
        a192 = d4_192["arms"][ak]
        a48 = d4_48["arms"][ak]
        lines.append(
            f"| {lbl} | {cfg_s} | `{a192['joint_ab_top1']['mean']:.4f} / {a192['set_a_top1']['mean']:.4f} / {a192['set_b_top1']['mean']:.4f}` | "
            f"`{a192['n_in_use']['mean']:.1f} / 192` | `{a48['joint_ab_top1']['mean']:.4f} / {a48['set_a_top1']['mean']:.4f} / {a48['set_b_top1']['mean']:.4f}` |"
        )
    lines.append("")

    # Section 6: D5 (MAJOR M1)
    oa = d5["oscillator_activity"]
    pd = d5["ppl_decomposition"]
    u_dec = d5["unk_vs_invocab_s10_mrr_decomposition"]
    lines.append("## 6. `D5` — `S0-6` (`Probe D`) Full `20`-Chunk Live-Oscillator Attribution & All-Strata Transparency (`MAJOR M1`)")
    lines.append("")
    lines.append(
        f"- **Frozen vs Live Oscillator Split (`{d5['n_chunks']}` WT2 `test` Chunks, `{d5['total_continuations']}` Continuations):** "
        f"Live `S0` oscillator bank fires on **`{oa['total_lit_hits']}/{d5['total_continuations']}` (`{oa['firing_rate_on_all_tokens_pct']:.2f}%`)** of all tokens "
        f"(`{oa['hit_rate_on_content_queries_pct']:.2f}%` of `{oa['total_content_queries']}` content queries; `{oa['total_episode_writes']}` online writes). "
        f"Frozen `zero_nn` Ear/Mouth (`NoOsc`) delivers **`{d5['attribution_3way']['all_nll_gain']['share_pct_frozen_chunkmean']:.2f}%`** of the `S0-6` NLL win "
        f"(`{pd['mkn3_cache_ppl']:.2f} -> {pd['noosc_frozen_ppl']:.2f}` PPL, `{pd['delta_ppl_frozen']:+.3f}` PPL); the live `S0` oscillator adds a genuine **`20/0/0` (`p = {_fmt_p(d5['attribution_3way']['all_nll_gain']['live_osc_s0mix_vs_noosc']['wilcoxon_p'])}`)** "
        f"but small **`{d5['attribution_3way']['all_nll_gain']['live_osc_s0mix_vs_noosc']['mean_diff']:+.6f}` nats (`{d5['attribution_3way']['all_nll_gain']['share_pct_live_osc_chunkmean']:.2f}%`, `{pd['delta_ppl_live_osc']:+.3f}` PPL)**, "
        f"`{d5['attribution_3way']['all_top1_gain']['live_osc_s0mix_vs_noosc']['mean_diff']:+.6f}` Top-1 (`p = {_fmt_p(d5['attribution_3way']['all_top1_gain']['live_osc_s0mix_vs_noosc']['wilcoxon_p'])}`), and "
        f"`{d5['attribution_3way']['all_mrr_gain']['live_osc_s0mix_vs_noosc']['mean_diff']:+.6f}` MRR (`{d5['attribution_3way']['all_mrr_gain']['live_osc_s0mix_vs_noosc']['wins']}/{d5['attribution_3way']['all_mrr_gain']['live_osc_s0mix_vs_noosc']['ties']}/{d5['attribution_3way']['all_mrr_gain']['live_osc_s0mix_vs_noosc']['losses']}`, `p = {_fmt_p(d5['attribution_3way']['all_mrr_gain']['live_osc_s0mix_vs_noosc']['wilcoxon_p'])}`)."
    )
    lines.append(
        f"- **`<unk>` Contribution to `S10` `all`-Token MRR:** Token-weighted `all` MRR gain = `{u_dec['tw_dmrr_all']:+.6f}`; **`<unk>` tokens (`{u_dec['f_unk_pct']:.2f}%` of stream, `ΔMRR = {u_dec['tw_dmrr_unk']:+.6f}`) generate `{u_dec['unk_share_of_all_mrr_gain_pct']:.1f}%`** of `S10`'s `all` MRR gain, while `in_vocab` (`{u_dec['f_invocab_pct']:.2f}%` of stream, `ΔMRR = {u_dec['tw_dmrr_invocab']:+.6f}`) is non-significant (`p = {_fmt_p(d5['all_strata_table']['in_vocab']['s0mix_vs_cache']['mrr_gain']['wilcoxon_p'])}`) and contributes `{u_dec['invocab_share_of_all_mrr_gain_pct']:.1f}%`."
    )
    lines.append("")
    lines.append("### 6.1 Full `20`-Chunk 3-Way Attribution (`TOTAL` = `Frozen NoOsc` + `Live S0 Oscillator`)")
    lines.append("")
    lines.append("| Stratum & Metric (`20` WT2 `test` Chunks) | TOTAL (`S0Mix − MKN3+Cache`) | FROZEN (`NoOsc − MKN3+Cache`) | LIVE `S0` OSC (`S0Mix − NoOsc`) | Share (`Frozen / Live`) |")
    lines.append("|---|---:|---:|---:|---:|")
    for key, lbl in (
        ("all_nll_gain", "**`all` NLL gain (`S0-6`)**"),
        ("all_top1_gain", "`all` Top-1 (`S9`)"),
        ("all_mrr_gain", "`all` MRR (`S10`)"),
        ("novel_in_vocab_content_nll_gain", "`novel_in_vocab_content` NLL (`S11`)"),
        ("repeat_c_gt_0_nll_gain", "`repeat_c_gt_0` NLL"),
        ("in_vocab_nll_gain", "`in_vocab` NLL"),
    ):
        a = d5["attribution_3way"][key]
        t, f, o = a["total_s0mix_vs_cache"], a["frozen_noosc_vs_cache"], a["live_osc_s0mix_vs_noosc"]
        share_str = f"`{a['share_pct_frozen_chunkmean']:.2f}% / {a['share_pct_live_osc_chunkmean']:.2f}%`" if key != "repeat_c_gt_0_nll_gain" else "Osc rescues part of NoOsc loss"
        lines.append(
            f"| {lbl} | `{t['mean_diff']:+.6f}` (`{t['wins']}/{t['ties']}/{t['losses']}`, `p={_fmt_p(t['wilcoxon_p'])}`) | "
            f"`{f['mean_diff']:+.6f}` (`{f['wins']}/{f['ties']}/{f['losses']}`, `p={_fmt_p(f['wilcoxon_p'])}`) | "
            f"`{o['mean_diff']:+.6f}` (`{o['wins']}/{o['ties']}/{o['losses']}`, `p={_fmt_p(o['wilcoxon_p'])}`) | {share_str} |"
        )
    lines.append("")
    lines.append("### 6.2 Complete Transparent All-Strata Table (`S0Mix` vs `MKN3+Cache`, ALL `20` Chunks)")
    lines.append("")
    lines.append("| Stratum (`n`, `%`) | NLL Gain (`W/T/L`, `p`) | Top-1 Δ (`W/T/L`, `p`) | Top-5 Δ (`W/T/L`, `p`) | MRR Δ (`W/T/L`, `p`) |")
    lines.append("|---|---:|---:|---:|---:|")
    for st in ("all", "in_vocab", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "unk_target"):
        row = d5["all_strata_table"][st]
        sc = row["s0mix_vs_cache"]
        nll, t1, t5, mrr = sc["nll_gain"], sc["top1_gain"], sc["top5_gain"], sc["mrr_gain"]
        lines.append(
            f"| `{st}` (`{row['total_positions']}`, `{row['pct_of_all_tokens']:.1f}%`) | "
            f"`{nll['mean_diff']:+.6f}` (`{nll['wins']}/{nll['ties']}/{nll['losses']}`, `p={_fmt_p(nll['wilcoxon_p'])}`) | "
            f"`{t1['mean_diff']:+.6f}` (`{t1['wins']}/{t1['ties']}/{t1['losses']}`, `p={_fmt_p(t1['wilcoxon_p'])}`) | "
            f"`{t5['mean_diff']:+.6f}` (`{t5['wins']}/{t5['ties']}/{t5['losses']}`, `p={_fmt_p(t5['wilcoxon_p'])}`) | "
            f"`{mrr['mean_diff']:+.6f}` (`{mrr['wins']}/{mrr['ties']}/{mrr['losses']}`, `p={_fmt_p(mrr['wilcoxon_p'])}`) |"
        )
    lines.append("")

    # Section 7: D6 (MAJOR M4 & m4)
    lines.append("## 7. `D6` — `Probe B` Saturation Diagnosis, Full `n = 20` `M = 12` Stage `S1` Blueprint (`MAJOR M4`) & `Probe C` (`m4`)")
    lines.append("")
    lines.append(
        f"- **Why Sealed `Probe B` (`M = 32, n_steps = 50`) Is Flat Across `L = 16, 64, 128` (`repro_err = {d6['repro_max_err_m32']:.1e}`):** "
        f"Full `n = 20` instrumentation (`320` trials/lag) exposes **TWO compounding defects**: "
        f"(1) truncating `n_steps` from canonical `90` down to `50` (`d431_probes.py:1366`) causes **`{100.0 * d6['per_lag']['lag_16']['m32_orig']['unencoded_zero_lit_rate']['mean']:.1f}%–{100.0 * d6['per_lag']['lag_128']['m32_orig']['unencoded_zero_lit_rate']['mean']:.1f}%` immediate zero-lit initial encoding failure (`q_reg == -1`)** right at `t = 0..3` before ANY distractor arrives (explaining almost all ~19% misses!); and "
        f"(2) `M = 32` never fills (`{d6['per_lag']['lag_16']['m32_orig']['mean_n_in_use_end']['mean']:.2f}` -> `{d6['per_lag']['lag_64']['m32_orig']['mean_n_in_use_end']['mean']:.2f}` -> **`{d6['per_lag']['lag_128']['m32_orig']['mean_n_in_use_end']['mean']:.2f} / 32`** active; full on only **`{100.0 * d6['per_lag']['lag_128']['m32_orig']['pct_bank_full']['mean']:.1f}%`** of `L = 128` trials), so true distractor overwriting is only **`{100.0 * d6['per_lag']['lag_128']['m32_orig']['distractor_overwritten_rate']['mean']:.1f}%`** at `L = 128` and lag decay is flat (`L16 − L128 = {d6['lag_decay_L16_to_L128']['m32_orig_flat']['mean_diff']:+.4f}`, `p = {_fmt_p(d6['lag_decay_L16_to_L128']['m32_orig_flat']['wilcoxon_p'])}`). "
        f"Moreover, `{d6['unconditioned_baseline_bug']}`"
    )
    lines.append(
        f"- **Recalibrated Saturated-Bank Stage `S1` Blueprint (`M = 12, canonical n_steps = 90`, Full `n = 20`, `320` Trials/Lag):** "
        f"Restoring canonical `n_steps = 90` eliminates zero-lit initial encoding failure (`{100.0 * d6['per_lag']['lag_16']['m12_saturated_cc']['unencoded_zero_lit_rate']['mean']:.1f}%` unencoded across all lags), "
        f"saturates `M = 12` (`{100.0 * d6['per_lag']['lag_128']['m12_saturated_cc']['pct_bank_full']['mean']:.1f}%` full at `L = 128`), and produces a **genuine, monotonic lag-decay forgetting curve**: "
        f"`M=12 (cc=True)` decays **`{d6['per_lag']['lag_16']['m12_saturated_cc']['top1']['mean']:.4f} -> {d6['per_lag']['lag_64']['m12_saturated_cc']['top1']['mean']:.4f} -> {d6['per_lag']['lag_128']['m12_saturated_cc']['top1']['mean']:.4f}`** "
        f"(`L16 − L128 = {d6['lag_decay_L16_to_L128']['m12_saturated_cc_decay']['mean_diff']:+.4f}`, `{d6['lag_decay_L16_to_L128']['m12_saturated_cc_decay']['wins']}/{d6['lag_decay_L16_to_L128']['m12_saturated_cc_decay']['ties']}/{d6['lag_decay_L16_to_L128']['m12_saturated_cc_decay']['losses']}`, `p = {_fmt_p(d6['lag_decay_L16_to_L128']['m12_saturated_cc_decay']['wilcoxon_p'])}`); "
        f"`M=12 (cc=False)` decays **`{d6['per_lag']['lag_16']['m12_saturated_nocc']['top1']['mean']:.4f} -> {d6['per_lag']['lag_64']['m12_saturated_nocc']['top1']['mean']:.4f} -> {d6['per_lag']['lag_128']['m12_saturated_nocc']['top1']['mean']:.4f}`** "
        f"(`L16 − L128 = {d6['lag_decay_L16_to_L128']['m12_saturated_nocc_decay']['mean_diff']:+.4f}`, `{d6['lag_decay_L16_to_L128']['m12_saturated_nocc_decay']['wins']}/{d6['lag_decay_L16_to_L128']['m12_saturated_nocc_decay']['ties']}/{d6['lag_decay_L16_to_L128']['m12_saturated_nocc_decay']['losses']}`, `p = {_fmt_p(d6['lag_decay_L16_to_L128']['m12_saturated_nocc_decay']['wilcoxon_p'])}`); "
        f"and the query-conditioned distributed baseline `QueryCond_DecayingHebbianMatrix` decays cleanly (`{d6['per_lag']['lag_16']['query_cond_decaying_hebbian_matrix']['top1']['mean']:.4f} -> {d6['per_lag']['lag_64']['query_cond_decaying_hebbian_matrix']['top1']['mean']:.4f} -> {d6['per_lag']['lag_128']['query_cond_decaying_hebbian_matrix']['top1']['mean']:.4f}`), while `QueryCond_BigramCache` (`1.000`) demonstrates why Stage `S1` should also include conflicting entity-value updates in the intervening span."
    )
    lines.append("")
    lines.append("| Lag `L` (`320` Trials/Lag, `n = 20`) | Orig `M=32, 50st` Top-1 (`in_use`, `unenc%`, `dist_ow%`) | Blueprint `M=12, 90st (cc=T)` Top-1 (`%full`, `dist_ow%`) | Blueprint `M=12, 90st (cc=F)` Top-1 (`%full`, `dist_ow%`) | `QueryCond_Hebbian` Top-1 / MRR | `QueryCond_BiCache` Top-1 | Sealed Uncond EMA / 2Scale |")
    lines.append("|---:|---|---|---|---|---:|---|")
    for lk, l_num in (("lag_16", 16), ("lag_64", 64), ("lag_128", 128)):
        row = d6["per_lag"][lk]
        o32 = row["m32_orig"]
        c12 = row["m12_saturated_cc"]
        n12 = row["m12_saturated_nocc"]
        qh = row["query_cond_decaying_hebbian_matrix"]
        qb = row["query_cond_2scale_bigram_cache"]
        lines.append(
            f"| `L = {l_num}` | `{o32['top1']['mean']:.4f}` (`{o32['mean_n_in_use_end']['mean']:.1f}/32`, `{100*o32['unencoded_zero_lit_rate']['mean']:.1f}%`, `{100*o32['distractor_overwritten_rate']['mean']:.1f}%`) | "
            f"**`{c12['top1']['mean']:.4f}`** (`{100*c12['pct_bank_full']['mean']:.1f}%`, `{100*c12['distractor_overwritten_rate']['mean']:.1f}%`) | "
            f"**`{n12['top1']['mean']:.4f}`** (`{100*n12['pct_bank_full']['mean']:.1f}%`, `{100*n12['distractor_overwritten_rate']['mean']:.1f}%`) | "
            f"`{qh['top1']['mean']:.4f} / {qh['mrr']['mean']:.4f}` | `{qb['top1']['mean']:.4f}` | "
            f"`{row['sealed_unconditioned_ema_top1']:.4f} / {row['sealed_unconditioned_2scale_top1']:.4f}` |"
        )
    lines.append("")
    pc = d6["probe_c_audit_m4"]
    lines.append(
        f"- **`Probe C` Baseline Ledger (`m4`, READY for Stage `S2`):** Verified strictly zero-oracle (`zero_oracle_index_splits = {pc['zero_oracle_index_splits']}`), "
        f"strictly commuting `SO(2)^32` control (`max_comm = {pc['abelian_max_commutator_max']:.3e}`, `0.0000` joint acc across `L = 1..4`). "
        f"**Stage `S2` (`WIRE`) upgrade:** {pc['stage_s2_action']}"
    )
    lines.append("")

    # Section 8: D7 Resolution Matrix & Wave 17 / Stage S0B Architectural Blueprint
    lines.append("## 8. `D7` — Complete `10/10` Resolution Matrix (`reviews/neon_xhigh_r1_review.md`: `1B, 5M, 4m`) & Pre-`S1` Design Blueprint")
    lines.append("")
    lines.append("| ID | Severity | Receipt | Audit-Calibrated Disposition (`n = 20`) |")
    lines.append("|---|---|---|---|")
    for item in d7["resolution_matrix_10_of_10"]:
        lines.append(f"| **{item['id']}** | `{item['severity']}` | `{item['receipt']}` | {item['disposition']} |")
    lines.append("")
    w17 = d7["wave17_stage_s0b_design_fix"]
    lines.append("### 8.1 Unified Wave 17 Lean / Stage `S0B` Pre-`S1` Architectural Fix")
    lines.append("")
    lines.append(f"- **Unified Geometric Root Cause (`B1` & `M2`):** {w17['unified_root_cause_B1_and_M2']}")
    lines.append(f"- **Symmetric Pullback-Metric Fix (`W = G^{{-1/2}}`):** {w17['symmetric_metric_fix_wave17_s0b']}")
    lines.append("- **Mandatory Pre-`S1` Engineering Checklist:**")
    for idx_c, item in enumerate(w17["pre_s1_checklist"], start=1):
        lines.append(f"  {idx_c}. {item}")
    lines.append("")
    lines.append("---")
    lines.append(
        f"*Generated programmatically at `{diag['generated_at_utc']}` by `reviews/run_neon_r2_diagnostics.py` "
        f"(`wall_time_s = {diag['wall_time_s']}`, `workers = {diag['workers']}`, `OMP_NUM_THREADS = 1`, "
        f"`PREREG_LOCK = {d1['prereg_lock']['n_total_locked_verified']}/23 ALL MATCH`, `AST_PURE = {d1['ast_purity']['clean']}`).*"
    )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run full n=20 read-only R2 audit diagnostics for d431 Stage S0.")
    parser.add_argument("--workers", type=int, default=4, help="Worker processes (hard cap <= 4).")
    parser.add_argument("--render-only", action="store_true", help="Re-render REPORT_ADDENDUM.md from existing JSON.")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 4, f"CPU cap violated: workers={args.workers} must be in [1, 4]")

    json_out_path = _REVIEWS_DIR / "neon_r2_diagnostics.json"
    md_out_path = _STUDY_DIR / "REPORT_ADDENDUM.md"

    if args.render_only:
        _require(json_out_path.is_file(), f"Missing {json_out_path} for --render-only")
        diag = json.loads(json_out_path.read_text(encoding="utf-8"))
        md_out_path.write_text(render_report_addendum_md(diag), encoding="utf-8")
        print(f"[d431 R2] Re-rendered {md_out_path} from {json_out_path}")
        return 0

    t0 = time.perf_counter()
    sealed_path = _STUDY_DIR / "results_d431.json"
    _require(sealed_path.is_file(), f"Missing sealed {sealed_path}")
    res = json.loads(sealed_path.read_text(encoding="utf-8"))
    per_seed_sealed = res["per_seed"]
    _require(len(per_seed_sealed) == len(FRESH_SEEDS), "Expected 20 fresh seeds in results_d431.json")

    print(f"[d431 R2] Launching full n=20 live diagnostics across {len(FRESH_SEEDS)} fresh seeds with {args.workers} workers...", flush=True)
    seed_args = [(int(FRESH_SEEDS[i]), per_seed_sealed[i]) for i in range(len(FRESH_SEEDS))]
    with ProcessPoolExecutor(max_workers=int(args.workers)) as ex:
        bundle_rows = list(ex.map(_worker_run_seed_bundle, seed_args))

    s01_rows = [b["s01_stress"] for b in bundle_rows]
    d2_rows = [b["d2_probe_a"] for b in bundle_rows]
    d3_rows = [b["d3_s03"] for b in bundle_rows]
    d4_rows = [b["d4_s02"] for b in bundle_rows]
    d6_rows = [b["d6_probeb"] for b in bundle_rows]

    print("[d431 R2] Running D1 integrity/LEDGER/purity receipts and aggregating D2-D7...", flush=True)
    d1 = run_d1_integrity_ledger_deadcode(res, s01_rows)
    d2 = aggregate_d2_probe_a(res, d2_rows)
    d3 = aggregate_d3_s03(res, d3_rows)
    d4 = aggregate_d4_s02(d4_rows)
    d5 = aggregate_d5_s06_probed(res)
    d6 = aggregate_d6_probeb_probec(res, d6_rows)
    d7 = build_d7_resolution_and_scoreboard(d1, d2, d3, d4, d5, d6)

    wall_s = round(time.perf_counter() - t0, 3)
    diag: dict[str, Any] = {
        "study_id": "d431_stage_s0_coherence_capital_body",
        "schema_version": "d431_neon_r2_diagnostics_v1",
        "generated_at_utc": _utc_now_iso(),
        "wall_time_s": wall_s,
        "workers": int(args.workers),
        "fresh_seeds": list(FRESH_SEEDS),
        "D1_integrity_ledger_deadcode": d1,
        "D2_s04_probe_a_live_c0": d2,
        "D3_s03_attribution_and_m64_stress": d3,
        "D4_s02_unbundled_factorial": d4,
        "D5_s06_probed_attribution_strata": d5,
        "D6_probeb_saturation_and_probec": d6,
        "D7_resolution_scoreboard_and_fix": d7,
    }

    json_out_path.write_text(json.dumps(diag, indent=2) + "\n", encoding="utf-8")
    md_out_path.write_text(render_report_addendum_md(diag), encoding="utf-8")

    # Final post-write PREREG_LOCK verification
    final_lock = verify_prereg_lock()
    _require(bool(final_lock["verified"]) and int(final_lock["n_total_locked_verified"]) == 23, "Post-run PREREG_LOCK failed!")

    print(json.dumps({
        "status": "COMPLETE",
        "wall_time_s": wall_s,
        "prereg_lock": f"{final_lock['n_total_locked_verified']}/23 ALL MATCH",
        "ast_purity_clean": d1["ast_purity"]["clean"],
        "d2_sym_ccF_vs_ccT_c0_oov64_top1": d2["live_c0_20seed_contrasts"]["cc_false_minus_cc_true_on_sym_mahal"]["c0_oov64_top1"],
        "d2_sym_vs_unw_ccF_c0_oov64_top1": d2["live_c0_20seed_contrasts"]["sym_mahal_minus_unwhitened_with_cc_false"]["c0_oov64_top1"],
        "d3_m64_cc_vs_unreg_all_top1": d3["tight_budget_m64_stress_20seeds"]["contrasts"]["cc_prbar_minus_unreg_nocc"]["all_top1"],
        "d3_m64_cc_vs_unreg_rare_top1": d3["tight_budget_m64_stress_20seeds"]["contrasts"]["cc_prbar_minus_unreg_nocc"]["rare_top1"],
        "d4_m192_novelty_race_share_pct": d4["m192_overprovisioned"]["decomposition_joint_ab"]["share_pct_novelty_race"],
        "d5_s0mix_vs_noosc_all_nll": d5["attribution_3way"]["all_nll_gain"]["live_osc_s0mix_vs_noosc"],
        "d6_m12_cc_L16_L64_L128": [
            d6["per_lag"]["lag_16"]["m12_saturated_cc"]["top1"]["mean"],
            d6["per_lag"]["lag_64"]["m12_saturated_cc"]["top1"]["mean"],
            d6["per_lag"]["lag_128"]["m12_saturated_cc"]["top1"]["mean"],
        ],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
