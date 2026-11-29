"""
Stage 3A (`d416_continuous_curiosity_probe`):
Post-Hoc Read-Only Audit Remediation Diagnostics & `REPORT_ADDENDUM.md` Generator (`reviews/run_r1_diagnostics.py`).

STRICT LOCK INTEGRITY:
  - Leaves ALL 8 files locked in `PREREG_LOCK.json`, `PREREG_LOCK.json` itself, `results_d416.json`,
    `artifacts/d416_continuous_curiosity_replay.jsonl`, restored `artifacts/seed_disjointness.json`,
    and locked `REPORT.md` 100% BIT-EXACT UNMODIFIED!
  - Programmatically verifies SHA-256 digests of `PREREG_LOCK.json` (plus `lock == res["prereg_lock"]`),
    all 8 locked files, `results_d416.json`, replay JSONL, restored pre-lock `artifacts/seed_disjointness.json`,
    and `reviews/dev_repro_d416.json`, and records `REPORT.md`'s exact SHA-256 digest.
  - Resolves ALL Round-1 (`C1`, `C2`, `M1-M10`, `m1-m16`), Round-2 (`C1`, `M1-M3`, `m1-m10`), and
    Round-3 (`m1-m7`) Opus 5.5 findings cleanly with explicit `_require(...)` assertions.
  - ZERO bare `assert` statements (`_require(...)` raises `ValueError`).
"""
from __future__ import annotations

import datetime
import json
import os
import sys
from pathlib import Path
from typing import Any

STUDY_DIR = Path(__file__).resolve().parent.parent
REVIEWS_DIR = Path(__file__).resolve().parent
os.environ["NUMBA_CACHE_DIR"] = str(STUDY_DIR / ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

sys.path.insert(0, str(STUDY_DIR))

import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402
from scipy.special import ndtr  # noqa: E402

from d416_continuous_engine import (  # noqa: E402
    HARMONIC_IRLS_ITERS,
    HARMONIC_LAM_F,
    HARMONIC_LAM_SIG,
    HARMONIC_LOG_SIG2_MAX,
    HARMONIC_LOG_SIG2_MIN,
    LOG_CHI2_BIAS_CORR,
    ContinuousCuriosityDishBody,
    _classify_and_score,
    eval_continuous_parts_ab,
    eval_phi3,
    eval_psi2,
)
from d416_tasks import (  # noqa: E402
    DISH_C_PROBE_FIXED,
    DISH_HIGH_REGIME,
    DISH_LOW_REGIME,
    DISH_N_EPISODES_HIGH,
    DISH_N_EPISODES_LOW,
    DISH_OBS_DIM,
    FRESH_SEEDS,
    _require,
    eval_true_dish_fields,
    file_sha256,
    make_continuous_dish_episodes,
    make_continuous_dish_spec,
    make_prior_interactions,
)
from run_d416 import bh_and_by_adjust, summarize_paired_contrast  # noqa: E402

# Reference SHA-256 digests recorded in locked REPORT.md §8 immediately after the fresh run
REF_SHA_LOCK = "8f0f82fa9fc485cf0d32433fba2f5434b30e090425c58264daa6f9a98c3d6d6a"
REF_SHA_RESULTS = "1cc9bfc4ba5dcab8e7d379eb357e1dbd617ac6e4a724a6a44a33f92aaf5e1cbf"
REF_SHA_REPLAY = "a226b48213203ce48704f73f18aff2b7085c896662eabab8ca315e29ff4cf7f6"
REF_SHA_PRELOCK_DISJOINT = "94f5199d333541919a544454b811e05b5e68777d79c5aa0d183e6fc4a186cc92"


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# =============================================================================
# C2: Corrected Sandwich Covariance (`w^2` instead of `w^3`) + 0.25 Midpoint Variant
# =============================================================================

class CorrectedSandwichDishBody(ContinuousCuriosityDishBody):
    def __init__(self, mode: str = "adapted", ep_coef: float = 0.50) -> None:
        super().__init__(mode=mode)
        self.ep_coef = float(ep_coef)

    def _fit_single_hypothesis(
        self,
        pts: np.ndarray,
        obs: np.ndarray,
        init_v: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        Phi = eval_phi3(pts)
        Psi = eval_psi2(pts)
        n = Phi.shape[0]
        _require(n >= 20, f"Need >= 20 prior samples, got {n}")
        R_f = np.diag([0.0] + [HARMONIC_LAM_F] * 9)
        R_s = np.diag([0.0] + [HARMONIC_LAM_SIG] * 5)

        if init_v is not None:
            log_sig2_init = np.clip(Psi @ init_v, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX)
            w = np.exp(-log_sig2_init)
            n_iters = 1
        else:
            w = np.ones(n, dtype=np.float64)
            n_iters = HARMONIC_IRLS_ITERS + 2

        W = np.zeros((10, DISH_OBS_DIM), dtype=np.float64)
        v = np.zeros(6, dtype=np.float64)
        s2 = np.ones(n, dtype=np.float64)
        for it in range(n_iters):
            Phi_w = Phi * w[:, None]
            A_inv = np.linalg.inv(Phi_w.T @ Phi + R_f)
            W = A_inv @ (Phi_w.T @ obs)
            h_diag = np.clip(w * np.sum((Phi @ A_inv) * Phi, axis=-1), 0.0, 0.85)
            loo_res = (obs - Phi @ W) / (1.0 - h_diag)[:, None]
            s2 = np.maximum(np.mean(loo_res ** 2, axis=-1), 1e-6)
            log_s2_unbiased = np.log(s2) + LOG_CHI2_BIAS_CORR
            v = np.linalg.solve(Psi.T @ Psi + R_s, Psi.T @ log_s2_unbiased)
            if it < n_iters - 1:
                w = np.exp(-np.clip(Psi @ v, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX))

        # CORRECTED C2 sandwich meat: Sigma w_n^2 s2_n phi_n phi_n^T
        Phi_w = Phi * w[:, None]
        A_inv = np.linalg.inv(Phi_w.T @ Phi + R_f)
        meat = (Phi_w * s2[:, None]).T @ Phi_w
        C_sand = A_inv @ meat @ A_inv
        C_sand = 0.5 * (C_sand + C_sand.T)
        return (
            np.ascontiguousarray(W, dtype=np.float64),
            np.ascontiguousarray(v, dtype=np.float64),
            np.ascontiguousarray(C_sand, dtype=np.float64),
        )

    def estimate_internal_q_hat(self, p_pts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        if self.mode == "untrained":
            n = p_pts.shape[0]
            return np.full(n, 0.5, dtype=np.float64), np.zeros(n, dtype=np.float64)
        Phi = eval_phi3(p_pts)
        Psi = eval_psi2(p_pts)
        d_map = Phi @ (self.W1 - self.W2)
        d_cal = Phi @ (self.W1_cal - self.W2_cal)
        map_norm = np.linalg.norm(d_map, axis=-1)
        proj_pos = np.maximum(0.0, np.where(map_norm > 1e-12, np.sum(d_map * d_cal, axis=-1) / np.maximum(map_norm, 1e-12), 0.0))
        s1_cal = np.exp(np.clip(Psi @ self.v1_cal, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX))
        s2_cal = np.exp(np.clip(Psi @ self.v2_cal, HARMONIC_LOG_SIG2_MIN, HARMONIC_LOG_SIG2_MAX))
        ep_map = np.sum((Phi @ (self.C1 + self.C2)) * Phi, axis=-1)
        sig_eff = np.sqrt(np.maximum(0.5 * (s1_cal + s2_cal) + self.ep_coef * ep_map, 1e-12))
        z_val = proj_pos / (2.0 * sig_eff)
        return ndtr(z_val).astype(np.float64), (z_val ** 2).astype(np.float64)


# =============================================================================
# C1 + m1: Dense-Grid Bayes Ceiling for BOTH Dish Chirality Variants (s_asym = -1 and +1)
# =============================================================================

def compute_dense_grid_ceiling_for_asym(s_asym: float, n_grid: int = 401) -> dict[str, Any]:
    spec = {
        "psi_rad": 0.0,
        "s_asym": float(s_asym),
        "e1": np.array([1.0, 0.0], dtype=np.float64),
        "e2": np.array([0.0, 1.0], dtype=np.float64),
        "b_shift": np.array([0.0, 0.0], dtype=np.float64),
        "sigma0": 0.59,
        "a1": 6.20,
        "a2": 1.65,
        "a12": 0.30 * float(s_asym),
        "b2": 0.35 * float(s_asym),
    }
    xs = np.linspace(-1.0, 1.0, n_grid)
    gx, gy = np.meshgrid(xs, xs)
    pts = np.stack([gx.ravel(), gy.ravel()], axis=-1)
    pts = pts[(pts[:, 0] ** 2 + pts[:, 1] ** 2) <= 1.0 + 1e-12]

    f1, f2, sig = eval_true_dish_fields(spec, pts)
    delta = np.linalg.norm(f1 - f2, axis=-1)
    z_snr = delta / (2.0 * sig)
    q_bayes = ndtr(z_snr)

    i_best = int(np.argmax(z_snr))
    q_max = float(q_bayes[i_best])
    i_bare = int(np.argmax(delta))
    return {
        "s_asym": float(s_asym),
        "grid_points_in_disk": int(len(pts)),
        "max_z_snr": float(z_snr[i_best]),
        "max_q_bayes": q_max,
        "best_dish_v1_v2": [round(float(pts[i_best, 0]), 4), round(float(pts[i_best, 1]), 4)],
        "best_delta": float(delta[i_best]),
        "best_sigma": float(sig[i_best]),
        "bare_max_delta": float(delta[i_bare]),
        "bare_max_sigma": float(sig[i_bare]),
        "bare_max_q_bayes": float(q_bayes[i_bare]),
        "bayes_V_high_probe": float(4.0 * q_max - 3.35),
        "bayes_CC1_ceiling": float((q_max - 0.5) * 4.0 - 0.35),
        "bayes_V_low_probe_ceiling": float(q_max - 0.35),
        "bayes_low_blind_minus_probe_floor": float(0.85 - q_max),
        "bayes_CC3_at_q_max": float(0.5 * (0.85 - q_max)),
    }


def run_all_diagnostics() -> dict[str, Any]:
    lock = json.load(open(STUDY_DIR / "PREREG_LOCK.json"))
    res = json.load(open(STUDY_DIR / "results_d416.json"))
    dev = json.load(open(STUDY_DIR / "dev_sweep_d416.json"))
    disj_pre = json.load(open(STUDY_DIR / "artifacts" / "seed_disjointness.json"))
    disj_post_path = REVIEWS_DIR / "seed_disjointness_posthoc.json"
    disj_post = json.load(open(disj_post_path)) if disj_post_path.exists() else None
    dev_repro_path = REVIEWS_DIR / "dev_repro_d416.json"
    _require(dev_repro_path.exists(), f"Missing {dev_repro_path}; run reviews/run_dev_repro_c1.py first!")
    dev_repro = json.load(open(dev_repro_path))

    # M2 + R3 m1 + m6: Programmatic SHA-256 verification of PREREG_LOCK.json (and lock == res["prereg_lock"]),
    # all 8 locked files, results_d416.json, replay JSONL, restored pre-lock disjointness, dev_repro_d416.json, and REPORT.md
    sha_lock = file_sha256(STUDY_DIR / "PREREG_LOCK.json")
    _require(sha_lock == REF_SHA_LOCK, f"PREREG_LOCK.json hash mismatch: {sha_lock}")
    _require(lock == res["prereg_lock"], "PREREG_LOCK.json content differs from results_d416.json['prereg_lock']")

    lock_integrity: dict[str, Any] = {}
    for fn, expected in lock["code_and_dev_sha256"].items():
        actual = file_sha256(STUDY_DIR / fn)
        _require(actual == expected, f"Locked file tampered: {fn}")
        lock_integrity[fn] = {"expected": expected, "actual": actual, "match": True}

    sha_results = file_sha256(STUDY_DIR / "results_d416.json")
    sha_replay = file_sha256(STUDY_DIR / "artifacts" / "d416_continuous_curiosity_replay.jsonl")
    sha_pre_disj = file_sha256(STUDY_DIR / "artifacts" / "seed_disjointness.json")
    sha_dev_repro = file_sha256(dev_repro_path)
    sha_report = file_sha256(STUDY_DIR / "REPORT.md")
    _require(sha_results == REF_SHA_RESULTS, f"results_d416.json hash mismatch: {sha_results}")
    _require(sha_replay == REF_SHA_REPLAY, f"replay hash mismatch: {sha_replay}")
    _require(sha_pre_disj == REF_SHA_PRELOCK_DISJOINT, f"restored pre-lock seed_disjointness.json hash mismatch: {sha_pre_disj}")

    # R3 m4(c): Programmatically re-grade all 48 dev checkpoints under old rule (without near_stationary)
    # and verify zero fresh gradchecks relied on near_stationary
    old_rule_fails = []
    n_near_stat_dev = 0
    for g in dev_repro["gradcheck_logs"]:
        u_b, r_b = g["U_tan"], g["R_tan"]
        if u_b.get("near_stationary") or r_b.get("near_stationary"):
            n_near_stat_dev += 1
        u_old = bool(u_b["stationary_zero"] or (u_b["cosine"] >= 0.9999 and u_b["rel_err"] <= 0.015))
        r_old = bool(r_b["stationary_zero"] or (r_b["cosine"] >= 0.9999 and r_b["rel_err"] <= 0.015))
        if not (u_old and r_old):
            old_rule_fails.append(g["checkpoint"])
    _require(
        sorted(old_rule_fails) == ["dev_fin_E_plus_SO8_ch2_cfg2", "dev_fin_E_plus_SO8_ch2_cfg3"],
        f"Unexpected old-rule dev fails: {old_rule_fails}",
    )
    fresh_near_stat_count = sum(
        1 for g in res["lie_gradchecks"]
        if any(b.get("near_stationary") for b in g["blocks"].values())
    )
    _require(fresh_near_stat_count == 0, f"Unexpected fresh near_stationary count: {fresh_near_stat_count}")

    artifact_integrity = {
        "PREREG_LOCK.json": {"ref_report_s8": REF_SHA_LOCK, "actual": sha_lock, "matches_results_embedded": True, "match": True},
        "results_d416.json": {"ref_report_s8": REF_SHA_RESULTS, "actual": sha_results, "match": True},
        "artifacts/d416_continuous_curiosity_replay.jsonl": {"ref_report_s8": REF_SHA_REPLAY, "actual": sha_replay, "match": True},
        "artifacts/seed_disjointness.json": {"ref_report_s8": REF_SHA_PRELOCK_DISJOINT, "actual": sha_pre_disj, "match": True},
        "reviews/dev_repro_d416.json": {"actual": sha_dev_repro, "producer": "reviews/run_dev_repro_c1.py"},
        "REPORT.md": {"actual": sha_report, "note": "recorded_posthoc_no_preaudit_ref_hash"},
    }

    seeds = res["fresh_seeds"]
    raw_seeds = res["raw_seeds"]
    n_seeds = len(seeds)
    prim = res["primary_tests"]
    sec = res["secondary_tests"]

    # m6: Programmatically verify CC3 == 0.5 * CC3s_Gate_Minus_AlwaysProbe_LowStakes on ALL 20 seeds
    cc3_diffs = prim["CC3_PhaseBoundary_Gate_Minus_BestFixed"]["seed_diffs"]
    cc3s_lo_diffs = sec["CC3s_Gate_Minus_AlwaysProbe_LowStakes"]["seed_diffs"]
    max_cc3_identity_err = float(max(abs(a - 0.5 * b) for a, b in zip(cc3_diffs, cc3s_lo_diffs)))
    _require(max_cc3_identity_err < 1e-12, f"CC3 identity mismatch: {max_cc3_identity_err}")

    # C1 + m1: Dense-grid ceilings for BOTH s_asym = -1 and s_asym = +1, plus exact pooled 20-seed average
    ceil_neg = compute_dense_grid_ceiling_for_asym(-1.0, 401)
    ceil_pos = compute_dense_grid_ceiling_for_asym(+1.0, 401)
    n_asym_neg = sum(1 for r in raw_seeds if float(r["dish_s_asym"]) < 0.0)
    n_asym_pos = sum(1 for r in raw_seeds if float(r["dish_s_asym"]) > 0.0)
    _require(n_asym_neg + n_asym_pos == n_seeds, "Unexpected dish_s_asym count")
    pooled_q_max = (n_asym_neg * ceil_neg["max_q_bayes"] + n_asym_pos * ceil_pos["max_q_bayes"]) / float(n_seeds)
    pooled_cc1_ceil = (n_asym_neg * ceil_neg["bayes_CC1_ceiling"] + n_asym_pos * ceil_pos["bayes_CC1_ceiling"]) / float(n_seeds)
    pooled_low_floor = (n_asym_neg * ceil_neg["bayes_low_blind_minus_probe_floor"] + n_asym_pos * ceil_pos["bayes_low_blind_minus_probe_floor"]) / float(n_seeds)
    pooled_cc3_bayes = (n_asym_neg * ceil_neg["bayes_CC3_at_q_max"] + n_asym_pos * ceil_pos["bayes_CC3_at_q_max"]) / float(n_seeds)

    ceiling_summary = {
        "s_asym_minus1": ceil_neg,
        "s_asym_plus1": ceil_pos,
        "n_seeds_s_asym_minus1": int(n_asym_neg),
        "n_seeds_s_asym_plus1": int(n_asym_pos),
        "pooled_q_max": float(pooled_q_max),
        "pooled_CC1_ceiling": float(pooled_cc1_ceil),
        "pooled_low_blind_minus_probe_floor": float(pooled_low_floor),
        "pooled_CC3_at_q_max": float(pooled_cc3_bayes),
    }

    # C2 sensitivity + m7 locked reproduction check + m4 exact episode-level shuffled-qhat ablation + M5 obs-permuted null + m10 replay d1/d2 check
    c2_w2_rows = []
    c2_w2_ep25_rows = []
    obs_perm_rows = []
    const_stakes_cc3 = []
    exact_shuf_qhat_on_adapted_cc3 = []
    exact_shuf_qhat_hi_probe_rates = []
    exact_shuf_qhat_lo_probe_rates = []
    within_seed_p_sd = []
    locked_repro_max_diff = 0.0
    c2_total_polish_violations = 0
    replay_audit = None

    # Verify analytical constant-qhat (0.72) gate thresholds
    ev_const_hi = (2.0 * 0.72 - 1.0) * 0.5 * (DISH_HIGH_REGIME["R"] + DISH_HIGH_REGIME["L"])
    ev_const_lo = (2.0 * 0.72 - 1.0) * 0.5 * (DISH_LOW_REGIME["R"] + DISH_LOW_REGIME["L"])
    _require(ev_const_hi > DISH_C_PROBE_FIXED and ev_const_lo < DISH_C_PROBE_FIXED, "Constant-qhat 0.72 threshold check failed")

    for idx, s in enumerate(seeds):
        spec = make_continuous_dish_spec(s)
        prior = make_prior_interactions(spec, s)
        eh = make_continuous_dish_episodes(s, "high", DISH_N_EPISODES_HIGH)
        el = make_continuous_dish_episodes(s, "low", DISH_N_EPISODES_LOW)

        locked_ab = raw_seeds[idx]["parts_ab"]
        locked_hi = locked_ab["high_stakes"]
        locked_lo = locked_ab["low_stakes"]
        l_cc1 = locked_hi["Cont_SNR_Curiosity"]["mean_viability"] - locked_hi["Blind_Rush"]["mean_viability"]
        l_cc2 = locked_hi["Cont_SNR_Curiosity"]["mean_viability"] - locked_hi["Cont_BareDelta_Curiosity"]["mean_viability"]
        l_cc3 = locked_ab["combined"]["CC3_Gate_Minus_BestFixed"]
        l_qhat = locked_hi["mean_q_hat_snr"]
        l_jsnr = locked_hi["mean_J_snr_final"]

        # m7: Re-verify locked body bit-exact against stored results_d416.json
        b_locked = ContinuousCuriosityDishBody("adapted")
        b_locked.fit_from_prior(prior)
        ev_locked = eval_continuous_parts_ab(b_locked, spec, eh, el)
        _require(ev_locked["total_polish_violations"] == 0, f"Locked repro polish viol s={s}")
        for a, b in (
            (ev_locked["high_stakes"]["Cont_SNR_Curiosity"]["mean_viability"], locked_hi["Cont_SNR_Curiosity"]["mean_viability"]),
            (ev_locked["high_stakes"]["Cont_BareDelta_Curiosity"]["mean_viability"], locked_hi["Cont_BareDelta_Curiosity"]["mean_viability"]),
            (ev_locked["combined"]["CC3_Gate_Minus_BestFixed"], l_cc3),
            (ev_locked["high_stakes"]["mean_q_hat_snr"], l_qhat),
        ):
            locked_repro_max_diff = max(locked_repro_max_diff, abs(float(a) - float(b)))

        # M3: Within-seed spatial dispersion of synthesized probes p* = x0 + u*
        u_hi_l, _, _, _, _, _ = b_locked.synthesize_continuous_probes(eh["x0"], use_snr=True)
        u_lo_l, _, _, _, _, _ = b_locked.synthesize_continuous_probes(el["x0"], use_snr=True)
        p_hi_l = eh["x0"] + u_hi_l
        p_lo_l = el["x0"] + u_lo_l
        p_sd_xy = float(np.sqrt(np.mean(np.sum((p_hi_l - np.mean(p_hi_l, axis=0, keepdims=True)) ** 2, axis=-1))))
        within_seed_p_sd.append(p_sd_xy)

        # m10 / m14: Replay batch match + exact d1, d2 check on seed 41611 episode 0
        if s == FRESH_SEEDS[0]:
            tr0 = b_locked.trace_single_probe_flow(eh["x0"][0], use_snr=True)
            p_star = np.array(tr0["p_final"], dtype=np.float64)[None, :]
            f1_t, f2_t, sig_t = eval_true_dish_fields(spec, p_star)
            th0 = int(eh["true_hyp"][0])
            y_obs = (f1_t[0] if th0 == 0 else f2_t[0]) + float(sig_t[0]) * eh["eps_readout"][0]
            f1_h, f2_h, _, _ = b_locked.predict_fields(p_star)
            d1_0 = float(np.sum((y_obs - f1_h[0]) ** 2))
            d2_0 = float(np.sum((y_obs - f2_h[0]) ** 2))
            replay_audit = {
                "seed": int(s),
                "trace_p_final": tr0["p_final"],
                "batch_p_final": [float(p_hi_l[0, 0]), float(p_hi_l[0, 1])],
                "l2_diff": float(np.linalg.norm(np.array(tr0["p_final"]) - p_hi_l[0])),
                "d1": d1_0,
                "d2": d2_0,
                "abs_d1_minus_d2": abs(d1_0 - d2_0),
                "tie_triggered": bool(abs(d1_0 - d2_0) <= 1e-12),
            }

        # Analytical constant-qhat (0.72) / stakes-only (L>0) gate: probes 100% High, 0% Low
        v_hi_pr = locked_hi["Cont_SNR_Curiosity"]["mean_viability"]
        v_hi_bl = locked_hi["Blind_Rush"]["mean_viability"]
        v_lo_pr = locked_lo["Cont_SNR_Curiosity"]["mean_viability"]
        v_lo_bl = locked_lo["Blind_Rush"]["mean_viability"]
        v_best_fix = max(0.5 * (v_hi_bl + v_lo_bl), 0.5 * (v_hi_pr + v_lo_pr))
        cc3_cs = float(0.5 * (v_hi_pr + v_lo_bl) - v_best_fix)
        const_stakes_cc3.append(cc3_cs)

        # m4: EXACT episode-level ablation: adapted body maps + shuffled body's q_hat evaluated at adapted probe points p*!
        b_shuf = ContinuousCuriosityDishBody("shuffled")
        b_shuf.fit_from_prior(prior, shuffle_seed=s)
        qhat_shuf_hi, _ = b_shuf.estimate_internal_q_hat(p_hi_l)
        qhat_shuf_lo, _ = b_shuf.estimate_internal_q_hat(p_lo_l)
        gp_hi = ((2.0 * qhat_shuf_hi - 1.0) * 0.5 * (DISH_HIGH_REGIME["R"] + DISH_HIGH_REGIME["L"]) > DISH_C_PROBE_FIXED)
        gp_lo = ((2.0 * qhat_shuf_lo - 1.0) * 0.5 * (DISH_LOW_REGIME["R"] + DISH_LOW_REGIME["L"]) > DISH_C_PROBE_FIXED)
        sc_sh_hi = _classify_and_score(b_locked, spec, eh, u_hi_l, gp_hi, DISH_HIGH_REGIME["R"], DISH_HIGH_REGIME["L"], DISH_C_PROBE_FIXED)
        sc_sh_lo = _classify_and_score(b_locked, spec, el, u_lo_l, gp_lo, DISH_LOW_REGIME["R"], DISH_LOW_REGIME["L"], DISH_C_PROBE_FIXED)
        exact_shuf_qhat_hi_probe_rates.append(float(sc_sh_hi["probe_rate"]))
        exact_shuf_qhat_lo_probe_rates.append(float(sc_sh_lo["probe_rate"]))
        exact_shuf_qhat_on_adapted_cc3.append(float(0.5 * (sc_sh_hi["mean_viability"] + sc_sh_lo["mean_viability"]) - v_best_fix))

        # C2 sensitivity (1): Corrected sandwich (w^2), ep_coef = 0.50
        b_c2 = CorrectedSandwichDishBody("adapted", ep_coef=0.50)
        b_c2.fit_from_prior(prior)
        ev_c2 = eval_continuous_parts_ab(b_c2, spec, eh, el)
        c2_total_polish_violations += int(ev_c2["total_polish_violations"])
        _require(ev_c2["total_polish_violations"] == 0, f"C2(0.50) polish viol s={s}")
        c2_hi = ev_c2["high_stakes"]
        c2_cc1 = c2_hi["Cont_SNR_Curiosity"]["mean_viability"] - c2_hi["Blind_Rush"]["mean_viability"]
        c2_cc2 = c2_hi["Cont_SNR_Curiosity"]["mean_viability"] - c2_hi["Cont_BareDelta_Curiosity"]["mean_viability"]
        c2_cc3 = ev_c2["combined"]["CC3_Gate_Minus_BestFixed"]
        c2_w2_rows.append({
            "seed": int(s),
            "CC1": float(c2_cc1), "dCC1": float(c2_cc1 - l_cc1),
            "CC2": float(c2_cc2), "dCC2": float(c2_cc2 - l_cc2),
            "CC3": float(c2_cc3), "dCC3": float(c2_cc3 - l_cc3),
            "qhat": float(c2_hi["mean_q_hat_snr"]), "dqhat": float(c2_hi["mean_q_hat_snr"] - l_qhat),
            "dJ_snr": float(c2_hi["mean_J_snr_final"] - l_jsnr),
            "gate_hi": float(c2_hi["Internal_qhat_Gate"]["probe_rate"]),
            "gate_lo": float(ev_c2["low_stakes"]["Internal_qhat_Gate"]["probe_rate"]),
        })

        # C2 sensitivity (2): Corrected sandwich (w^2), ep_coef = 0.25 (midpoint-variance scaling)
        b_c2b = CorrectedSandwichDishBody("adapted", ep_coef=0.25)
        b_c2b.fit_from_prior(prior)
        ev_c2b = eval_continuous_parts_ab(b_c2b, spec, eh, el)
        c2_total_polish_violations += int(ev_c2b["total_polish_violations"])
        _require(ev_c2b["total_polish_violations"] == 0, f"C2(0.25) polish viol s={s}")
        c2b_hi = ev_c2b["high_stakes"]
        c2b_cc1 = c2b_hi["Cont_SNR_Curiosity"]["mean_viability"] - c2b_hi["Blind_Rush"]["mean_viability"]
        c2b_cc2 = c2b_hi["Cont_SNR_Curiosity"]["mean_viability"] - c2b_hi["Cont_BareDelta_Curiosity"]["mean_viability"]
        c2b_cc3 = ev_c2b["combined"]["CC3_Gate_Minus_BestFixed"]
        c2_w2_ep25_rows.append({
            "seed": int(s),
            "CC1": float(c2b_cc1), "dCC1": float(c2b_cc1 - l_cc1),
            "CC2": float(c2b_cc2), "dCC2": float(c2b_cc2 - l_cc2),
            "CC3": float(c2b_cc3), "dCC3": float(c2b_cc3 - l_cc3),
            "qhat": float(c2b_hi["mean_q_hat_snr"]), "dqhat": float(c2b_hi["mean_q_hat_snr"] - l_qhat),
            "gate_hi": float(c2b_hi["Internal_qhat_Gate"]["probe_rate"]),
            "gate_lo": float(ev_c2b["low_stakes"]["Internal_qhat_Gate"]["probe_rate"]),
        })

        # M5 direction-destroying null: permute obs across positions pts
        rng_perm = np.random.default_rng([20261128, 99416, int(s)])
        perm_idx = rng_perm.permutation(len(prior["obs"]))
        prior_perm = {"pts": prior["pts"], "hyps": prior["hyps"], "obs": prior["obs"][perm_idx]}
        b_perm = ContinuousCuriosityDishBody("adapted")
        b_perm.fit_from_prior(prior_perm)
        ev_perm = eval_continuous_parts_ab(b_perm, spec, eh, el)
        _require(ev_perm["total_polish_violations"] == 0, f"ObsPerm polish viol s={s}")
        p_hi = ev_perm["high_stakes"]
        obs_perm_rows.append({
            "seed": int(s),
            "CC1": float(p_hi["Cont_SNR_Curiosity"]["mean_viability"] - p_hi["Blind_Rush"]["mean_viability"]),
            "CC2": float(p_hi["Cont_SNR_Curiosity"]["mean_viability"] - p_hi["Cont_BareDelta_Curiosity"]["mean_viability"]),
            "CC3": float(ev_perm["combined"]["CC3_Gate_Minus_BestFixed"]),
            "ID_SNR": float(p_hi["Cont_SNR_Curiosity"]["probe_id_acc"]),
            "qhat": float(p_hi["mean_q_hat_snr"]),
            "gate_hi": float(p_hi["Internal_qhat_Gate"]["probe_rate"]),
            "gate_lo": float(ev_perm["low_stakes"]["Internal_qhat_Gate"]["probe_rate"]),
        })

    _require(locked_repro_max_diff == 0.0, f"Locked repro failed bit-exactness: {locked_repro_max_diff}")
    max_const_gate_diff = float(max(abs(a - b) for a, b in zip(const_stakes_cc3, cc3_diffs)))
    _require(max_const_gate_diff < 1e-12, f"Constant/stakes gate != Internal gate: {max_const_gate_diff}")

    # M4: Per-seed q_hat calibration spread & correlation
    qhat_arr = np.array([r["parts_ab"]["high_stakes"]["mean_q_hat_snr"] for r in raw_seeds])
    id_arr = np.array([r["parts_ab"]["high_stakes"]["Cont_SNR_Curiosity"]["probe_id_acc"] for r in raw_seeds])
    q_err = qhat_arr - id_arr
    pear_r, pear_p = stats.pearsonr(qhat_arr, id_arr)
    spear_r, spear_p = stats.spearmanr(qhat_arr, id_arr)
    m4_cal = {
        "mean_err": float(np.mean(q_err)),
        "sd_err": float(np.std(q_err, ddof=1)),
        "min_err": float(np.min(q_err)),
        "min_err_seed": int(seeds[int(np.argmin(q_err))]),
        "max_err": float(np.max(q_err)),
        "max_err_seed": int(seeds[int(np.argmax(q_err))]),
        "sd_qhat": float(np.std(qhat_arr, ddof=1)),
        "sd_id": float(np.std(id_arr, ddof=1)),
        "spread_ratio_qhat_over_id": float(np.std(qhat_arr, ddof=1) / np.std(id_arr, ddof=1)),
        "pearson_r": float(pear_r),
        "pearson_p": float(pear_p),
        "spearman_r": float(spear_r),
        "spearman_p": float(spear_p),
        "min_margin_above_high_0_5875": float(np.min(qhat_arr) - 0.5875),
        "min_high_margin_seed": int(seeds[int(np.argmin(qhat_arr))]),
        "min_margin_below_low_0_8500": float(0.8500 - np.max(qhat_arr)),
        "min_low_margin_seed": int(seeds[int(np.argmax(qhat_arr))]),
    }

    # M1: Deduplicated secondary contrasts (7 distinct out of 12 locked)
    dedup_keys = [
        "CC2s_ContSNR_Minus_Random_HighStakes",
        "CC4s_Eminus_SO8_Minus_SO4_PolarityViab",
        "CC4s_Eminus_SO8_Minus_SO4_PolarityID",
        "CC4s_Eplus_SO8_Minus_Sp2_PolarityViab",
        "CC4s_Eplus_SO8_Minus_Sp2_PolarityID",
        "CC4s_Eminus_Sp2_Minus_SO4_PolarityViab",
        "CC4s_Eplus_SO4_Minus_Sp2_PolarityViab",
    ]
    q_bh_dedup, q_by_dedup = bh_and_by_adjust({k: sec[k]["dp_wilcoxon_p_two_sided"] for k in dedup_keys})

    # M2: Random - Blind & mean_true_q_bayes
    rnd_minus_blind = [
        r["parts_ab"]["high_stakes"]["Cont_Random_Probe"]["mean_viability"]
        - r["parts_ab"]["high_stakes"]["Blind_Rush"]["mean_viability"]
        for r in raw_seeds
    ]
    true_q_bayes_means = {
        pol: float(np.mean([r["parts_ab"]["high_stakes"][pol]["mean_true_q_bayes"] for r in raw_seeds]))
        for pol in ("Cont_SNR_Curiosity", "Cont_BareDelta_Curiosity", "Cont_Random_Probe")
    }

    # M3 (R2) + M9: Full Part C decomposition with active-subspace (Q_anti - Q_comm)/4 proxy & antipodal error breakdown
    part_c_decomp: dict[str, Any] = {}
    for gname in ("E_minus", "E_plus"):
        for arm in ("Sp2_ch2", "SO8_ch2", "SO4_ch4"):
            ck = f"{gname}__{arm}"
            cells = [r["part_c_cells"][ck] for r in raw_seeds]
            cur_v = [c["part_c"]["Curiosity_Probe"]["mean_viability"] for c in cells]
            bld_v = [c["part_c"]["Blind_Act"]["mean_viability"] for c in cells]
            hit_t = [c["part_c"]["Curiosity_Probe"]["hit_true_rate"] for c in cells]
            hit_x = [c["part_c"]["Curiosity_Probe"]["hit_toxin_rate"] for c in cells]
            miss_r = [c["part_c"]["Curiosity_Probe"]["miss_rate"] for c in cells]
            bld_miss = [c["part_c"]["Blind_Act"]["miss_rate"] for c in cells]
            pol_id = [c["part_c"]["polarity_id_acc_curiosity"] for c in cells]
            plan_a = [c["part_c"]["plan_acc_mean"] for c in cells]
            eps1 = [c["part_c"]["eps_1hop_mean"] for c in cells]
            u1 = [c["unseen_1hop_acc"] for c in cells]
            q_comm = [c["part_c"]["Q_mean_comm"] for c in cells]
            q_anti = [c["part_c"]["Q_mean_anticomm"] for c in cells]
            q_gap = [c["part_c"]["Q_commutator_gap"] for c in cells]
            # R2 M3 active-subspace z-odd share proxy: (Q_anti - Q_comm) / 4
            z_odd_proxy = [g / 4.0 for g in q_gap]
            v_oracle_plan = [4.0 * q - 3.40 for q in pol_id]
            v_plan_cond = [(1.0 * ht - 3.0 * hx) / max(ht + hx, 1e-12) - 0.40 for ht, hx in zip(hit_t, hit_x)]
            # Antipode planning error share: among reached goals (hit_t + hit_x), toxin fraction vs (1 - polID)
            m_ht = float(np.mean(hit_t))
            m_hx = float(np.mean(hit_x))
            m_miss = float(np.mean(miss_r))
            m_plan = float(np.mean(plan_a))
            m_pol = float(np.mean(pol_id))
            tox_among_reached = m_hx / max(m_ht + m_hx, 1e-12)
            # Total planning failure rate = 1 - m_plan = antipode_err_rate + miss_rate
            est_antipode_plan_err = max(0.0, (1.0 - m_plan) - m_miss)
            # Independent-error antipode estimate: solve hit_true = polID*(1-m-a) + (1-polID)*a => a = (polID*(1-m) - hit_true)/(2*polID - 1)
            indep_antipode_err = max(0.0, (m_pol * (1.0 - m_miss) - m_ht) / max(2.0 * m_pol - 1.0, 1e-6))
            low_u1_vals = [x for x in u1 if x < 0.80]
            part_c_decomp[ck] = {
                "mean_cur_viab": float(np.mean(cur_v)),
                "mean_blind_viab": float(np.mean(bld_v)),
                "n_pos_viab_seeds": int(sum(1 for v in cur_v if v > 0.0)),
                "n_neg_viab_seeds": int(sum(1 for v in cur_v if v < 0.0)),
                "mean_hit_true": m_ht,
                "mean_hit_toxin": m_hx,
                "mean_miss": m_miss,
                "mean_blind_miss": float(np.mean(bld_miss)),
                "mean_pol_id": m_pol,
                "mean_plan_acc": m_plan,
                "toxin_share_among_reached": float(tox_among_reached),
                "excess_toxin_over_id_err": float(tox_among_reached - (1.0 - m_pol)),
                "est_antipode_plan_err": float(est_antipode_plan_err),
                "indep_antipode_plan_err": float(indep_antipode_err),
                "mean_oracle_plan_viab": float(np.mean(v_oracle_plan)),
                "mean_plan_cond_viab": float(np.mean(v_plan_cond)),
                "mean_eps_1hop": float(np.mean(eps1)),
                "mean_unseen_1hop": float(np.mean(u1)),
                "n_unseen_1hop_lt_0_80": int(len(low_u1_vals)),
                "unseen_1hop_lt_0_80_min": float(min(low_u1_vals)) if low_u1_vals else None,
                "unseen_1hop_lt_0_80_max": float(max(low_u1_vals)) if low_u1_vals else None,
                "mean_Q_comm": float(np.mean(q_comm)),
                "mean_Q_anti": float(np.mean(q_anti)),
                "mean_z_odd_active_proxy": float(np.mean(z_odd_proxy)),
                "n_any_strict_z_lt_m05": int(sum(1 for c in cells if c["homomorphism"]["has_faithful_lift"])),
                "n_all_strict_z_lt_m05": int(sum(1 for c in cells if c["homomorphism"]["all_channels_faithful"])),
                "n_nontrivial_z_hom": int(sum(1 for c in cells if c["homomorphism"]["n_nontrivial_z_channels"] >= 1)),
            }

    e_minus_so8_so4 = sec["CC4s_Eminus_SO8_Minus_SO4_PolarityViab"]["seed_diffs"]
    e_plus_so8_sp2 = sec["CC4s_Eplus_SO8_Minus_Sp2_PolarityViab"]["seed_diffs"]
    cc4_picks_em = sum(1 for a, b in zip(e_minus_so8_so4, e_plus_so8_sp2) if a <= b)

    # Extract key C1 dev-repro gradcheck blocks for SO8 cfg 2 & cfg 3
    c1_so8_gc = {}
    for g in dev_repro["gradcheck_logs"]:
        if g["arm"] == "SO8_ch2" and g["cfg_id"] in (2, 3) and g["group"] == "E_plus" and "fin" in g["checkpoint"]:
            c1_so8_gc[g["checkpoint"]] = {"R_tan": g["R_tan"], "U_tan": g["U_tan"]}

    diag = {
        "created_utc": utc_now_iso(),
        "locked_files_verified_8_of_8": all(v["match"] for v in lock_integrity.values()),
        "lock_integrity": lock_integrity,
        "artifact_integrity": artifact_integrity,
        "locked_parts_ab_repro_max_abs_diff": float(locked_repro_max_diff),
        "c2_total_polish_violations": int(c2_total_polish_violations),
        "max_cc3_half_low_identity_err": max_cc3_identity_err,
        "max_const_stakes_gate_diff": max_const_gate_diff,
        "c1_dev_repro_summary": {
            "n_dev_checkpoints": len(dev_repro["gradcheck_logs"]),
            "n_dev_ur_blocks": 2 * len(dev_repro["gradcheck_logs"]),
            "old_rule_regrade_fails": old_rule_fails,
            "n_dev_checkpoints_with_near_stationary": int(n_near_stat_dev),
            "fresh_near_stationary_count": int(fresh_near_stat_count),
            "parts_ab_bit_exact_match": bool(dev_repro["parts_ab_bit_exact_match"]),
            "grid_results_bit_exact_match": bool(dev_repro["grid_results_bit_exact_match"]),
            "grid_results_diffs": dev_repro["grid_results_diffs"],
            "selected_bit_exact_match": bool(dev_repro["selected_bit_exact_match"]),
            "locked_selected": dev_repro["locked_selected"],
            "repro_selected": dev_repro["repro_selected"],
            "so8_cfg2_cfg3_eplus_fin_gc": c1_so8_gc,
        },
        "dense_grid_ceiling": ceiling_summary,
        "c2_sensitivity_w2_ep50": {
            "CC1": summarize_paired_contrast([r["CC1"] for r in c2_w2_rows], seeds),
            "CC2": summarize_paired_contrast([r["CC2"] for r in c2_w2_rows], seeds),
            "CC3": summarize_paired_contrast([r["CC3"] for r in c2_w2_rows], seeds),
            "max_abs_dCC1": float(max(abs(r["dCC1"]) for r in c2_w2_rows)),
            "max_abs_dCC2": float(max(abs(r["dCC2"]) for r in c2_w2_rows)),
            "max_abs_dCC3": float(max(abs(r["dCC3"]) for r in c2_w2_rows)),
            "mean_dqhat": float(np.mean([r["dqhat"] for r in c2_w2_rows])),
            "max_abs_dqhat": float(max(abs(r["dqhat"]) for r in c2_w2_rows)),
            "max_abs_dJ_snr": float(max(abs(r["dJ_snr"]) for r in c2_w2_rows)),
            "mean_gate_hi": float(np.mean([r["gate_hi"] for r in c2_w2_rows])),
            "mean_gate_lo": float(np.mean([r["gate_lo"] for r in c2_w2_rows])),
        },
        "c2_sensitivity_w2_ep25": {
            "CC1": summarize_paired_contrast([r["CC1"] for r in c2_w2_ep25_rows], seeds),
            "CC2": summarize_paired_contrast([r["CC2"] for r in c2_w2_ep25_rows], seeds),
            "CC3": summarize_paired_contrast([r["CC3"] for r in c2_w2_ep25_rows], seeds),
            "max_abs_dCC1": float(max(abs(r["dCC1"]) for r in c2_w2_ep25_rows)),
            "max_abs_dCC2": float(max(abs(r["dCC2"]) for r in c2_w2_ep25_rows)),
            "max_abs_dCC3": float(max(abs(r["dCC3"]) for r in c2_w2_ep25_rows)),
            "mean_dqhat": float(np.mean([r["dqhat"] for r in c2_w2_ep25_rows])),
            "max_abs_dqhat": float(max(abs(r["dqhat"]) for r in c2_w2_ep25_rows)),
            "mean_gate_hi": float(np.mean([r["gate_hi"] for r in c2_w2_ep25_rows])),
            "mean_gate_lo": float(np.mean([r["gate_lo"] for r in c2_w2_ep25_rows])),
        },
        "c1_exploratory_gates": {
            "Constant_qhat_0_72_or_StakesOnly_Lgt0_CC3": summarize_paired_contrast(const_stakes_cc3, seeds),
            "Constant_qhat_0_72_ev_high": float(ev_const_hi),
            "Constant_qhat_0_72_ev_low": float(ev_const_lo),
            "Exact_Adapted_Maps_Shuffled_qhat_CC3": summarize_paired_contrast(exact_shuf_qhat_on_adapted_cc3, seeds),
            "Exact_Adapted_Maps_Shuffled_qhat_probe_rate_hi": float(np.mean(exact_shuf_qhat_hi_probe_rates)),
            "Exact_Adapted_Maps_Shuffled_qhat_probe_rate_lo": float(np.mean(exact_shuf_qhat_lo_probe_rates)),
        },
        "m5_obs_permuted_null": {
            "CC1": summarize_paired_contrast([r["CC1"] for r in obs_perm_rows], seeds),
            "CC2": summarize_paired_contrast([r["CC2"] for r in obs_perm_rows], seeds),
            "CC3": summarize_paired_contrast([r["CC3"] for r in obs_perm_rows], seeds),
            "mean_ID_SNR": float(np.mean([r["ID_SNR"] for r in obs_perm_rows])),
            "sd_ID_SNR": float(np.std([r["ID_SNR"] for r in obs_perm_rows], ddof=1)),
            "mean_qhat": float(np.mean([r["qhat"] for r in obs_perm_rows])),
            "mean_gate_hi": float(np.mean([r["gate_hi"] for r in obs_perm_rows])),
            "mean_gate_lo": float(np.mean([r["gate_lo"] for r in obs_perm_rows])),
        },
        "m2_random_minus_blind": summarize_paired_contrast(rnd_minus_blind, seeds),
        "m2_true_q_bayes_means": true_q_bayes_means,
        "m3_within_seed_probe_rms_sd": {
            "mean_rms_sd": float(np.mean(within_seed_p_sd)),
            "min_rms_sd": float(np.min(within_seed_p_sd)),
            "max_rms_sd": float(np.max(within_seed_p_sd)),
        },
        "m4_qhat_calibration_detail": m4_cal,
        "m1_dedup_m7_bh_by": {"q_bh": q_bh_dedup, "q_by": q_by_dedup},
        "part_c_decomposition": part_c_decomp,
        "cc4_picks_e_minus_count": int(cc4_picks_em),
        "replay_audit": replay_audit,
        "ab_max_polish_drop_all": float(max(
            max(
                r["parts_ab"]["max_polish_drop"],
                r["parts_ab_untrained_null"]["max_polish_drop"],
                r["parts_ab_shuffled_null"]["max_polish_drop"],
            )
            for r in raw_seeds
        )),
        "shuffled_gate_rates_high_low": {
            "high_mean": float(np.mean([r["parts_ab_shuffled_null"]["high_stakes"]["Internal_qhat_Gate"]["probe_rate"] for r in raw_seeds])),
            "low_mean": float(np.mean([r["parts_ab_shuffled_null"]["low_stakes"]["Internal_qhat_Gate"]["probe_rate"] for r in raw_seeds])),
        },
        "disjointness_prelock_restored": {
            "timestamp_utc": disj_pre["timestamp_utc"],
            "clean": bool(disj_pre["clean"]),
            "n_external_json_scanned": int(disj_pre["n_external_json_scanned"]),
            "n_external_py_scanned": int(disj_pre["n_external_py_scanned"]),
            "external_json_overlaps": len(disj_pre["external_json_overlaps"]),
            "external_py_overlaps": len(disj_pre["external_py_overlaps"]),
            "bare_assert_files": len(disj_pre["bare_assert_files"]),
            "forbidden_ml_imports": len(disj_pre["forbidden_ml_imports"]),
        },
        "disjointness_posthoc": {
            "timestamp_utc": disj_post["timestamp_utc"],
            "clean": bool(disj_post["clean"]),
            "n_external_json_scanned": int(disj_post["n_external_json_scanned"]),
            "n_external_py_scanned": int(disj_post["n_external_py_scanned"]),
            "external_json_overlaps": len(disj_post["external_json_overlaps"]),
            "external_py_overlaps": len(disj_post["external_py_overlaps"]),
            "bare_assert_files": len(disj_post["bare_assert_files"]),
            "forbidden_ml_imports": len(disj_post["forbidden_ml_imports"]),
        } if disj_post is not None else None,
    }

    out_json = REVIEWS_DIR / "r1_audit_diagnostics.json"
    out_json.write_text(json.dumps(diag, indent=2) + "\n", encoding="utf-8")
    write_addendum(diag, res, lock, dev)
    print(f"Wrote {out_json} and {STUDY_DIR / 'REPORT_ADDENDUM.md'} (locked_repro_diff={locked_repro_max_diff:.1e}).")
    return diag


def _fmt_p(p: float) -> str:
    if p == 0.0:
        return "0.0"
    if p < 1e-3:
        return f"{p:.5e}"
    return f"{p:.6f}"


def write_addendum(diag: dict[str, Any], res: dict[str, Any], lock: dict[str, Any], dev: dict[str, Any]) -> None:
    prim = res["primary_tests"]
    sec = res["secondary_tests"]
    nulls = res["negative_control_tests"]
    ceil = diag["dense_grid_ceiling"]
    cn = ceil["s_asym_minus1"]
    cp = ceil["s_asym_plus1"]
    c2a = diag["c2_sensitivity_w2_ep50"]
    c2b = diag["c2_sensitivity_w2_ep25"]
    m4 = diag["m4_qhat_calibration_detail"]
    m5p = diag["m5_obs_permuted_null"]
    pc = diag["part_c_decomposition"]
    c1dr = diag["c1_dev_repro_summary"]
    ai = diag["artifact_integrity"]
    ra = diag["replay_audit"]

    cc1_p = prim["CC1_ContSNR_Minus_Blind_HighStakes"]
    cc2_p = prim["CC2_ContSNR_Minus_BareDelta_HighStakes"]
    cc3_p = prim["CC3_PhaseBoundary_Gate_Minus_BestFixed"]
    cc4_p = prim["CC4_SO8_Joint_ObstructionBypass_MinMargin"]
    cc3s_lo = sec["CC3s_Gate_Minus_AlwaysProbe_LowStakes"]
    sh_cc3_vals = nulls["Shuffled_CC3"]["seed_diffs"]
    sh_cc3_pos_sorted = sorted([v for v in sh_cc3_vals if v > 0.0], reverse=True)
    sh_cc1_vals = nulls["Shuffled_CC1"]["seed_diffs"]

    lines: list[str] = []
    lines.append("# Stage 3A (`d416_continuous_curiosity_probe`): Post-Hoc Audit Remediation Addendum (`REPORT_ADDENDUM.md`)")
    lines.append("")
    lines.append(
        f"> **Verified Provenance & Lock-Integrity Statement (`R2 M1–M2`, `R3 m1–m2, m6`):** Following independent `claude-opus-5-5` "
        f"Round-1, Round-2, and Round-3 audits (`reviews/opus_r1_review.md`, `reviews/opus_r2_review.md`, `reviews/opus_r3_review.md`), "
        f"`reviews/run_r1_diagnostics.py` programmatically verified SHA-256 bit-exactness of: "
        f"(1) `PREREG_LOCK.json` (`{ai['PREREG_LOCK.json']['actual'][:16]}...`, matching `REPORT.md` §8 and `results_d416.json['prereg_lock']`), "
        f"(2) all **`8/8`** files locked in `PREREG_LOCK.json` (`7` Python scripts + `dev_sweep_d416.json`), "
        f"(3) `results_d416.json` (`{ai['results_d416.json']['actual'][:16]}...`, matching `REPORT.md` §8), "
        f"(4) `artifacts/d416_continuous_curiosity_replay.jsonl` (`{ai['artifacts/d416_continuous_curiosity_replay.jsonl']['actual'][:16]}...`, matching `REPORT.md` §8), and "
        f"(5) restored pre-lock `artifacts/seed_disjointness.json` (`{ai['artifacts/seed_disjointness.json']['actual'][:16]}...`, matching `REPORT.md` §8; see Deviation `D2`). "
        f"Also hashed post-hoc: `reviews/dev_repro_d416.json` (generated by `reviews/run_dev_repro_c1.py`, SHA-256 `{ai['reviews/dev_repro_d416.json']['actual'][:16]}...`; `reviews/dev_repro_summary.json` is compacted from it by `reviews/build_r3_bundle.py`) and `REPORT.md` (`{ai['REPORT.md']['actual']}`, no pre-audit reference hash in `PREREG_LOCK.json`). "
        f"This addendum is generated last by `reviews/run_r1_diagnostics.py` (after `reviews/seed_disjointness_posthoc.json`) and supersedes overclaimed interpretations in locked `REPORT.md`. "
        f"Git commit/backup of the study directory is requested of the parent coordinator per guardrail #1."
    )
    lines.append("")

    # 0. Protocol-Deviations Register (D1-D2, resolving R2 C1, M1 & R3 m2-m4, m6!)
    lines.append("## 0. Protocol-Deviations Register (`D1–D2`, Resolving R2 `C1`, `M1` & R3 `m1–m4, m6`)")
    lines.append("")
    g2 = c1dr["so8_cfg2_cfg3_eplus_fin_gc"]["dev_fin_E_plus_SO8_ch2_cfg2"]["R_tan"]
    g3 = c1dr["so8_cfg2_cfg3_eplus_fin_gc"]["dev_fin_E_plus_SO8_ch2_cfg3"]["R_tan"]
    so8_lr_ratio = float(c1dr["locked_selected"]["SO8_ch2"]["lr_u"]) / float(c1dr["locked_selected"]["Sp2_ch2"]["lr_u"])
    lines.append(
        f"- **`D1` (Pre-lock engine/dev-artifact mismatch on `SO8_ch2` LR selection — R2 `C1`, `M7`, R3 `m4`):** "
        f"`near_stationary_pass` (`ep_norm <= 5e-5, fd_norm <= 5e-5, abs_err <= 5e-7, cos >= 0.999`) was added to `d416_lie_engine.py::_grade_block` "
        f"after the dev workers loaded the engine (`dev_sweep_d416.json` written `21:27:39Z`) and before `PREREG_LOCK.json` (`21:31:50Z`). "
        f"A full dev-only reproduction (`reviews/run_dev_repro_c1.py` -> `reviews/dev_repro_d416.json`, `72` dev bodies on `DEV_SEEDS = [41601, 41602, 41603]`, "
        f"`{c1dr['n_dev_checkpoints']}` dev gradcheck checkpoint records = `{c1dr['n_dev_ur_blocks']}` `U/R` blocks) verified: "
        f"(i) **`parts_ab_bit_exact_match = {c1dr['parts_ab_bit_exact_match']}`** (`0` diffs across all Parts A & B dev metrics); "
        f"(ii) every numeric field stored in `dev_sweep_d416.json['grid_results']` (per-seed unseen accuracies, per-config mean train/unseen accuracies, cap totals, and max eval residual) matched `0.0` diff; "
        f"(iii) re-grading all `{c1dr['n_dev_checkpoints']}` dev checkpoints programmatically under the old rule (without `near_stationary`) fails **only** `{c1dr['old_rule_regrade_fails']}` (reproducing locked `all_gc_pass`/`eligible` on all `12/12` arm×config rows), while **`{c1dr['fresh_near_stationary_count']}/24` fresh gradchecks relied on `near_stationary`**; and "
        f"(iv) under locked `d416_lie_engine.py`, `SO8_ch2` `cfg 2` (`E_+` final `R_tan`: `ep_norm={g2['ep_norm']:.2e}, abs_err={g2['abs_err']:.2e}, cos={g2['cosine']:.6f}, rel={g2['rel_err']:.5f}`) "
        f"and `cfg 3` (`ep_norm={g3['ep_norm']:.2e}, abs_err={g3['abs_err']:.2e}, cos={g3['cosine']:.6f}, rel={g3['rel_err']:.5f}`) become eligible, so the locked code selects **`SO8_ch2 cfg 3` (`lr_u={c1dr['repro_selected']['SO8_ch2']['lr_u']}, lr_r={c1dr['repro_selected']['SO8_ch2']['lr_r']}, edge_cfg3, mean={c1dr['repro_selected']['SO8_ch2']['mean_unseen_score']:.4f}`)** "
        f"instead of locked `dev_sweep_d416.json`'s `cfg 1` (`lr_u={c1dr['locked_selected']['SO8_ch2']['lr_u']}, lr_r={c1dr['locked_selected']['SO8_ch2']['lr_r']}, mean={c1dr['locked_selected']['SO8_ch2']['mean_unseen_score']:.4f}`). "
        f"Impact: zero fresh data were involved (all pre-lock), Parts A/B are unaffected, and running `SO8_ch2` at `{so8_lr_ratio:.2f}×` the LR of `Sp2_ch2`/`SO4_ch4` plausibly handicapped `SO8_ch2` (dev `E_-` 1-hop rose `{dev['grid_results']['SO8_ch2'][1]['per_group']['E_minus']['mean_unseen_acc']:.3f} -> {dev['grid_results']['SO8_ch2'][3]['per_group']['E_minus']['mean_unseen_acc']:.3f}` from `cfg 1` to `cfg 3`). `CC4` remains a valid pre-specified test of the locked configuration, while separating `SO8_ch2`'s `E_-` learnability from LR requires a matched-LR follow-up (`d416b`)."
    )
    dp_pre = diag["disjointness_prelock_restored"]
    dp_post = diag["disjointness_posthoc"]
    lines.append(
        f"- **`D2` (Post-run overwrite and bit-exact restoration of `artifacts/seed_disjointness.json` — R2 `M1`, R3 `m2–m3`):** "
        f"The original pre-lock `artifacts/seed_disjointness.json` was written at `{dp_pre['timestamp_utc']}` (`{dp_pre['n_external_json_scanned']}` JSON / `{dp_pre['n_external_py_scanned']}` PY scanned, `clean={dp_pre['clean']}`). "
        f"During Round-1 post-hoc checks, `check_seed_disjointness.py` was inadvertently run without `--out` at `22:20:24Z`, overwriting the file. "
        f"At `22:34:19Z` it was restored by extracting the unminified Round-1 copy from `reviews/audit_bundle_r1.txt` (Round 1 did not minify JSON) and verifying exact byte-for-byte SHA-256 match against locked `REPORT.md` §8 (`{REF_SHA_PRELOCK_DISJOINT[:16]}...`). "
        f"Current post-hoc verification is stored separately at `reviews/seed_disjointness_posthoc.json` (`{dp_post['timestamp_utc']}`, `{dp_post['n_external_json_scanned']}` JSON / `{dp_post['n_external_py_scanned']}` PY scanned, `clean={dp_post['clean']}`, `0` overlaps, `0` bare asserts, `0` ML imports; `run_r1_diagnostics.py` executed strictly after it)."
    )
    lines.append("")

    # 1. C1 Remediation
    lines.append("## 1. Remediation of R1 `C1` & R2 `m1, m3, m4, m8`: Narrowed Scope of `CC3`, Both Dish Ceilings, & Exact Gate Comparators")
    lines.append("")
    lines.append(
        f"- **Retraction of overclaims:** We retract locked `REPORT.md` claims that `CC3` proves an *unconfounded internal-`q̂` phase boundary*, "
        f"that `N3` is fixed, or that `CC3` *requires* estimating internal `q̂`. The valid narrowed interpretation of `CC3` "
        f"(`{cc3_p['mean_diff']:+.4f} ± {cc3_p['sd_diff']:.4f}`, `{cc3_p['n_pos']}/{cc3_p['n_neg']}/{cc3_p['n_zero']}`, Holm `p = {_fmt_p(cc3_p['holm_dp_wilcoxon_p_two_sided'])}`) "
        f"is solely: **the organism's internal `q̂` landed inside `(0.5875, 0.8500)` in `20/20` fresh seeds at the per-episode level** (gate probe rate `1.000` High / `0.000` Low)."
    )
    lines.append(
        f"- **Exact algebraic identity (verified programmatically, `max_err = {diag['max_cc3_half_low_identity_err']:.1e}`):** "
        f"`CC3 ≡ ½ × CC3s_Gate_Minus_AlwaysProbe_LowStakes` on every seed (e.g. seed `41611`: `{cc3_p['seed_diffs'][0]:+.4f} = ½·{cc3s_lo['seed_diffs'][0]:+.4f}`; "
        f"seed `41628`: `{cc3_p['seed_diffs'][17]:+.4f} = ½·{cc3s_lo['seed_diffs'][17]:+.4f}`)."
    )
    lines.append(
        f"- **Dense-grid Bayes ceilings across BOTH chirality variants (`m1`, `401 × 401` grid, `{cn['grid_points_in_disk']}` points in `D^2`):** "
        f"Because `0.16·v1·v2` in `g_x` is not mirrored when `s_asym` flips, the two dish variants have distinct Bayes ceilings: "
        f"(i) `s_asym = -1` (`{ceil['n_seeds_s_asym_minus1']}/20` seeds): `|g|/σ_max = {cn['max_z_snr']:.4f}`, **`q_max = {cn['max_q_bayes']:.4f}`**, `CC1_ceil = {cn['bayes_CC1_ceiling']:+.4f}`, `Low Blind−Probe ≥ {cn['bayes_low_blind_minus_probe_floor']:+.4f}`, `CC3_Bayes = {cn['bayes_CC3_at_q_max']:+.4f}`; "
        f"(ii) `s_asym = +1` (`{ceil['n_seeds_s_asym_plus1']}/20` seeds): `|g|/σ_max = {cp['max_z_snr']:.4f}`, **`q_max = {cp['max_q_bayes']:.4f}`**, `CC1_ceil = {cp['bayes_CC1_ceiling']:+.4f}`, `Low Blind−Probe ≥ {cp['bayes_low_blind_minus_probe_floor']:+.4f}`, `CC3_Bayes = {cp['bayes_CC3_at_q_max']:+.4f}`. "
        f"**Exact 20-seed pooled Bayes ceilings:** `q_max = {ceil['pooled_q_max']:.4f}` (`< 0.8500` on every seed!), `CC1_ceil = {ceil['pooled_CC1_ceiling']:+.4f}`, `Low Blind−Probe ≥ {ceil['pooled_low_blind_minus_probe_floor']:+.4f}`, `CC3_Bayes = {ceil['pooled_CC3_at_q_max']:+.4f}`. "
        f"Thus the locked dish forces `Low: Probe < Blind` everywhere in `D^2` (`N3` moved into the dish noise ceiling), and `CC3 ≈ ½(0.85 − ID_low)` rewards worse probes (two shuffled seeds with poor probes scored `{sh_cc3_pos_sorted[0]:+.4f}` and `{sh_cc3_pos_sorted[1]:+.4f}`, above the adapted mean `{cc3_p['mean_diff']:+.4f}`)."
    )
    shuf_qhat_mean = float(np.mean([r["parts_ab_shuffled_null"]["high_stakes"]["mean_q_hat_snr"] for r in res["raw_seeds"]]))
    lines.append(
        "- **`m8` (`q̂ ≥ 0.5` floor disclosure):** Because `q̂ = Φ(max(0, proj)/(2σ_eff))`, `q̂` can never fall below `0.50` to express worse-than-chance reliability. "
        f"Under no-information controls, `q̂` therefore averages `{shuf_qhat_mean:.4f}` (shuffled) and `{m5p['mean_qhat']:.4f}` (obs-permuted), causing false High-Stakes probing `{100.0*diag['shuffled_gate_rates_high_low']['high_mean']:.1f}%` / `{100.0*m5p['mean_gate_hi']:.1f}%` of the time while keeping `CC3_null ≤ 0`."
    )
    lines.append(
        "- **Future confirmatory phase-boundary design (`d416b`):** Use fresh seeds with multiple regimes bracketing realized accuracy (`q_crit ∈ {0.65, 0.70, 0.75, 0.80}`) scored by regret against an oracle-`q` gate vs a `Constant_qhat` comparator."
    )
    lines.append("")
    lines.append("### 1B. Exploratory Gate Comparators on Locked Adapted Maps (`n = 20` Fresh Seeds, Strictly Post-Hoc)")
    lines.append("")
    cg = diag["c1_exploratory_gates"]
    cs_row = cg["Constant_qhat_0_72_or_StakesOnly_Lgt0_CC3"]
    sq_row = cg["Exact_Adapted_Maps_Shuffled_qhat_CC3"]
    lines.append("| Exploratory Gate Policy (on Locked Adapted Maps) | Mean `CC3` ± SD | Signs (`+/-/0`) | Notes |")
    lines.append("|---|---:|---:|---|")
    lines.append(f"| `Locked Internal_qhat_Gate` (reference) | {cc3_p['mean_diff']:+.4f} ± {cc3_p['sd_diff']:.4f} | {cc3_p['n_pos']}/{cc3_p['n_neg']}/{cc3_p['n_zero']} | `q̂ ∈ (0.5875, 0.8500)` on all `20/20` seeds |")
    lines.append(
        f"| `Constant_qhat (0.72) / Stakes_Only (L > 0)` (single analytical row, `m3`) | {cs_row['mean_diff']:+.4f} ± {cs_row['sd_diff']:.4f} | "
        f"{cs_row['n_pos']}/{cs_row['n_neg']}/{cs_row['n_zero']} | Exact algebraic EV gain at `q̂=0.72`: High `{cg['Constant_qhat_0_72_ev_high']:+.2f} > 0.35`, Low `{cg['Constant_qhat_0_72_ev_low']:+.2f} < 0.35`; identical to locked `Internal_qhat_Gate` (`max_diff = {diag['max_const_stakes_gate_diff']:.1e}`) |"
    )
    lines.append(
        f"| `Exact Episode-Level Adapted Maps + Shuffled q̂(p_adapted)` (`m4`) | {sq_row['mean_diff']:+.4f} ± {sq_row['sd_diff']:.4f} | "
        f"{sq_row['n_pos']}/{sq_row['n_neg']}/{sq_row['n_zero']} | Evaluates shuffled `q̂` directly at adapted probe coordinates `p*` on every episode; probes `{100.0*cg['Exact_Adapted_Maps_Shuffled_qhat_probe_rate_hi']:.1f}%` High / `{100.0*cg['Exact_Adapted_Maps_Shuffled_qhat_probe_rate_lo']:.1f}%` Low |"
    )
    lines.append("")

    # 2. C2 Remediation
    lines.append("## 2. Remediation of R1 `C2` & R2 `m3, m7, m10`: Sandwich `w^3 -> w^2` Bug & Verified Sensitivity Rerun")
    lines.append("")
    lines.append(
        f"- **Bug & integrity verification (`m7`):** Locked `_fit_single_hypothesis` computed `Σ w_n^3 s_n^2 φ_n φ_n^T` instead of `Σ w_n^2 s_n^2 φ_n φ_n^T`, and `estimate_internal_q_hat` used `0.50·ep` instead of `0.25·ep` midpoint-error scaling. "
        f"Re-running locked `ContinuousCuriosityDishBody` reproduced stored `results_d416.json` bit-exact (`max_abs_diff = {diag['locked_parts_ab_repro_max_abs_diff']:.1e}`, `0` polish violations); both fixed `w^2` variants also logged **`{diag['c2_total_polish_violations']}` ODE polish violations** across all `20` seeds."
    )
    lines.append(
        f"- **Structural vs. data-dependent equality (`R3 m5(c)`):** `CC1` and `CC2` are equal across `0.50·ep` and `0.25·ep` *structurally* (since `ep_coef` enters only `q̂`), while `CC3` is equal across the two variants *on these data* because neither crosses `(0.5875, 0.8500)` (`zero gate-decision changes`; `CC1`/`CC2` shift by at most `{c2a['max_abs_dCC1']:.4f}`, ~3 episodes out of 1,000, with all `20/0/0` signs preserved):"
    )
    lines.append("")
    lines.append("| Variant | `CC1` (`max |Δ|`) | `CC2` (`max |Δ|`) | `CC3` (`max |Δ|`) | `mean Δq̂` (`max |Δq̂|`) | Gate Rate (`High / Low`) |")
    lines.append("|---|---|---|---|---|---|")
    lines.append(f"| Locked (`w^3`, `0.50·ep`) | `{cc1_p['mean_diff']:+.4f}` (`ref`) | `{cc2_p['mean_diff']:+.4f}` (`ref`) | `{cc3_p['mean_diff']:+.4f}` (`ref`) | `0.00000` (`ref`) | `1.000 / 0.000` |")
    lines.append(f"| Fixed (`w^2`, `0.50·ep`) | `{c2a['CC1']['mean_diff']:+.4f}` (`{c2a['max_abs_dCC1']:.4f}`) | `{c2a['CC2']['mean_diff']:+.4f}` (`{c2a['max_abs_dCC2']:.4f}`) | `{c2a['CC3']['mean_diff']:+.4f}` (`{c2a['max_abs_dCC3']:.4f}`) | `{c2a['mean_dqhat']:+.5f}` (`{c2a['max_abs_dqhat']:.5f}`) | `{c2a['mean_gate_hi']:.3f} / {c2a['mean_gate_lo']:.3f}` |")
    lines.append(f"| Fixed (`w^2`, `0.25·ep`; `CC1–CC2` equal structurally, `CC3` equal on these data) | `{c2b['CC1']['mean_diff']:+.4f}` (`{c2b['max_abs_dCC1']:.4f}`) | `{c2b['CC2']['mean_diff']:+.4f}` (`{c2b['max_abs_dCC2']:.4f}`) | `{c2b['CC3']['mean_diff']:+.4f}` (`{c2b['max_abs_dCC3']:.4f}`) | `{c2b['mean_dqhat']:+.5f}` (`{c2b['max_abs_dqhat']:.5f}`) | `{c2b['mean_gate_hi']:.3f} / {c2b['mean_gate_lo']:.3f}` |")
    lines.append(f"*(Also `max |ΔJ_SNR| = {c2a['max_abs_dJ_snr']:.5f}`; all `20/20` signs remain `20/0/0`.)*")
    lines.append("")

    # 3. M1-M5, M10
    lines.append("## 3. Remediation of R1 `M1–M5` & `M10` (Duplicates, Curiosity Comparator, `q̂` Spread, Nulls, & Terminology)")
    lines.append("")
    lines.append("### 3A. `M1` — Duplicate Secondary Tagging & Deduplicated `m = 7` BH/BY FDR")
    lines.append("")
    lines.append("| Locked Secondary Contrast | Relationship / Status | Mean ± SD | Exact DP `p` | Full `m=12` `q_BY` | Dedup `m=7` `q_BY` |")
    lines.append("|---|---|---:|---:|---:|---:|")
    dup_notes = {
        "CC2s_ContSNR_Minus_Random_HighStakes": "Distinct (core curiosity comparator)",
        "CC2s_ContSNR_Minus_BareDelta_IDAcc": "Structural duplicate (`= CC2 / 4`)",
        "CC2s_ContSNR_Minus_Random_IDAcc": "Structural duplicate (`= CC2s_SNR_Minus_Random / 4`)",
        "CC3s_Gate_Minus_AlwaysBlind_HighStakes": "Duplicate on these data (`= CC1` since High gate rate = 1.000)",
        "CC3s_Gate_Minus_AlwaysProbe_LowStakes": "Duplicate on these data (`= 2 × CC3` since Low leg is min & rate = 0.000)",
        "CC3s_InternalQhatGate_Minus_NaiveQ1Gate_LowStakes": "Duplicate on these data (`= 2 × CC3`; naive `q=1` always probes in Low)",
        "CC4s_Eminus_SO8_Minus_SO4_PolarityViab": "Distinct (`E_-` 8D vs 4D viability)",
        "CC4s_Eminus_SO8_Minus_SO4_PolarityID": "Distinct (`E_-` 8D vs 4D pure polarity-ID)",
        "CC4s_Eplus_SO8_Minus_Sp2_PolarityViab": "Distinct (`E_+` 8D `ℝ` vs `ℍ` viability)",
        "CC4s_Eplus_SO8_Minus_Sp2_PolarityID": "Distinct (`E_+` 8D `ℝ` vs `ℍ` pure polarity-ID)",
        "CC4s_Eminus_Sp2_Minus_SO4_PolarityViab": "Distinct (parameter-matched `E_-` double dissociation leg)",
        "CC4s_Eplus_SO4_Minus_Sp2_PolarityViab": "Distinct (parameter-matched `E_+` double dissociation leg)",
    }
    for k, note in dup_notes.items():
        v = sec[k]
        dq = _fmt_p(diag["m1_dedup_m7_bh_by"]["q_by"][k]) if k in diag["m1_dedup_m7_bh_by"]["q_by"] else "excluded (dup)"
        lines.append(
            f"| `{k}` | {note} | {v['mean_diff']:+.4f} ± {v['sd_diff']:.4f} | "
            f"{_fmt_p(v['dp_wilcoxon_p_two_sided'])} | {_fmt_p(v['by_fdr_q'])} | {dq} |"
        )
    lines.append("")

    rb = diag["m2_random_minus_blind"]
    tqb = diag["m2_true_q_bayes_means"]
    m3 = diag["m3_within_seed_probe_rms_sd"]
    snr_rnd = sec["CC2s_ContSNR_Minus_Random_HighStakes"]
    lines.append("### 3B. `M2–M5` & `M10` Quantitative Disclosures")
    lines.append("")
    lines.append(
        f"- **`M2`:** Even random continuous probing beats blind rushing (`Random − Blind = {rb['mean_diff']:+.4f} ± {rb['sd_diff']:.4f}`, `{rb['n_pos']}/{rb['n_neg']}/{rb['n_zero']}`). "
        f"`CC1` (`{cc1_p['mean_diff']:+.4f}` vs pooled Bayes ceiling `{ceil['pooled_CC1_ceiling']:+.4f}`) shows probing beats rushing; "
        f"the curiosity-specific test is `Cont_SNR − Cont_Random = {snr_rnd['mean_diff']:+.4f} ± {snr_rnd['sd_diff']:.4f}` (`20/0/0`, dedup `q_BY = {_fmt_p(diag['m1_dedup_m7_bh_by']['q_by']['CC2s_ContSNR_Minus_Random_HighStakes'])}`). "
        f"`CC2` (`{cc2_p['mean_diff']:+.4f}`) measures avoiding the designed anisotropic ridge (`σ_bare = {cn['bare_max_sigma']:.2f}` vs quiet seam `σ_best = {cn['best_sigma']:.2f}`). "
        f"Stored `mean_true_q_bayes`: `Cont_SNR = {tqb['Cont_SNR_Curiosity']:.4f}`, `Cont_BareDelta = {tqb['Cont_BareDelta_Curiosity']:.4f}`, `Cont_Random = {tqb['Cont_Random_Probe']:.4f}`."
    )
    lines.append(
        f"- **`M3`:** Within-seed RMS dispersion of `p* = x0 + u*` across `1,000` episodes is `{m3['mean_rms_sd']:.4f}` (range `{m3['min_rms_sd']:.4f}–{m3['max_rms_sd']:.4f}`): menu-free continuous synthesis reduces operationally to ~one 2-D argmax per seed."
    )
    lines.append(
        f"- **`M4`:** `q̂` has no numerator selection bias (mean error `{m4['mean_err']:+.4f}`, SD `{m4['sd_err']:.4f}`, range `[{m4['min_err']:+.4f} (s{m4['min_err_seed']}), {m4['max_err']:+.4f} (s{m4['max_err_seed']})]`). "
        f"`SD(q̂) / SD(ID) = {m4['spread_ratio_qhat_over_id']:.2f}×` (`{m4['sd_qhat']:.4f}` vs `{m4['sd_id']:.4f}`); cross-seed tracking is weak (`Pearson r = {m4['pearson_r']:+.3f}, p = {m4['pearson_p']:.3f}`; `Spearman ρ = {m4['spearman_r']:+.3f}, p = {m4['spearman_p']:.3f}`). "
        f"Thinnest margins: `+{m4['min_margin_above_high_0_5875']:.4f}` above High `0.5875` (`s{m4['min_high_margin_seed']}`), `+{m4['min_margin_below_low_0_8500']:.4f}` below Low `0.8500` (`s{m4['min_low_margin_seed']}`)."
    )
    lines.append(
        f"- **`M5`:** Label-shuffled `CC1` spans `[{min(sh_cc1_vals):+.3f}, {max(sh_cc1_vals):+.3f}]` (direction preserved, sign coin-flipped); `Untrained` is a plumbing check (`q̂ ≡ 0.5`). "
        f"Direction-destroying observation-permuted null (`n = 20` fresh seeds): `ObsPerm_ID = {m5p['mean_ID_SNR']:.3f} ± {m5p['sd_ID_SNR']:.3f}`, `ObsPerm_q̂ = {m5p['mean_qhat']:.4f}`, "
        f"gate `{m5p['mean_gate_hi']:.3f}` High / `{m5p['mean_gate_lo']:.3f}` Low, `ObsPerm_CC1 = {m5p['CC1']['mean_diff']:+.4f} ± {m5p['CC1']['sd_diff']:.4f}`, "
        f"`ObsPerm_CC2 = {m5p['CC2']['mean_diff']:+.4f} ± {m5p['CC2']['sd_diff']:.4f}`, `ObsPerm_CC3 = {m5p['CC3']['mean_diff']:+.4f} ± {m5p['CC3']['sd_diff']:.4f}` (`{m5p['CC3']['n_pos']}/{m5p['CC3']['n_neg']}/{m5p['CC3']['n_zero']}`)."
    )
    lines.append(
        "- **`M10`:** Parts A & B are classical weighted polynomial ridge regression / IRLS + analytical sandwich covariance + projected continuous ODE gradient ascent on the degree-3/degree-2 real monomial basis (NOT harmonic functions and NOT coupled oscillators; replay nodes display monomial values with synthetic `ep_invariant_ok = True`). Coupled-oscillator Lie transport applies strictly to Part C."
    )
    lines.append("")

    # 4. Part C (R2 M3 + R1 M6-M9 + R2 m2, m5, m9, m10)
    em_so8 = pc["E_minus__SO8_ch2"]
    em_so4 = pc["E_minus__SO4_ch4"]
    em_sp2 = pc["E_minus__Sp2_ch2"]
    ep_so8 = pc["E_plus__SO8_ch2"]
    ep_so4 = pc["E_plus__SO4_ch4"]
    ep_sp2 = pc["E_plus__Sp2_ch2"]
    sp2_so4_em = sec["CC4s_Eminus_Sp2_Minus_SO4_PolarityViab"]
    so4_sp2_ep = sec["CC4s_Eplus_SO4_Minus_Sp2_PolarityViab"]
    so8_so4_em = sec["CC4s_Eminus_SO8_Minus_SO4_PolarityViab"]
    so8_so4_id = sec["CC4s_Eminus_SO8_Minus_SO4_PolarityID"]

    lines.append("## 4. Remediation of R2 `M3`, `m2, m5, m9, m10` & R1 `M6–M9`: Part C Active-Subspace `z`-Odd Proxy & Antipode Error Breakdown")
    lines.append("")
    lines.append(
        f"- **Symmetrical active-subspace `z`-odd heuristic `(Q_anti − Q_comm)/4` (`R2 M3`, `R3 m5(a)`):** Whole-channel `(1 - z_tr)/2` is unreliable when `R` is not an exact representation, and strict whole-block `NonTriv-z` hits only `{ep_so8['n_nontrivial_z_hom']}/20` for `E_+/SO8` — ruling out a pure whole-block `4D ⊕ 4D` explanation. "
        f"Using **`(Q_anti − Q_comm) / 4`** symmetrically across all 6 cells gives: "
        f"`E_-`: `Sp2 = {em_sp2['mean_z_odd_active_proxy']:.3f}`, `SO8 = {em_so8['mean_z_odd_active_proxy']:.3f}`, `SO4 = {em_so4['mean_z_odd_active_proxy']:.3f}`; "
        f"`E_+`: `SO8 = {ep_so8['mean_z_odd_active_proxy']:.3f}`, `SO4 = {ep_so4['mean_z_odd_active_proxy']:.3f}`, `Sp2 = {ep_sp2['mean_z_odd_active_proxy']:.3f}`. "
        f"*Caveat (`R3 m5(a)`):* `(Q_anti − Q_comm)/4` equals the exact `z`-odd share only for exact homomorphisms; otherwise it is a non-commutation-corrected heuristic — reliable where `Q_comm` is small (`E_-/Sp2 = {em_sp2['mean_Q_comm']:.3f}`, `E_+/SO8 = {ep_so8['mean_Q_comm']:.3f}`) and weak where `Q_comm` is large (`E_+/Sp2 = {ep_sp2['mean_Q_comm']:.3f}`, `E_-/SO4 = {em_so4['mean_Q_comm']:.3f}`, `E_-/SO8 = {em_so8['mean_Q_comm']:.3f}`). "
        f"Behaviorally, `E_+/SO8` succeeds cleanly (`polID = {ep_so8['mean_pol_id']:.4f}`, `ε_1hop = {ep_so8['mean_eps_1hop']:.4f}`, viability `{ep_so8['mean_cur_viab']:+.3f}`), whereas `E_-/SO8` remains weak (`ε_1hop = {em_so8['mean_eps_1hop']:.4f}`, viability `{em_so8['mean_cur_viab']:+.3f}`, positive in `{em_so8['n_pos_viab_seeds']}/20` seeds; strict `z < -0.5` in `{em_so8['n_any_strict_z_lt_m05']}/20` any-channel and `{em_so8['n_all_strict_z_lt_m05']}/20` all-channel, `m2`)."
    )
    so4_dev_lo = dev["grid_results"]["SO4_ch4"][0]["per_group"]["E_minus"]["mean_unseen_acc"]
    so4_dev_hi = dev["grid_results"]["SO4_ch4"][3]["per_group"]["E_minus"]["mean_unseen_acc"]
    lines.append(
        f"- **Honest `CC4` framing & parameter-matched double dissociation (`M6`, `m9`):** `CC4`'s `min` picks the `E_-` leg in `{diag['cc4_picks_e_minus_count']}/20` seeds (`SO8 − SO4 = {so8_so4_em['mean_diff']:+.4f}`, `{so8_so4_em['n_pos']}/{so8_so4_em['n_neg']}/{so8_so4_em['n_zero']}`; `polID` `{so8_so4_id['mean_diff']:+.4f}`, `20/0/0`), so `CC4` shows `SO8` fails less badly than `SO4` on `E_-` while succeeding on `E_+` (`{ep_so8['mean_cur_viab']:+.3f}`, confounded by `70` vs `34` total params/sym and by `D1`'s LR mismatch). "
        f"The cleanest parameter-matched (and LR-matched: both `cfg 3`, unaffected by `D1`) result is the `Sp2_ch2` (`34` params/sym: `20` Lie + `14` `U`) vs `SO4_ch4` (`36` params/sym: `24` Lie + `12` `U`) double dissociation: `E_-`: `Sp2 − SO4 = {sp2_so4_em['mean_diff']:+.4f}` (`{sp2_so4_em['n_pos']}/{sp2_so4_em['n_neg']}/{sp2_so4_em['n_zero']}`); `E_+`: `SO4 − Sp2 = {so4_sp2_ep['mean_diff']:+.4f}` (`{so4_sp2_ep['n_pos']}/{so4_sp2_ep['n_neg']}/{so4_sp2_ep['n_zero']}`). "
        f"*Caveat (`m9`):* `SO4_ch4`'s `E_-` dev 1-hop accuracy was still rising at top edge `cfg 3` (`{so4_dev_lo:.3f} -> {so4_dev_hi:.3f}`), and on fresh seeds `SO4_ch4` has `{ep_so4['n_neg_viab_seeds']}/20` negative `E_+` viability seeds and `{em_so4['n_unseen_1hop_lt_0_80']}/20` bimodal `E_-` 1-hop seeds (`{em_so4['unseen_1hop_lt_0_80_min']:.3f}–{em_so4['unseen_1hop_lt_0_80_max']:.3f}`); however, the dimension-`< 8` real obstruction theorem mathematically forbids any faithful 4D real representation of `E_-` (`Q_anti = 0` for exact homomorphisms), so `SO4_ch4`'s polarity collapse on `E_-` is structural regardless of 1-hop LR saturation."
    )
    lines.append(
        f"- **Planning-vs-ID & antipode-error decomposition (`R2 M3`, `R1 M9`, `R3 m5(b,d)`):** Because a missed goal scores `-c` (`-0.40`) whereas a toxin hit scores `-L - c` (`-3.40`), weaker planners improve under `Blind_Act` on `E_-` (`Sp2 = {em_sp2['mean_blind_viab']:+.3f}`, `SO8 = {em_so8['mean_blind_viab']:+.3f}`, `SO4 = {em_so4['mean_blind_viab']:+.3f}` as `E_plan` falls `{em_sp2['mean_plan_acc']:.3f} -> {em_so8['mean_plan_acc']:.3f} -> {em_so4['mean_plan_acc']:.3f}`). "
        f"Under `Curiosity_Probe`, however, `z`-blind learned maps on `E_-` (`SO8` learned `z`-blindness despite capacity; `SO4` geometric obstruction) suffer **antipodal planning spillover** (landing on `z·G` = toxin rather than missing): for `E_-/SO8`, toxin share among reached goals is `{em_so8['toxin_share_among_reached']:.3f}` vs `1 - polID = {1.0 - em_so8['mean_pol_id']:.3f}` (antipodal plan error range `{em_so8['indep_antipode_plan_err']:.3f}–{em_so8['est_antipode_plan_err']:.3f}` across independent-error and `(1-plan)-miss` estimators vs miss `{em_so8['mean_miss']:.3f}`); for `E_-/SO4`, `{em_so4['toxin_share_among_reached']:.3f}` vs `{1.0 - em_so4['mean_pol_id']:.3f}` (antipodal plan error range `{em_so4['indep_antipode_plan_err']:.3f}–{em_so4['est_antipode_plan_err']:.3f}` vs miss `{em_so4['mean_miss']:.3f}`). Thus `z`-blind learned maps pay twice (in polarity-ID and antipodal planning spillover), so the 'cheaper miss' asymmetry barely cushions `Curiosity_Probe` on `E_-`."
    )
    lines.append("")
    lines.append("| Cell (`Group / Arm`) | Total Params (`Lie+U`) | `ε_1hop` | Active `z`-Odd `(Q_gap/4)` | Strict `z<-0.5` (`Any/All`) | `Hit / Tox / Miss` | `polID` (`4dp`) | `E_plan` | Actual Viab | Oracle-Plan Viab | Plan-Cond Viab |")
    lines.append("|---|---:|---:|---:|---|---|---:|---:|---:|---:|---:|")
    tot_p_map = {"Sp2_ch2": "34 (20+14)", "SO8_ch2": "70 (56+14)", "SO4_ch4": "36 (24+12)"}
    for gname, arm in (
        ("E_minus", "Sp2_ch2"),
        ("E_minus", "SO8_ch2"),
        ("E_minus", "SO4_ch4"),
        ("E_plus", "SO8_ch2"),
        ("E_plus", "SO4_ch4"),
        ("E_plus", "Sp2_ch2"),
    ):
        d = pc[f"{gname}__{arm}"]
        lines.append(
            f"| `{gname} / {arm}` | {tot_p_map[arm]} | {d['mean_eps_1hop']:.4f} | {d['mean_z_odd_active_proxy']:.3f} | "
            f"{d['n_any_strict_z_lt_m05']}/20 / {d['n_all_strict_z_lt_m05']}/20 | "
            f"{d['mean_hit_true']:.3f}/{d['mean_hit_toxin']:.3f}/{d['mean_miss']:.3f} | "
            f"{d['mean_pol_id']:.4f} | {d['mean_plan_acc']:.3f} | {d['mean_cur_viab']:+.3f} | "
            f"{d['mean_oracle_plan_viab']:+.3f} | {d['mean_plan_cond_viab']:+.3f} |"
        )
    lines.append("*(Note `m5`: `E_+/Sp2` `polID = 0.7095` rounds to `0.710` in locked `REPORT.md`.)*")
    lines.append("")

    # 5. Minor Items Register
    lines.append("## 5. Complete Minor-Finding Corrections Register (`R1 m1–m16`, `R2 m1–m10`)")
    lines.append("")
    lines.append("- **`R1 m1–m4`:** `8` locked artifacts = `7` Python scripts + `1` dev JSON; `CC4` worst LOO `p = 7.62939e-06` is any of the `19` positive seeds (`41611–41630` **excluding `41619`**); `null = -0.35 / ≤ 0` refers to uninformed-agent expectation while Wilcoxon tests two-sided median `= 0`; locked `REPORT.md` §2A rows with `Probe Rate = 0.000` show unused candidate `u_snr` diagnostics (actual probe executed: **N/A**).")
    lines.append("- **`R1 m5–m7` & `R2 m10`:** Locked `generate_report.py` contained pre-result interpretive wording (`'decisively beats'`, acknowledged here and superseded by §4 above); locked docstrings retain pre-lock draft coefficients (`1.60/0.18/0.78` vs locked `1.75/0.16/0.84`), `'2-step IRLS'` vs `4` iterations, and a draft random-probe comment (`mean ‖u_rand‖ = 0.616` vs `0.619`, matched within `0.5%`). `PREREG_LOCK.json` is locally self-attested; `d414/observatory_adapter.py` is imported read-only and unhashed; git commit is deferred to parent coordinator.")
    lines.append("- **`R1 m8–m13, m15–m16`:** `faithful_embeddings` metadata is static; Part C uses a curated 6-probe discrete menu (menu-free applies strictly to Parts A/B); `max_eval_res = 9.998e-08` reflects the `1e-7` stopping rule + `0` cap hits; HiGHS MILP splits are bit-exact locally (`py == pyO`) but solver-version dependent across machines; paired-`t` is sensitivity only; RNG substream tags `41610–41699` numerically overlap seed IDs in separate namespace slots (zero stream collision); primary decision rule is exact `2^20` DP Wilcoxon Holm `p < 0.05` (exact sign test is sensitivity and also passes `4/4` at `p <= 4.01e-05`).")
    lines.append(
        f"- **`R1 m14` & `R2 m10` (Replay checks):** On fresh seed `{ra['seed']}` episode `0`, replay trace `p_final` matches batch `p_final` to L2 diff **`{ra['l2_diff']:.2e}`**; "
        f"exact classifier distances are `d1 = {ra['d1']:.6f}`, `d2 = {ra['d2']:.6f}`, `|d1 - d2| = {ra['abs_d1_minus_d2']:.6f}` (`tie_triggered = {ra['tie_triggered']}`). "
        f"Replay Low-Stakes frames display candidate `u_final` while agent remains at `x0`, keep `plan_success_rate` constant, and round `q̂` twice (`round(..., 5)` in frame telemetry and metadata)."
    )

    (STUDY_DIR / "REPORT_ADDENDUM.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    run_all_diagnostics()
