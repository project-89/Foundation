#!/usr/bin/env python3
"""
EXP-LP-105B — Complete Native L=4 Multi-Thickness Direct Pati-Salam Court
(Chiral N_5=6,7 + SU(4) N_5=9) & Preregistered 3-Regime Living Cliff-Proximity
Philox4x32-10 Curvature-Excess Scaling Confirmation
==============================================================================

Strictly paired with Lean 4 Module 105
(`Foundation/Rung2_Matter_3D/LivingPatiSalamParityObstructionAndCliffAmplificationLaw.lean`)
and `EXP-LP-105A`.

Always a living, self-adjusting coupled-oscillator lattice (`dK/dt != 0`) benchmarked head-to-head
against exact-sweep-matched Uniform-Frozen, Profile-Matched Frozen, and Curvature-Ablated
Tangent-Linear (`F'' = 0`, retaining state-dependent mobility `R(K)`) controls under Directive #0.

Parts & Preregistered Gates (Astra Rung 2.10 Co-Design G1-G8):
  - B0 (G1): Predecessor digest verification (103A/B, 104A/B, 105A), SU(2)/SU(4) gauge invariance,
             reference-slice independence (z_ref=0 vs 3), polar projection conditioning (0 failures),
             RK3 Wilson-flow 4-vs-8 refinement, and Philox4x32-10 1-vs-8-thread deterministic replay
             with disjoint 0x105B... counter domains.
  - B1 (G2, G3, G4): Native L=4 (V=256) pure-gauge calibration (xi=6.0, 56 epochs, final 16
                     pre-update projections, RK3 flow t=0.04) of the 3 missing slab geometries:
                       * Chiral_d4 N_5=6 (Living Cold, Living Hot, FrzUnif Cold, FrzProf Cold)
                       * Chiral_d4 N_5=7 (Living Cold, Living Hot, FrzUnif Cold, FrzProf Cold)
                       * SU(4)     N_5=9 (Living Cold, Living Hot, FrzUnif Cold, FrzProf Cold)
                     Inverted strictly inside locked EXP-LP-103B L=4 SU(2) (12-pt) & SU(4) (10-pt)
                     monotone ladders (zero extrapolation!). Combined with locked 103B (SU(4) N_8,
                     Chiral N_8) & 104B (Sp(4) N_7, N_8) into the complete 144-row (108 unique)
                     100% non-perturbative L=4 Direct Pati-Salam multi-thickness court (cold/hot x
                     flow/unflowed + zero-leakage invariance + 2-loop continuous inverse diagnostic).
  - B2 (G5, G6, G7, G8): Preregistered 3-regime uniform horizontal loading sweep at fixed geometry
                         (L=3, N_5=7, xi=6.5, h=0,+-0.075) across delta_0 in {+0.08 (far), 0.0 (mid),
                         -0.08 (near)}: 8 independent paired Philox4x32-10 blocks x 3 regimes x
                         (72 baseline + 6 cloned 64-epoch continuations {L0, Lm, Lp, T0, Tm, Tp},
                         regime-specific tangent anchoring retaining R(K), primary window epochs 33-64,
                         sensitivities tail24/tail16/ep25-40).
                         Tests 3 preregistered monotone ordering hypotheses with exact intersection-union
                         p_j = max(p_{near-mid}, p_{mid-far}) and 3-hypothesis Holm-Bonferroni (alpha=0.05):
                           * H1: X_near > X_mid > X_far   (raw collective curvature excess X = D_L - D_T)
                           * H2: Q_near > Q_mid > Q_far   (normalized excess Q = X / ((dc_-)^2 + (dc_+)^2))
                           * H3: R_near > R_mid > R_far   (compliance DiD R = m_L - m_T)
                         Primary small-sample test: exact one-sided paired sign test (ties conservative),
                         reported alongside distinct paired Student t_7, ratio-of-means cross-regime
                         covariance, and delete-one-block jackknife sensitivities.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import root
from scipy.stats import binomtest, t as scipy_t

SCRIPT_PATH = Path(__file__).resolve()
EXP_DIR = SCRIPT_PATH.parent
REPO_ROOT = EXP_DIR.parent.parent
RESULTS_DIR = EXP_DIR / "results"
FIGURES_DIR = EXP_DIR / "figures"

MOD105_LEAN = REPO_ROOT / "Foundation" / "Rung2_Matter_3D" / "LivingPatiSalamParityObstructionAndCliffAmplificationLaw.lean"
LOCKED_071D = RESULTS_DIR / "exp_lp071d_results.json"
LOCKED_103A = RESULTS_DIR / "exp_lp103a_results.json"
LOCKED_103B = RESULTS_DIR / "exp_lp103b_results.json"
LOCKED_104A = RESULTS_DIR / "exp_lp104a_results.json"
LOCKED_104B = RESULTS_DIR / "exp_lp104b_results.json"
LOCKED_105A = RESULTS_DIR / "exp_lp105a_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp105b_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp105b_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig125_exp_lp105b_native_L4_court_and_3regime_cliff_scaling.png"


def _load_module(name: str, relpath: str):
    path = REPO_ROOT / relpath
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


exp105a = _load_module("exp105a_105b", "experiments/lattice_physics/exp_lp105a_patisalam_parity_obstruction_thin_chiral_and_2048_court.py")
exp104b = exp105a.exp104b
exp104a = exp105a.exp104a
exp103b = exp105a.exp103b
exp103a = exp105a.exp103a
exp102b = exp105a.exp102b
exp102a = exp105a.exp102a
exp101a = exp105a.exp101a
exp100b = exp105a.exp100b
exp100a = exp105a.exp100a
exp099a = exp105a.exp099a
exp075 = exp105a.exp075

MAX_WORKERS = min(8, os.cpu_count() or 4)
RVH_ISO_A4 = float(exp102b.RVH_ISO_A4)
CG_SU4_A4 = math.pi * math.sqrt(5.0) / 2.0
K_STAR_SU4 = 0.71628033018  # Exact SU(4) open-loop saddle-node at r=6 (verified in 105A)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--short"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


# ==============================================================================
# PART B0 — PREDECESSOR INTEGRITY, GAUGE/FLOW & PHILOX DOMAIN SELF-TESTS (G1)
# ==============================================================================

def run_part_b0_self_tests() -> dict[str, Any]:
    t0 = time.perf_counter()

    # 1. Verify predecessor sidecars match actual files
    pred_files = [LOCKED_103A, LOCKED_103B, LOCKED_104A, LOCKED_104B, LOCKED_105A]
    pred_digests = {}
    sidecars_ok = True
    for p in pred_files:
        got = sha256_file(p)
        sc = Path(str(p) + ".sha256")
        exp_sha = sc.read_text().strip().split()[0] if sc.exists() else ""
        ok = (got == exp_sha)
        sidecars_ok = sidecars_ok and ok
        pred_digests[p.name] = {"sha256": got, "sidecar_match": ok}

    # 2. Run SU(2)/SU(4) gauge invariance, reference-slice, polar & RK3 flow refinement checks from 103B
    b0_sun = exp103b.run_part_b0_self_tests()

    # 3. Philox4x32-10 1-vs-8-thread deterministic replay under disjoint 0x105B domain
    L_c, N5_c = 2, 3
    V_c = L_c ** 4
    bh_c = np.full(N5_c, 1.8, dtype=np.float64)
    bv_c = np.full(N5_c - 1, 30.0, dtype=np.float64)

    def _probe(tid: int):
        u = np.zeros(N5_c * V_c * 5 * 32, dtype=np.float64)
        va = np.zeros((N5_c - 1) * V_c * 32, dtype=np.float64)
        vb = np.zeros((N5_c - 1) * V_c * 32, dtype=np.float64)
        rh = np.zeros(16, dtype=np.int64)
        p4, p5, ah = exp104b._c99_step_su4_cbrng(L_c, N5_c, bh_c, bv_c, 6, 6, 1, 0x105B00000001, 5, 0, u, va, vb, rh)
        return p4, p5, ah, u

    r0 = _probe(0)
    with ThreadPoolExecutor(max_workers=8) as ex:
        rs = list(ex.map(_probe, range(8)))
    philox_bit_exact = all(
        np.array_equal(r0[0], r[0]) and np.array_equal(r0[1], r[1]) and r0[2] == r[2] and np.array_equal(r0[3], r[3])
        for r in rs
    )

    # Check strict key disjointness across 8 blocks x 3 regimes x (base vs cont) & vs 104B keys (0x104B...)
    all_keys = set()
    for b in range(8):
        for r_i in range(3):
            all_keys.add(0x105B00000000 | (b << 16) | (r_i << 8) | 0x01)
        all_keys.add(0x105B00000000 | (b << 16) | 0x00FF)
    keys_disjoint = (len(all_keys) == 8 * 4 and all((k >> 32) == 0x105B for k in all_keys))

    g1_ok = bool(
        sidecars_ok
        and b0_sun["all_b0_tests_pass"]
        and philox_bit_exact
        and keys_disjoint
    )
    elapsed = time.perf_counter() - t0
    print(
        f"[B0] done in {elapsed:.1f}s | G1={g1_ok} (sidecars={sidecars_ok}, sun_b0={b0_sun['all_b0_tests_pass']}, "
        f"philox_bit_exact={philox_bit_exact}, keys_disjoint={keys_disjoint})",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "G1_pass": g1_ok,
        "predecessor_sidecars_verified": sidecars_ok,
        "predecessor_digests": pred_digests,
        "sun_gauge_polar_flow_self_tests": b0_sun,
        "philox_105b_domain_bit_exact_1_vs_8": philox_bit_exact,
        "philox_105b_keys_disjoint_from_104b": keys_disjoint,
    }


# ==============================================================================
# PART B1 — NATIVE L=4 CALIBRATION (Chiral N_5=6,7 & SU(4) N_5=9) + 144-ROW COURT
# ==============================================================================

def _invert_on_locked_ladder_conditional(
    obs_samps: np.ndarray, ladder: list[dict], mean_key: str, se_key: str, n_boot: int, seed: int
) -> dict[str, Any]:
    """Invert 5D slab samples on locked 103B L=4 ladder means (zero extrapolation!).
    Reports BOTH:
      - se_slab_block_boot_conditional_on_locked_ladder (circular block-bootstrap blen=2 on the 16 slab projections)
      - se_with_locked_ladder_bracket_quad (adding bracketing locked ladder rungs' reported SE in quadrature).
    Explicitly discloses that locked 103B raw ladder samples were pruned before serialization.
    """
    xs = np.array([float(r["A_4D_lat"]) for r in ladder], dtype=np.float64)
    ys = np.array([float(r[mean_key]) for r in ladder], dtype=np.float64)
    yses = np.array([float(r[se_key]) for r in ladder], dtype=np.float64)
    y_obs = float(np.mean(obs_samps))
    strictly_interior = bool(ys[0] < y_obs < ys[-1])
    if not strictly_interior:
        return {
            "obs_mean": y_obs, "strictly_interior": False, "A_eq_4D_lat": float("nan"),
            "beta_eq_4D_lat": float("nan"), "se_slab_block_boot_conditional_on_locked_ladder": float("nan"),
            "se_with_locked_ladder_bracket_quad": float("nan"), "n_boot_valid": 0,
        }
    a_pt = float(np.interp(y_obs, ys, xs))
    # Bracket index for local slope & ladder SE propagation
    idx_hi = int(np.searchsorted(ys, y_obs))
    idx_lo = max(0, idx_hi - 1)
    idx_hi = min(len(ys) - 1, idx_lo + 1)
    slope_dx_dy = (xs[idx_hi] - xs[idx_lo]) / (ys[idx_hi] - ys[idx_lo])
    w_hi = (y_obs - ys[idx_lo]) / (ys[idx_hi] - ys[idx_lo])
    w_lo = 1.0 - w_hi
    se_lad_prop = abs(slope_dx_dy) * math.hypot(w_lo * yses[idx_lo], w_hi * yses[idx_hi])

    rng = np.random.default_rng(seed)
    m = len(obs_samps)
    blen = 2
    n_blks = m // blen
    boots = []
    for _ in range(n_boot):
        starts = rng.integers(0, m, size=n_blks)
        idx = np.concatenate([(s + np.arange(blen)) % m for s in starts])
        yb = float(np.mean(obs_samps[idx]))
        if ys[0] <= yb <= ys[-1]:
            boots.append(float(np.interp(yb, ys, xs)))
    se_slab = float(np.std(boots, ddof=1)) if len(boots) >= 2 else float("nan")
    se_quad = math.hypot(se_slab, se_lad_prop) if math.isfinite(se_slab) else float("nan")
    cg_unit = (math.pi * math.sqrt(5.0)) if int(ladder[0]["N"]) == 2 else (math.pi * math.sqrt(5.0) / 2.0)
    return {
        "obs_mean": y_obs,
        "strictly_interior": strictly_interior,
        "A_eq_4D_lat": a_pt,
        "beta_eq_4D_lat": float(a_pt / cg_unit),
        "se_slab_block_boot_conditional_on_locked_ladder": se_slab,
        "se_locked_ladder_bracket_propagated": float(se_lad_prop),
        "se_with_locked_ladder_bracket_quad": float(se_quad),
        "n_boot_valid": len(boots),
        "uncertainty_note": "Conditional on locked 103B ladder means (raw ladder samples pruned in 103B); bracket SE propagated in quadrature.",
    }


def _build_clean_144_L4_court(
    d103a: dict, A4_map: dict[int, float], A2_map: dict[int, float], Ah_map: dict[int, float], label: str
) -> dict[str, Any]:
    """Strictly zero-PDG-contact builder of the complete 144-row native L=4 multi-thickness court."""
    _f = lambda x: float(Fraction(str(x)))
    a1_103 = d103a["parts"]["a1_direct_ps_vacuum_hessian_and_betas"]["exact_rational_betas"]
    b_chiR = np.array([_f(x) for x in a1_103["PS_chiR"]["b"]], dtype=np.float64)
    B_chiR = np.array([[_f(x) for x in r] for r in a1_103["PS_chiR"]["B"]], dtype=np.float64)
    b_LR = np.array([_f(x) for x in a1_103["PS_chiL_chiR"]["b"]], dtype=np.float64)
    B_LR = np.array([[_f(x) for x in r] for r in a1_103["PS_chiL_chiR"]["B"]], dtype=np.float64)
    betas_100b = exp100b.build_ps_and_flipped_betas(exp100a)
    b_ir, B_ir = betas_100b["ps_ir"]
    b_sm, B_sm = betas_100b["sm"]

    rows = []
    for n4 in (8, 9):
        for nl in (6, 7, 8):
            for nr in (6, 7, 8):
                for nh in (7, 8):
                    A4, AL, AR, Ah = float(A4_map[n4]), float(A2_map[nl]), float(A2_map[nr]), float(Ah_map[nh])
                    for mod_nm, bu, Bu in [("PS_chiR", b_chiR, B_chiR), ("PS_chiL_chiR", b_LR, B_LR)]:
                        for t_br in (0.0, 2.0):
                            rg = exp103a._run_patisalam_2loop_clean(bu, Bu, b_ir, B_ir, b_sm, B_sm, A4, AL, AR, Ah, t_br, 4.0)
                            rows.append({
                                "N4": n4, "NL": nl, "NR": nr, "Nh": nh, "xi_geom": 6.0,
                                "symmetric_weak": bool(nl == nr),
                                "model": mod_nm, "t_break": float(t_br),
                                "A_uv_4_L_R_h": [A4, AL, AR, Ah],
                                "valid": bool(rg["valid"]),
                                "t_hc": rg.get("t_hc"),
                                "A_IR_6f_clean": rg.get("A_IR_6f_clean"),
                            })
    return {"calibration_lane": label, "n_rows": len(rows), "rows": rows}


def run_part_b1_native_L4_and_144_court(
    clr: exp100b.MultiGroupCLRSolver, d103a: dict, d103b: dict, d104a: dict, d104b: dict
) -> dict[str, Any]:
    t0 = time.perf_counter()
    tables4 = exp102b._build_a4_index_tables(4)
    s4_map = dict(d104a["parts"]["a1_hypercolor_betas_anomalies_and_casimir_inversion"]["four_dim_shifts_A4_and_Z4"]["A4_aeff"])
    s4_su2 = float(s4_map["SU(2)"])
    s4_su4 = float(s4_map["SU(4)"])

    # 1. Inspect locked 103B ladders (12 SU(2) pts, 10 SU(4) pts) & verify strict monotonicity
    b1_103 = d103b["parts"]["b1_cross_group_L4_openslab_calibration"]
    lad_su2 = b1_103["su2_4d_L4_ladder_cold"]
    lad_su4 = b1_103["su4_4d_L4_ladder_cold"]
    su2_mono = bool(
        all(lad_su2[i + 1]["P0_mean"] > lad_su2[i]["P0_mean"] for i in range(len(lad_su2) - 1))
        and all(lad_su2[i + 1]["P0_flow_mean"] > lad_su2[i]["P0_flow_mean"] for i in range(len(lad_su2) - 1))
    )
    su4_mono = bool(
        all(lad_su4[i + 1]["P0_mean"] > lad_su4[i]["P0_mean"] for i in range(len(lad_su4) - 1))
        and all(lad_su4[i + 1]["P0_flow_mean"] > lad_su4[i]["P0_flow_mean"] for i in range(len(lad_su4) - 1))
    )

    # 2. Wave 1: 9 independent L=4 slabs (3 new geometries x {Liv_Cold, Liv_Hot, FrzUnif_Cold}) in parallel
    w1_specs = [
        ("L4_Chiral_N6_xi6_Liv_Cold", "Chiral_d4", 6, 6.0, "living", True, 0.0, 91001),
        ("L4_Chiral_N6_xi6_Liv_Hot",  "Chiral_d4", 6, 6.0, "living", False, 0.0, 91002),
        ("L4_Chiral_N6_xi6_FrzUnif",  "Chiral_d4", 6, 6.0, "frozen_uniform", True, 0.0, 91003),
        ("L4_Chiral_N7_xi6_Liv_Cold", "Chiral_d4", 7, 6.0, "living", True, 0.0, 91101),
        ("L4_Chiral_N7_xi6_Liv_Hot",  "Chiral_d4", 7, 6.0, "living", False, 0.0, 91102),
        ("L4_Chiral_N7_xi6_FrzUnif",  "Chiral_d4", 7, 6.0, "frozen_uniform", True, 0.0, 91103),
        ("L4_SU4_N9_xi6_Liv_Cold",    "SU4",       9, 6.0, "living", True, 0.0, 91201),
        ("L4_SU4_N9_xi6_Liv_Hot",     "SU4",       9, 6.0, "living", False, 0.0, 91202),
        ("L4_SU4_N9_xi6_FrzUnif",     "SU4",       9, 6.0, "frozen_uniform", True, 0.0, 91203),
    ]
    runs: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [
            (sp[0], ex.submit(exp103b._run_5d_L4_slab_with_zm, clr, tables4, sp[0], sp[1], sp[2], sp[3], sp[4], sp[5], sp[6], sp[7], 56))
            for sp in w1_specs
        ]
        for tag, fut in futs:
            runs[tag] = fut.result()

    # Wave 2: 3 Profile-Matched Frozen controls copying exact Living Cold endpoint profiles
    w2_specs = [
        ("L4_Chiral_N6_xi6_FrzProf", "Chiral_d4", 6, 6.0, "frozen_profile", True, 0.0, 91004,
         np.array(runs["L4_Chiral_N6_xi6_Liv_Cold"]["K_h_profile"]), np.array(runs["L4_Chiral_N6_xi6_Liv_Cold"]["K_v_profile"])),
        ("L4_Chiral_N7_xi6_FrzProf", "Chiral_d4", 7, 6.0, "frozen_profile", True, 0.0, 91104,
         np.array(runs["L4_Chiral_N7_xi6_Liv_Cold"]["K_h_profile"]), np.array(runs["L4_Chiral_N7_xi6_Liv_Cold"]["K_v_profile"])),
        ("L4_SU4_N9_xi6_FrzProf",    "SU4",       9, 6.0, "frozen_profile", True, 0.0, 91204,
         np.array(runs["L4_SU4_N9_xi6_Liv_Cold"]["K_h_profile"]), np.array(runs["L4_SU4_N9_xi6_Liv_Cold"]["K_v_profile"])),
    ]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs2 = [
            (sp[0], ex.submit(exp103b._run_5d_L4_slab_with_zm, clr, tables4, sp[0], sp[1], sp[2], sp[3], sp[4], sp[5], sp[6], sp[7], 56, sp[8], sp[9]))
            for sp in w2_specs
        ]
        for tag, fut in futs2:
            runs[tag] = fut.result()

    # 3. Calibrate all 12 runs against locked 103B ladders + verify ALL horizontal & vertical bonds alive + 1-loop T_open
    for idx, (tag, rec) in enumerate(runs.items()):
        Kh = np.array(rec["K_h_profile"], dtype=np.float64)
        Kv = np.array(rec["K_v_profile"], dtype=np.float64)
        rec["all_h_and_v_bonds_alive"] = bool(np.all(Kh > 0.08) and np.all(Kv > 0.08))
        if rec["mode"] == "living" and (not rec["all_h_and_v_bonds_alive"]):
            rec["stationarity_status"] = "collapsed"
        is_su4 = (rec["family"] == "SU4")
        lad = lad_su4 if is_su4 else lad_su2
        s4_v = s4_su4 if is_su4 else s4_su2
        zm = rec["zeromode"]
        inv_p0 = _invert_on_locked_ladder_conditional(np.array(zm["P0_samples"]), lad, "P0_mean", "P0_se", 1000, 92001 + idx)
        inv_pf = _invert_on_locked_ladder_conditional(np.array(zm["P0_flow_samples"]), lad, "P0_flow_mean", "P0_flow_se", 1000, 92101 + idx)
        _, ev_o, _ = exp102a._build_slab_D(Kh, Kv, RVH_ISO_A4 * (rec["xi_geom"] ** 2), periodic=False)
        C_A, C_F = (4.0, 15.0 / 8.0) if is_su4 else (2.0, 0.75)
        T_1loop = float(exp103a._eval_heavy_magnetic_strip_sun(ev_o[1:], C_A=C_A, C_F=C_F, L1_list=(16, 24, 32), M34=10, M12=20)["T_total"])
        A_b = float(rec["A_bare_last16_mean"])
        rec["nonpert_calibration"] = {
            "from_P0": inv_p0,
            "from_P0_flow": inv_pf,
            "A_MSbar_P0": (inv_p0["A_eq_4D_lat"] + s4_v) if inv_p0["strictly_interior"] else None,
            "A_MSbar_flow": (inv_pf["A_eq_4D_lat"] + s4_v) if inv_pf["strictly_interior"] else None,
            "direct_heavy_shift_P0": (inv_p0["A_eq_4D_lat"] - A_b) if inv_p0["strictly_interior"] else None,
            "direct_heavy_shift_flow": (inv_pf["A_eq_4D_lat"] - A_b) if inv_pf["strictly_interior"] else None,
            "ref_1loop_T_open_actual_profile": T_1loop,
            "beats_zero_heavy_both": bool(
                inv_p0["strictly_interior"] and inv_pf["strictly_interior"]
                and abs((inv_p0["A_eq_4D_lat"] - A_b) - T_1loop) < abs(inv_p0["A_eq_4D_lat"] - A_b)
                and abs((inv_pf["A_eq_4D_lat"] - A_b) - T_1loop) < abs(inv_pf["A_eq_4D_lat"] - A_b)
            ),
        }
        # Verify frozen_profile exact match to living cold endpoint
        if rec["mode"] == "frozen_profile":
            liv_tag = tag.replace("_FrzProf", "_Liv_Cold")
            rec["profile_match_to_liv_cold_max_err"] = float(max(
                np.max(np.abs(Kh - np.array(runs[liv_tag]["K_h_profile"]))),
                np.max(np.abs(Kv - np.array(runs[liv_tag]["K_v_profile"]))),
            ))
        # Clean raw sample arrays after bootstrap
        zm.pop("P0_samples", None)
        zm.pop("P0_flow_samples", None)

    # 4. Assemble all 4 calibration sensitivities of the complete 144-row native L=4 court
    r103 = b1_103["five_dim_L4_runs"]
    r104 = d104b["parts"]["b1_native_sp4_L4_calibration_and_thickness"]["five_dim_L4_sp4_runs"]

    def _lane_maps(cold: bool, flow: bool):
        suf = "Cold" if cold else "Hot"
        ck = "A_MSbar_flow" if flow else "A_MSbar_P0"
        A4_m = {
            8: float(r103[f"L4_SU4_N8_xi6_Liv_PG_{suf}"]["nonpert_calibration"][ck]),
            9: float(runs[f"L4_SU4_N9_xi6_Liv_{suf}"]["nonpert_calibration"][ck]),
        }
        A2_m = {
            6: float(runs[f"L4_Chiral_N6_xi6_Liv_{suf}"]["nonpert_calibration"][ck]),
            7: float(runs[f"L4_Chiral_N7_xi6_Liv_{suf}"]["nonpert_calibration"][ck]),
            8: float(r103[f"L4_Chiral_N8_xi6_Liv_PG_{suf}"]["nonpert_calibration"][ck]),
        }
        Ah_m = {
            7: float(r104[f"L4_Sp4_N7_xi6_Liv_{suf}"]["nonpert_calibration"][ck]),
            8: float(r104[f"L4_Sp4_N8_xi6_Liv_{suf}"]["nonpert_calibration"][ck]),
        }
        return A4_m, A2_m, Ah_m

    # Live-memory zero-leakage test on the primary Cold-Flow 144-row L=4 catalogue
    ext = dict(exp101a.PDG2024_EXTERNAL_BUNDLE)
    A4_cf, A2_cf, Ah_cf = _lane_maps(True, True)
    cat_cf_orig = _build_clean_144_L4_court(d103a, A4_cf, A2_cf, Ah_cf, "cold_flow")
    bundle_mods = [m for m in list(sys.modules.values()) if m is not None and hasattr(m, "PDG2024_EXTERNAL_BUNDLE")]
    saved_b = [(m, getattr(m, "PDG2024_EXTERNAL_BUNDLE")) for m in bundle_mods]
    try:
        for m, _ in saved_b: setattr(m, "PDG2024_EXTERNAL_BUNDLE", None)
        cat_cf_del = _build_clean_144_L4_court(d103a, A4_cf, A2_cf, Ah_cf, "cold_flow")
        pert = {k: (v * 1.20 if isinstance(v, (int, float)) else v) for k, v in ext.items()}
        for m, _ in saved_b: setattr(m, "PDG2024_EXTERNAL_BUNDLE", pert)
        cat_cf_p20 = _build_clean_144_L4_court(d103a, A4_cf, A2_cf, Ah_cf, "cold_flow")
    finally:
        for m, ob in saved_b: setattr(m, "PDG2024_EXTERNAL_BUNDLE", ob)
    b_o = json.dumps(cat_cf_orig, sort_keys=True)
    b_d = json.dumps(cat_cf_del, sort_keys=True)
    b_p = json.dumps(cat_cf_p20, sort_keys=True)
    l4_zero_leak = bool(b_o == b_d == b_p)

    # Strictly downstream PDG 2024 scoring across all 4 calibration sensitivities
    mass_ratios = {k: ext[k] for k in ("m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ", "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ")}

    def _score_l4_lane(cat_d: dict):
        scored = []
        hist = {0: 0, 1: 0, 2: 0, 3: 0}
        uniq_seen = set(); u_val = 0; u_two = 0; u_tri = 0
        two_rows = []
        for r in cat_d["rows"]:
            if not r["valid"]:
                scored.append({**r, "pdg_eval": None}); continue
            m = exp099a.scheme_consistent_matching(r["A_IR_6f_clean"], mass_ratios, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"])
            s2, als, a0 = float(m["s2_5f_PDG_Eq10p27"]), float(m["alpha_s_5f_top_decoupled"]), float(m["alpha_OS_inv_0_measured_had5_arm"])
            ps2 = bool(abs(s2 - ext["sin2_thetaW_MSbar_MZ_5f"]) <= ext["sin2_thetaW_tol_theory"])
            pas = bool(abs(als - ext["alpha_s_MZ_5f"]) <= ext["alpha_s_tol_theory"])
            pa0 = bool(abs(a0 - ext["inv_alpha_OS_0"]) <= ext["inv_alpha_0_tol_theory"])
            np_i = int(ps2) + int(pas) + int(pa0)
            hist[np_i] += 1
            ev = {"sin2_thetaW_5f": s2, "alpha_s_5f": als, "inv_alpha_OS_0": a0, "pass_sin2_thetaW": ps2, "pass_alpha_s": pas, "pass_inv_alpha_0": pa0, "n_passes": np_i, "within_all3_tol": bool(np_i == 3)}
            rec_s = {**r, "pdg_eval": ev}
            scored.append(rec_s)
            if np_i == 2: two_rows.append(rec_s)
            uk = (r["N4"], r["NL"], r["NR"], r["Nh"], float(r["t_break"]), ("t0" if r["t_break"] == 0.0 else r["model"]))
            if uk not in uniq_seen:
                uniq_seen.add(uk); u_val += 1
                if np_i == 2: u_two += 1
                if np_i == 3: u_tri += 1
        return {
            "n_rows": len(scored), "n_valid": sum(hist.values()),
            "n_unique_valid": u_val, "pass_hist_labeled": {str(k): v for k, v in hist.items()},
            "unique_two_passes": u_two, "unique_triple_passes": u_tri,
            "two_pass_rows": two_rows, "scored_rows": scored,
        }

    lane_summaries = {}
    cold_flow_parity_slice = []
    for lname, cold, flow in [("cold_flow", True, True), ("cold_unflowed", True, False), ("hot_flow", False, True), ("hot_unflowed", False, False)]:
        A4m, A2m, Ahm = _lane_maps(cold, flow)
        cd = cat_cf_orig if lname == "cold_flow" else _build_clean_144_L4_court(d103a, A4m, A2m, Ahm, lname)
        sm = _score_l4_lane(cd)
        if lname == "cold_flow":
            cold_flow_parity_slice = [
                r for r in sm["scored_rows"]
                if r["N4"] == 8 and r["Nh"] == 7 and r["model"] == "PS_chiR" and abs(r["t_break"] - 2.0) < 1e-9
            ]
        sm.pop("scored_rows", None)
        lane_summaries[lname] = {"anchors": {"A4": A4m, "A2": A2m, "Ah": Ahm}, **sm}

    # Exact L=4 continuous 2-loop electroweak inversion at locked N4=8 (37.990) & Nh=7 (35.643)
    _f = lambda x: float(Fraction(str(x)))
    a1_103 = d103a["parts"]["a1_direct_ps_vacuum_hessian_and_betas"]["exact_rational_betas"]
    b_chiR = np.array([_f(x) for x in a1_103["PS_chiR"]["b"]], dtype=np.float64)
    B_chiR = np.array([[_f(x) for x in r] for r in a1_103["PS_chiR"]["B"]], dtype=np.float64)
    b_LR = np.array([_f(x) for x in a1_103["PS_chiL_chiR"]["b"]], dtype=np.float64)
    B_LR = np.array([[_f(x) for x in r] for r in a1_103["PS_chiL_chiR"]["B"]], dtype=np.float64)
    betas_100b = exp100b.build_ps_and_flipped_betas(exp100a)
    b_ir, B_ir = betas_100b["ps_ir"]; b_sm, B_sm = betas_100b["sm"]

    Delta_L4 = 0.5 * (A2_cf[8] - A2_cf[6])
    a0_L4 = A2_cf[6] - 6.0 * Delta_L4
    eps_N7_L4 = A2_cf[7] - (a0_L4 + 7.0 * Delta_L4)
    l4_cont_inv = {}
    for mod_nm, bu, Bu in [("PS_chiR", b_chiR, B_chiR), ("PS_chiL_chiR", b_LR, B_LR)]:
        def _res(x):
            rg = exp103a._run_patisalam_2loop_clean(bu, Bu, b_ir, B_ir, b_sm, B_sm, A4_cf[8], float(x[0]), float(x[1]), Ah_cf[7], 2.0, 4.0)
            m = exp099a.scheme_consistent_matching(rg["A_IR_6f_clean"], mass_ratios, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"])
            return np.array([float(m["s2_5f_PDG_Eq10p27"]) - ext["sin2_thetaW_MSbar_MZ_5f"], float(m["alpha_OS_inv_0_measured_had5_arm"]) - ext["inv_alpha_OS_0"]])
        sol = root(_res, np.array([37.9, 46.4]), method="hybr", tol=1e-12)
        ALs, ARs = float(sol.x[0]), float(sol.x[1])
        l4_cont_inv[mod_nm] = {
            "AL_star": ALs, "AR_star": ARs, "S_star": ALs + ARs, "D_star": ARs - ALs,
            "Delta_L4_chiral": Delta_L4, "eps_N7_L4": eps_N7_L4, "D_star_over_Delta_L4": (ARs - ALs) / Delta_L4,
            "converged": bool(sol.success and np.max(np.abs(sol.fun)) < 1e-9),
        }

    elapsed = time.perf_counter() - t0
    print(
        f"[B1] done in {elapsed:.1f}s | L4 new Cold(flow): Chiral_N6={A2_cf[6]:.3f}, Chiral_N7={A2_cf[7]:.3f}, SU4_N9={A4_cf[9]:.3f} | "
        f"144-row court triple=(CF:{lane_summaries['cold_flow']['pass_hist_labeled']['3']}, "
        f"CU:{lane_summaries['cold_unflowed']['pass_hist_labeled']['3']}, "
        f"HF:{lane_summaries['hot_flow']['pass_hist_labeled']['3']}, "
        f"HU:{lane_summaries['hot_unflowed']['pass_hist_labeled']['3']}) "
        f"two_pass_CF={lane_summaries['cold_flow']['pass_hist_labeled']['2']} zero_leak={l4_zero_leak}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "locked_ladders_monotone": {"su2": su2_mono, "su4": su4_mono},
        "new_L4_12_runs": runs,
        "native_L4_144row_court_by_sensitivity": lane_summaries,
        "cold_flow_parity_slice_N4_8_Nh_7_t2_chiR": cold_flow_parity_slice,
        "L4_clean_court_zero_leakage": {
            "byte_identical": l4_zero_leak,
            "sha256_orig": hashlib.sha256(b_o.encode()).hexdigest(),
            "sha256_del": hashlib.sha256(b_d.encode()).hexdigest(),
            "sha256_p20": hashlib.sha256(b_p.encode()).hexdigest(),
        },
        "L4_continuous_electroweak_inversion_diagnostic": l4_cont_inv,
    }


# ==============================================================================
# PART B2 — PREREGISTERED 3-REGIME LIVING CLIFF-PROXIMITY PHILOX4x32-10 SWEEP
# ==============================================================================

REGIMES = [
    ("far",  +0.08),
    ("mid",   0.00),
    ("near", -0.08),
]


def _run_su4_b2_stress_arm(
    clr: exp100b.MultiGroupCLRSolver, mode: str, n_epochs: int,
    seed_key: int, epoch_offset: int, delta_0: float, h_val: float,
    init_Kh: np.ndarray, init_Kv: np.ndarray,
    init_U4: np.ndarray, init_VA: np.ndarray, init_VB: np.ndarray,
    lin_params: dict[str, np.ndarray] | None = None,
) -> dict[str, Any]:
    """Matched-sweep L=3, N_5=7, xi=6.5 SU(4) continuation under uniform horizontal loading
    beta_{h,s} = K_{h,s} + delta_0 + h_val, retaining state-dependent mobility R(K) in tangent mode.
    """
    L, N5 = 3, 7
    xi_geom = 6.5
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    n_vert = N5 - 1

    Kh = init_Kh.copy(); Kv = init_Kv.copy()
    U4 = init_U4.copy(); VA = init_VA.copy(); VB = init_VB.copy()

    pre_Kw, post_Kw, cw_hist, ia_hist = [], [], [], []
    rho_w_hist, keq_w_hist, ep_id_err_hist = [], [], []
    rej_hist = np.zeros(16, dtype=np.int64)
    min_applied_bh = 1e9
    min_Kh_seen = 1e9
    min_Kv_seen = 1e9
    any_clipped = False
    total_hb = 0
    total_meas = 0

    for ep in range(n_epochs):
        pre_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        bh = np.zeros(N5, dtype=np.float64)
        for s in range(N5):
            if Kh[s] > K_cut:
                val = Kh[s] + delta_0 + h_val
                min_applied_bh = min(min_applied_bh, val)
                if val <= 0.0:
                    any_clipped = True
                bh[s] = max(0.0, val)
        bv = np.array([(rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
        nth, nm = 6, 10
        total_hb += nth + nm; total_meas += nm
        P4, P5, _ = exp104b._c99_step_su4_cbrng(
            L, N5, bh, bv, nth, nm, 0, seed_key, epoch_offset + ep, 2, U4, VA, VB, rej_hist
        )
        P4s = 0.5 * (P4 + P4[::-1]); P5s = 0.5 * (P5 + P5[::-1])
        cw_hist.append(float((12.0 * P4s[0] + P5s[0]) / 13.0))

        alive_h = Kh > K_cut
        alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
        dt = eta_dt / 32.0
        Kh_n = np.zeros(N5, dtype=np.float64)
        Kv_n = np.zeros(n_vert, dtype=np.float64)

        if mode == "living":
            for s in range(N5):
                if not alive_h[s]: continue
                r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
                num, den = 12.0 * P4s[s], 12.0
                if s > 0 and alive_v[s - 1]: num += P5s[s - 1]; den += 1.0
                if s < n_vert and alive_v[s]: num += P5s[s]; den += 1.0
                c_s = num / den; k = float(Kh[s])
                for _ in range(32):
                    k_next = k + dt * (c_s * clr.R_fast("SU(4)", k) - 2.0 * k / r_eff)
                    if k_next <= K_cut: any_clipped = True
                    k = max(0.0, k_next)
                Kh_n[s] = k if k > K_cut else 0.0
            for s in range(n_vert):
                if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut): continue
                r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
                c_v = float(P5s[s]); k = float(Kv[s])
                for _ in range(32):
                    k_next = k + dt * (c_v * clr.R_fast("SU(4)", k) - 2.0 * k / r_v)
                    if k_next <= K_cut: any_clipped = True
                    k = max(0.0, k_next)
                Kv_n[s] = k if k > K_cut else 0.0
        elif mode == "living_tangent_linear":
            assert lin_params is not None
            rho_w_s, keq_w_s, id_err_s = [], [], []
            for s in range(N5):
                if not alive_h[s]: continue
                num, den = 12.0 * P4s[s], 12.0
                if s > 0 and alive_v[s - 1]: num += P5s[s - 1]; den += 1.0
                if s < n_vert and alive_v[s]: num += P5s[s]; den += 1.0
                c_s = num / den
                k0 = float(lin_params["Kh0"][s]); c0 = float(lin_params["ch0"][s]); f0 = float(lin_params["fh0"][s])
                k_pre_s = float(Kh[s]); k = k_pre_s; rho_prod = 1.0
                for _ in range(32):
                    R_k = clr.R_fast("SU(4)", k)
                    F_lin = c0 + f0 * (k - k0)
                    rho_prod *= (1.0 - dt * f0 * R_k)
                    k_next = k + dt * R_k * (c_s - F_lin)
                    if k_next <= K_cut: any_clipped = True
                    k = max(0.0, k_next)
                Kh_n[s] = k if k > K_cut else 0.0
                if s in (0, N5 - 1) and k > K_cut:
                    k_eq_s = k0 + (c_s - c0) / f0
                    pred_post = k_eq_s - (rho_prod / (1.0 - rho_prod)) * (k - k_pre_s)
                    rho_w_s.append(rho_prod); keq_w_s.append(k_eq_s); id_err_s.append(abs(k - pred_post))
            for s in range(n_vert):
                if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut): continue
                c_v = float(P5s[s])
                k0 = float(lin_params["Kv0"][s]); c0 = float(lin_params["cv0"][s]); f0 = float(lin_params["fv0"][s])
                k = float(Kv[s])
                for _ in range(32):
                    k_next = k + dt * clr.R_fast("SU(4)", k) * (c_v - (c0 + f0 * (k - k0)))
                    if k_next <= K_cut: any_clipped = True
                    k = max(0.0, k_next)
                Kv_n[s] = k if k > K_cut else 0.0
            rho_w_hist.append(float(np.mean(rho_w_s)) if rho_w_s else float("nan"))
            keq_w_hist.append(float(np.mean(keq_w_s)) if keq_w_s else float("nan"))
            ep_id_err_hist.append(float(max(id_err_s)) if id_err_s else float("nan"))
        else:
            raise ValueError(mode)

        Kh, Kv = Kh_n, Kv_n
        min_Kh_seen = min(min_Kh_seen, float(np.min(Kh)))
        min_Kv_seen = min(min_Kv_seen, float(np.min(Kv)))
        post_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        ia_hist.append(float(CG_SU4_A4 * np.sum(Kh)))

    alive_all = bool(np.all(Kh > K_cut) and np.all(Kv > K_cut))
    slope_kw = exp100b.ols_slope(post_Kw[-32:])
    slope_ia = exp100b.ols_slope(ia_hist[-32:])
    stationary = bool(alive_all and abs(slope_kw) <= 0.004 and abs(slope_ia) <= 0.12)

    def _win(lo: int, hi: int) -> dict[str, float]:
        return {
            "K_wall_post": float(np.mean(post_Kw[lo:hi])),
            "c_wall": float(np.mean(cw_hist[lo:hi])),
            "K_end_minus_start": float(post_Kw[hi - 1] - pre_Kw[lo]),
            "rho_wall_mean": float(np.mean(rho_w_hist[lo:hi])) if rho_w_hist else float("nan"),
        }

    return {
        "mode": mode, "delta_0": float(delta_0), "h": float(h_val),
        "total_hb": total_hb, "total_meas": total_meas,
        "status": "stationary_alive" if stationary else ("alive_drifting" if alive_all else "collapsed"),
        "min_Kh_seen": float(min_Kh_seen), "min_Kv_seen": float(min_Kv_seen),
        "min_applied_bh": float(min_applied_bh), "any_clipped": any_clipped,
        "min_Kw_above_Kstar": bool(min(post_Kw) > K_STAR_SU4),
        "slope_Kw_last32": float(slope_kw), "slope_ia_last32": float(slope_ia),
        "max_discrete_endpoint_id_err": float(max(ep_id_err_hist)) if ep_id_err_hist else 0.0,
        "windows": {
            "tail32": _win(32, 64),
            "tail24": _win(40, 64),
            "tail16": _win(48, 64),
            "ep25_40": _win(24, 40),
        },
    }


def _run_one_b2_block_105b(clr: exp100b.MultiGroupCLRSolver, block_idx: int) -> dict[str, Any]:
    """One fresh independent paired Philox4x32-10 block across all 3 stress regimes delta_0 in {+0.08, 0, -0.08}."""
    L, N5 = 3, 7
    V = L ** 4
    n_vert = N5 - 1
    rvh = RVH_ISO_A4 * (6.5 ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    shared_cont_key = (0x105B00000000 | (block_idx << 16) | 0x00FF)

    def _F_su4(r_eff: float, k: float) -> float:
        return (2.0 * k) / (r_eff * clr.R_fast("SU(4)", k))

    regimes_out = {}
    for r_i, (rname, delta_0) in enumerate(REGIMES):
        base_key = (0x105B00000000 | (block_idx << 16) | (r_i << 8) | 0x01)
        Kh = np.full(N5, clr.K_r7["SU(4)"], dtype=np.float64)
        Kv = np.full(n_vert, clr.K_r7["SU(4)"], dtype=np.float64)
        U4 = np.zeros(N5 * V * 5 * 32, dtype=np.float64)
        VA = np.zeros(n_vert * V * 32, dtype=np.float64)
        VB = np.zeros(n_vert * V * 32, dtype=np.float64)

        base_kw, base_ia = [], []
        min_bh_base = 1e9
        base_clipped = False
        for ep in range(72):
            bh = np.zeros(N5, dtype=np.float64)
            for s in range(N5):
                if Kh[s] > K_cut:
                    val = Kh[s] + delta_0
                    min_bh_base = min(min_bh_base, val)
                    if val <= 0.0: base_clipped = True
                    bh[s] = max(0.0, val)
            bv = np.array([(rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
            P4, P5, _ = exp104b._c99_step_su4_cbrng(
                L, N5, bh, bv, (28 if ep == 0 else 6), 10, (1 if ep == 0 else 0),
                base_key, ep, (0 if ep == 0 else 2), U4, VA, VB
            )
            P4s = 0.5 * (P4 + P4[::-1]); P5s = 0.5 * (P5 + P5[::-1])
            alive_h = Kh > K_cut
            alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
            dt = eta_dt / 32.0
            Kh_n = np.zeros(N5, dtype=np.float64)
            for s in range(N5):
                if not alive_h[s]: continue
                r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
                num, den = 12.0 * P4s[s], 12.0
                if s > 0 and alive_v[s - 1]: num += P5s[s - 1]; den += 1.0
                if s < n_vert and alive_v[s]: num += P5s[s]; den += 1.0
                c_s = num / den; k = float(Kh[s])
                for _ in range(32):
                    kn = k + dt * (c_s * clr.R_fast("SU(4)", k) - 2.0 * k / r_eff)
                    if kn <= K_cut: base_clipped = True
                    k = max(0.0, kn)
                Kh_n[s] = k if k > K_cut else 0.0
            Kv_n = np.zeros(n_vert, dtype=np.float64)
            for s in range(n_vert):
                if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut): continue
                r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
                c_v = float(P5s[s]); k = float(Kv[s])
                for _ in range(32):
                    kn = k + dt * (c_v * clr.R_fast("SU(4)", k) - 2.0 * k / r_v)
                    if kn <= K_cut: base_clipped = True
                    k = max(0.0, kn)
                Kv_n[s] = k if k > K_cut else 0.0
            Kh, Kv = Kh_n, Kv_n
            base_kw.append(float(0.5 * (Kh[0] + Kh[-1])))
            base_ia.append(float(CG_SU4_A4 * np.sum(Kh)))

        base_alive = bool(np.all(Kh > K_cut) and np.all(Kv > K_cut))
        base_slope_kw = exp100b.ols_slope(base_kw[-16:])
        base_slope_ia = exp100b.ols_slope(base_ia[-16:])
        base_stat = bool(base_alive and abs(base_slope_kw) <= 0.004 and abs(base_slope_ia) <= 0.12)
        Kw_base_tail = float(np.mean(base_kw[-16:]))
        Kw_base_end = float(0.5 * (Kh[0] + Kh[-1]))

        # Gate branch eligibility BEFORE constructing regime-specific tangent jet (no div-by-zero on collapse!)
        if (not base_alive) or Kw_base_end <= K_STAR_SU4:
            regimes_out[rname] = {
                "delta_0": float(delta_0), "base_key": hex(base_key),
                "base_stationary_alive": False, "continuation_available": False,
                "Kw_base_tail16": Kw_base_tail, "Kw_base_end": Kw_base_end,
            }
            continue

        eps_d = 1e-5
        ch0 = np.zeros(N5); fh0 = np.zeros(N5)
        for s in range(N5):
            r_e = 6.0 if (s == 0 or s == N5 - 1) else 7.0
            k = float(Kh[s])
            ch0[s] = _F_su4(r_e, k)
            fh0[s] = (_F_su4(r_e, k + eps_d) - _F_su4(r_e, k - eps_d)) / (2.0 * eps_d)
        cv0 = np.zeros(n_vert); fv0 = np.zeros(n_vert)
        for s in range(n_vert):
            r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
            k = float(Kv[s])
            cv0[s] = _F_su4(r_v, k)
            fv0[s] = (_F_su4(r_v, k + eps_d) - _F_su4(r_v, k - eps_d)) / (2.0 * eps_d)
        lin_params = {"Kh0": Kh.copy(), "ch0": ch0, "fh0": fh0, "Kv0": Kv.copy(), "cv0": cv0, "fv0": fv0}
        local_f_pos = bool(np.all(fh0 > 0.0) and np.all(fv0 > 0.0))

        h_val = 0.075
        arm_defs = [
            ("L0", "living", 0.0), ("Lm", "living", -h_val), ("Lp", "living", +h_val),
            ("T0", "living_tangent_linear", 0.0), ("Tm", "living_tangent_linear", -h_val), ("Tp", "living_tangent_linear", +h_val),
        ]
        arms = {}
        for nm, mode, hv in arm_defs:
            arms[nm] = _run_su4_b2_stress_arm(
                clr, mode, 64, shared_cont_key, 72, delta_0, hv, Kh, Kv, U4, VA, VB,
                lin_params=(lin_params if mode == "living_tangent_linear" else None),
            )
        regimes_out[rname] = {
            "delta_0": float(delta_0), "base_key": hex(base_key), "shared_cont_key": hex(shared_cont_key),
            "base_stationary_alive": base_stat, "base_clipped": base_clipped, "min_bh_base": float(min_bh_base),
            "continuation_available": True, "local_f_all_pos": local_f_pos,
            "Kw_base_tail16": Kw_base_tail, "Kw_base_end": Kw_base_end,
            "Kw_anchor_wall": float(0.5 * (Kh[0] + Kh[-1])),
            "f_anchor_wall": float(0.5 * (fh0[0] + fh0[-1])),
            "all_6_arms_stationary": bool(all(arms[k]["status"] == "stationary_alive" for k in arms)),
            "all_6_arms_no_clip": bool(all(not arms[k]["any_clipped"] for k in arms)),
            "all_6_arms_above_Kstar": bool(all(arms[k]["min_Kw_above_Kstar"] for k in arms)),
            "all_6_arms_sweeps_match": len({(a["total_hb"], a["total_meas"]) for a in arms.values()}) == 1,
            "max_discrete_endpoint_id_err": float(max(arms[k]["max_discrete_endpoint_id_err"] for k in ("T0", "Tm", "Tp"))),
            "arms": arms,
        }

    return {"block_idx": block_idx, "shared_cont_key": hex(shared_cont_key), "regimes": regimes_out}


def _block_regime_metrics(reg_d: dict, win_key: str) -> dict[str, float]:
    """Compute per-block regime observables X = D_L - D_T, Q = X / (dc_m^2 + dc_p^2), R = m_L - m_T."""
    w = {ak: reg_d["arms"][ak]["windows"][win_key] for ak in ("L0", "Lm", "Lp", "T0", "Tm", "Tp")}
    dK_Lm = w["L0"]["K_wall_post"] - w["Lm"]["K_wall_post"]
    dK_Lp = w["Lp"]["K_wall_post"] - w["L0"]["K_wall_post"]
    dc_Lm = w["L0"]["c_wall"] - w["Lm"]["c_wall"]
    dc_Lp = w["Lp"]["c_wall"] - w["L0"]["c_wall"]
    dK_Tm = w["T0"]["K_wall_post"] - w["Tm"]["K_wall_post"]
    dK_Tp = w["Tp"]["K_wall_post"] - w["T0"]["K_wall_post"]
    dc_Tm = w["T0"]["c_wall"] - w["Tm"]["c_wall"]
    dc_Tp = w["Tp"]["c_wall"] - w["T0"]["c_wall"]

    D_L = dK_Lm - dK_Lp
    D_T = dK_Tm - dK_Tp
    X = D_L - D_T
    denom_c2 = dc_Lm ** 2 + dc_Lp ** 2
    Q = X / denom_c2
    m_L = (dK_Lm / dc_Lm) - (dK_Lp / dc_Lp)
    m_T = (dK_Tm / dc_Tm) - (dK_Tp / dc_Tp)
    R = m_L - m_T
    return {
        "K0": w["L0"]["K_wall_post"], "D_L": D_L, "D_T": D_T, "X": X, "Q": Q,
        "m_L": m_L, "m_T": m_T, "R": R,
        "dK_Lm": dK_Lm, "dK_Lp": dK_Lp, "dc_Lm": dc_Lm, "dc_Lp": dc_Lp,
        "dK_Tm": dK_Tm, "dK_Tp": dK_Tp, "dc_Tm": dc_Tm, "dc_Tp": dc_Tp,
        "dEnd_Tm": w["T0"]["K_end_minus_start"] - w["Tm"]["K_end_minus_start"],
        "dEnd_Tp": w["Tp"]["K_end_minus_start"] - w["T0"]["K_end_minus_start"],
        "rho_wall": float(np.mean([w["T0"]["rho_wall_mean"], w["Tm"]["rho_wall_mean"], w["Tp"]["rho_wall_mean"]])),
    }


def _holm_3(pvals: list[float]) -> list[float]:
    order = np.argsort(pvals)
    adj = [0.0] * 3
    run_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (3 - rank) * float(pvals[idx]))
        run_max = max(run_max, val)
        adj[idx] = run_max
    return adj


def _analyze_b2_3regime_window(blocks: list[dict], win_key: str) -> dict[str, Any]:
    n = len(blocks)
    df = n - 1
    per_r: dict[str, list[dict[str, float]]] = {r: [_block_regime_metrics(b["regimes"][r], win_key) for b in blocks] for r, _ in REGIMES}

    # Check all 12 regime-by-arm signed denominators > 0 and SNR >= 5
    denom_snrs = {}
    all_denoms_ok = True
    for r, _ in REGIMES:
        for dk in ("dc_Lm", "dc_Lp", "dc_Tm", "dc_Tp"):
            arr = np.array([m[dk] for m in per_r[r]], dtype=np.float64)
            mu = float(np.mean(arr))
            se = float(np.std(arr, ddof=1) / math.sqrt(n))
            snr = mu / se if se > 0 else float("inf")
            denom_snrs[f"{r}_{dk}"] = {"mean": mu, "se": se, "snr": snr}
            if not (mu > 0.0 and snr >= 5.0):
                all_denoms_ok = False

    # Per-regime summaries (both blockwise means AND ratio-of-means estimands kept distinct!)
    reg_sums = {}
    for r, d0 in REGIMES:
        ms = per_r[r]
        Xs = np.array([m["X"] for m in ms]); Qs = np.array([m["Q"] for m in ms]); Rs = np.array([m["R"] for m in ms])
        mLs = np.array([m["m_L"] for m in ms]); mTs = np.array([m["m_T"] for m in ms])
        # Ratio-of-means estimand for Q and R
        X_bar = float(np.mean(Xs))
        dcLm_b = float(np.mean([m["dc_Lm"] for m in ms])); dcLp_b = float(np.mean([m["dc_Lp"] for m in ms]))
        dKLm_b = float(np.mean([m["dK_Lm"] for m in ms])); dKLp_b = float(np.mean([m["dK_Lp"] for m in ms]))
        dcTm_b = float(np.mean([m["dc_Tm"] for m in ms])); dcTp_b = float(np.mean([m["dc_Tp"] for m in ms]))
        dKTm_b = float(np.mean([m["dK_Tm"] for m in ms])); dKTp_b = float(np.mean([m["dK_Tp"] for m in ms]))
        Q_rom = X_bar / (dcLm_b ** 2 + dcLp_b ** 2)
        mL_rom = dKLm_b / dcLm_b - dKLp_b / dcLp_b
        mT_rom = dKTm_b / dcTm_b - dKTp_b / dcTp_b
        R_rom = mL_rom - mT_rom
        reg_sums[r] = {
            "delta_0": d0,
            "K0_wall_mean": float(np.mean([m["K0"] for m in ms])),
            "D_L_mean": float(np.mean([m["D_L"] for m in ms])),
            "D_T_mean": float(np.mean([m["D_T"] for m in ms])),
            "X_mean": X_bar, "X_se": float(np.std(Xs, ddof=1) / math.sqrt(n)),
            "Q_blockwise_mean": float(np.mean(Qs)), "Q_blockwise_se": float(np.std(Qs, ddof=1) / math.sqrt(n)),
            "Q_ratio_of_means": Q_rom,
            "m_L_blockwise_mean": float(np.mean(mLs)), "m_T_blockwise_mean": float(np.mean(mTs)),
            "R_blockwise_mean": float(np.mean(Rs)), "R_blockwise_se": float(np.std(Rs, ddof=1) / math.sqrt(n)),
            "R_ratio_of_means": R_rom,
        }

    # Exact blockwise adjacent contrasts & intersection-union tests (Sign primary + Student t_7 + Jackknife + Ratio-of-Means)
    def _step_test(arr_hi: np.ndarray, arr_lo: np.ndarray) -> dict[str, Any]:
        diff = arr_hi - arr_lo
        k_pos = int(np.sum(diff > 0.0))  # ties counted conservatively as non-positive!
        p_sign = float(binomtest(k_pos, n, 0.5, alternative="greater").pvalue)
        mu = float(np.mean(diff))
        se = float(np.std(diff, ddof=1) / math.sqrt(n))
        t_st = mu / se if se > 0 else float("inf")
        p_t = float(scipy_t.sf(t_st, df))
        # Delete-one-block jackknife SE of mean contrast
        jk_vals = np.array([float(np.mean(np.delete(diff, i))) for i in range(n)])
        se_jk = float(math.sqrt((n - 1.0) / n * np.sum((jk_vals - np.mean(jk_vals)) ** 2)))
        return {
            "mean": mu, "se": se, "se_jackknife": se_jk,
            "n_blocks_positive": k_pos, "n_blocks": n,
            "p_sign_exact_one_sided": p_sign,
            "t_stat": t_st, "p_t7_one_sided": p_t,
        }

    # Ratio-of-means delete-one-block jackknife for Q and R adjacent contrasts (distinct estimand!)
    def _rom_contrast_jk(kind: str, r_hi: str, r_lo: str) -> dict[str, float]:
        def _eval_idx(idxs: list[int]) -> float:
            vals = {}
            for r in (r_hi, r_lo):
                sub = [per_r[r][i] for i in idxs]
                if kind == "Q":
                    xb = float(np.mean([m["X"] for m in sub]))
                    dcm = float(np.mean([m["dc_Lm"] for m in sub])); dcp = float(np.mean([m["dc_Lp"] for m in sub]))
                    vals[r] = xb / (dcm ** 2 + dcp ** 2)
                else:
                    mL = float(np.mean([m["dK_Lm"] for m in sub])) / float(np.mean([m["dc_Lm"] for m in sub])) - float(np.mean([m["dK_Lp"] for m in sub])) / float(np.mean([m["dc_Lp"] for m in sub]))
                    mT = float(np.mean([m["dK_Tm"] for m in sub])) / float(np.mean([m["dc_Tm"] for m in sub])) - float(np.mean([m["dK_Tp"] for m in sub])) / float(np.mean([m["dc_Tp"] for m in sub]))
                    vals[r] = mL - mT
            return vals[r_hi] - vals[r_lo]
        full_val = _eval_idx(list(range(n)))
        jks = np.array([_eval_idx([j for j in range(n) if j != i]) for i in range(n)])
        se_jk = float(math.sqrt((n - 1.0) / n * np.sum((jks - np.mean(jks)) ** 2)))
        t_jk = full_val / se_jk if se_jk > 0 else float("inf")
        return {"diff_ratio_of_means": full_val, "se_jackknife": se_jk, "t_jk": t_jk, "p_t7_jk_one_sided": float(scipy_t.sf(t_jk, df))}

    hyps = {}
    p_sign_iu_list = []
    p_t7_iu_list = []
    for h_key, m_key in [("H1_raw_curvature_excess_X", "X"), ("H2_normalized_curvature_excess_Q", "Q"), ("H3_compliance_did_R", "R")]:
        a_near = np.array([m[m_key] for m in per_r["near"]], dtype=np.float64)
        a_mid = np.array([m[m_key] for m in per_r["mid"]], dtype=np.float64)
        a_far = np.array([m[m_key] for m in per_r["far"]], dtype=np.float64)
        s_nm = _step_test(a_near, a_mid)
        s_mf = _step_test(a_mid, a_far)
        p_iu_s = max(s_nm["p_sign_exact_one_sided"], s_mf["p_sign_exact_one_sided"])
        p_iu_t = max(s_nm["p_t7_one_sided"], s_mf["p_t7_one_sided"])
        p_sign_iu_list.append(p_iu_s)
        p_t7_iu_list.append(p_iu_t)
        entry = {
            "near_minus_mid": s_nm,
            "mid_minus_far": s_mf,
            "near_minus_far_end_to_end": _step_test(a_near, a_far),
            "p_iu_sign_exact": p_iu_s,
            "p_iu_t7": p_iu_t,
        }
        if m_key in ("Q", "R"):
            entry["ratio_of_means_sensitivity"] = {
                "near_minus_mid": _rom_contrast_jk(m_key, "near", "mid"),
                "mid_minus_far": _rom_contrast_jk(m_key, "mid", "far"),
            }
        hyps[h_key] = entry

    holm_sign = _holm_3(p_sign_iu_list)
    holm_t7 = _holm_3(p_t7_iu_list)
    for idx, h_key in enumerate(["H1_raw_curvature_excess_X", "H2_normalized_curvature_excess_Q", "H3_compliance_did_R"]):
        hyps[h_key]["p_holm_sign_primary"] = holm_sign[idx]
        hyps[h_key]["sig_0p05_holm_sign_primary"] = bool(holm_sign[idx] < 0.05)
        hyps[h_key]["p_holm_t7_companion"] = holm_t7[idx]
        hyps[h_key]["sig_0p05_holm_t7_companion"] = bool(holm_t7[idx] < 0.05)

    return {
        "window": win_key, "n_blocks": n, "df": df,
        "all_12_denominators_valid_snr_ge_5": all_denoms_ok,
        "denominator_snrs_12": denom_snrs,
        "by_regime": reg_sums,
        "hypotheses": hyps,
    }


def run_part_b2_3regime_cliff_scaling(clr: exp100b.MultiGroupCLRSolver) -> dict[str, Any]:
    t0 = time.perf_counter()
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        blocks = list(ex.map(lambda bi: _run_one_b2_block_105b(clr, bi), range(8)))

    all_base_stat = all(b["regimes"][r]["base_stationary_alive"] for b in blocks for r, _ in REGIMES)
    all_arms_stat = all(b["regimes"][r]["all_6_arms_stationary"] for b in blocks for r, _ in REGIMES)
    all_no_clip = all((not b["regimes"][r]["base_clipped"]) and b["regimes"][r]["all_6_arms_no_clip"] for b in blocks for r, _ in REGIMES)
    all_above_kstar = all(b["regimes"][r]["all_6_arms_above_Kstar"] for b in blocks for r, _ in REGIMES)
    all_local_f_pos = all(b["regimes"][r]["local_f_all_pos"] for b in blocks for r, _ in REGIMES)
    all_sw_ok = all(b["regimes"][r]["all_6_arms_sweeps_match"] for b in blocks for r, _ in REGIMES)
    max_id_err = max(b["regimes"][r]["max_discrete_endpoint_id_err"] for b in blocks for r, _ in REGIMES)

    # Check strict baseline proximity ordering Kw(far) > Kw(mid) > Kw(near) > K_*
    kw_base_means = {r: float(np.mean([b["regimes"][r]["Kw_base_tail16"] for b in blocks])) for r, _ in REGIMES}
    proximity_ordered = bool(kw_base_means["far"] > kw_base_means["mid"] > kw_base_means["near"] > K_STAR_SU4)

    prim_t32 = _analyze_b2_3regime_window(blocks, "tail32")
    sens_t24 = _analyze_b2_3regime_window(blocks, "tail24")
    sens_t16 = _analyze_b2_3regime_window(blocks, "tail16")
    sens_2540 = _analyze_b2_3regime_window(blocks, "ep25_40")

    # Save full raw per-block tail32 custody AND recompute all 3 primary contrasts & Holm p-values directly from it (G8!)
    per_block_rows = []
    for b in blocks:
        row = {"block_idx": b["block_idx"], "shared_cont_key": b["shared_cont_key"], "regimes": {}}
        for r, _ in REGIMES:
            m = _block_regime_metrics(b["regimes"][r], "tail32")
            row["regimes"][r] = {
                "Kw_base_tail16": b["regimes"][r]["Kw_base_tail16"],
                "Kw_anchor_wall": b["regimes"][r]["Kw_anchor_wall"],
                "f_anchor_wall": b["regimes"][r]["f_anchor_wall"],
                "max_discrete_endpoint_id_err": b["regimes"][r]["max_discrete_endpoint_id_err"],
                **m,
            }
        per_block_rows.append(row)

    # Canonical recomputation from per_block_rows (G8)
    max_recomp_diff = 0.0
    for h_key, m_key in [("H1_raw_curvature_excess_X", "X"), ("H2_normalized_curvature_excess_Q", "Q"), ("H3_compliance_did_R", "R")]:
        an = np.array([r["regimes"]["near"][m_key] for r in per_block_rows])
        am = np.array([r["regimes"]["mid"][m_key] for r in per_block_rows])
        af = np.array([r["regimes"]["far"][m_key] for r in per_block_rows])
        max_recomp_diff = max(
            max_recomp_diff,
            abs(float(np.mean(an - am)) - prim_t32["hypotheses"][h_key]["near_minus_mid"]["mean"]),
            abs(float(np.mean(am - af)) - prim_t32["hypotheses"][h_key]["mid_minus_far"]["mean"]),
        )

    # Exact scalar CLR theoretical predictions at observed regime wall couplings K0
    eps = 1e-4
    scalar_theory = {}
    for r, _ in REGIMES:
        k0 = prim_t32["by_regime"][r]["K0_wall_mean"]
        F = lambda k: (2.0 * k / 6.0) / float(clr.R_fast("SU(4)", k))
        Fp = (F(k0 + eps) - F(k0 - eps)) / (2 * eps)
        Fpp = (F(k0 + eps) - 2 * F(k0) + F(k0 - eps)) / (eps ** 2)
        scalar_theory[r] = {"K0": k0, "K0_minus_Kstar": k0 - K_STAR_SU4, "M0_theory": 1.0 / Fp, "C0_theory": Fpp / (2.0 * Fp ** 3)}

    h1 = prim_t32["hypotheses"]["H1_raw_curvature_excess_X"]
    h2 = prim_t32["hypotheses"]["H2_normalized_curvature_excess_Q"]
    h3 = prim_t32["hypotheses"]["H3_compliance_did_R"]
    br = prim_t32["by_regime"]
    elapsed = time.perf_counter() - t0
    print(
        f"[B2] done in {elapsed:.1f}s | n=8x3x6 (stat={all_base_stat and all_arms_stat}, no_clip={all_no_clip}, id_err={max_id_err:.2e}) | "
        f"Kw_base=({kw_base_means['far']:.3f}>{kw_base_means['mid']:.3f}>{kw_base_means['near']:.3f}) | "
        f"H1 X=({br['far']['X_mean']:.5f}->{br['mid']['X_mean']:.5f}->{br['near']['X_mean']:.5f}, p_sign={h1['p_holm_sign_primary']:.4f}, p_t7={h1['p_holm_t7_companion']:.2e}) | "
        f"H2 Q=({br['far']['Q_blockwise_mean']:.2f}->{br['mid']['Q_blockwise_mean']:.2f}->{br['near']['Q_blockwise_mean']:.2f}, p_sign={h2['p_holm_sign_primary']:.4f}, p_t7={h2['p_holm_t7_companion']:.2e}) | "
        f"H3 R=({br['far']['R_blockwise_mean']:.4f}->{br['mid']['R_blockwise_mean']:.4f}->{br['near']['R_blockwise_mean']:.4f}, p_sign={h3['p_holm_sign_primary']:.4f}, p_t7={h3['p_holm_t7_companion']:.2e})",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "design": {
            "L": 3, "N5": 7, "xi_geom": 6.5, "h": 0.075,
            "regimes_uniform_horizontal_loading": {r: d0 for r, d0 in REGIMES},
            "n_blocks": 8, "n_base_epochs": 72, "n_cont_epochs": 64,
            "primary_window": "tail32 (epochs 33..64)",
            "sensitivity_windows": ["tail24 (41..64)", "tail16 (49..64)", "ep25_40 (25..40)"],
            "mechanism_label": "Collective constitutive curvature excess under uniform horizontal loading with all-bond tangent ablation retaining state-dependent R(K)",
            "primary_inference": "Exact one-sided paired sign test (ties conservative) with intersection-union p_j = max(p_{near-mid}, p_{mid-far}) and 3-hypothesis Holm-Bonferroni (alpha=0.05); companion Student t_7 and ratio-of-means jackknife reported distinctly.",
        },
        "all_baselines_stationary_alive": all_base_stat,
        "all_144_continuation_arms_stationary_alive": all_arms_stat,
        "all_no_clipping": all_no_clip,
        "all_above_Kstar": all_above_kstar,
        "all_local_f_positive": all_local_f_pos,
        "all_sweeps_exact_match": all_sw_ok,
        "max_discrete_endpoint_id_err": max_id_err,
        "baseline_Kw_tail16_means": kw_base_means,
        "baseline_proximity_strictly_ordered": proximity_ordered,
        "canonical_recomp_max_diff": max_recomp_diff,
        "scalar_clr_theory_at_observed_K0": scalar_theory,
        "primary_8block_tail32": prim_t32,
        "sensitivity_8block_tail24": sens_t24,
        "sensitivity_8block_tail16": sens_t16,
        "sensitivity_8block_ep25_40": sens_2540,
        "per_block_tail32_custody": per_block_rows,
    }


# ==============================================================================
# FIGURE 125 — 4-PANEL PUBLICATION DIAGNOSTIC (CLEAN HEADROOM, SCI P-VALUES)
# ==============================================================================

def make_figure(b1: dict, b2: dict) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.8), dpi=160)

    # Panel A: Complete Native L=4 Multi-Thickness Calibration Spectrum (Cold Flow)
    ax = axes[0, 0]
    anc = b1["native_L4_144row_court_by_sensitivity"]["cold_flow"]["anchors"]
    bars = [
        ("Chiral\nN₆ (new)", anc["A2"][6], "#54A24B"),
        ("Chiral\nN₇ (new)", anc["A2"][7], "#54A24B"),
        ("Chiral\nN₈ (103B)", anc["A2"][8], "#72B7B2"),
        ("SU(4)\nN₈ (103B)", anc["A4"][8], "#4C78A8"),
        ("SU(4)\nN₉ (new)", anc["A4"][9], "#2F5D8A"),
        ("Sp(4)\nN₇ (104B)", anc["Ah"][7], "#E45756"),
        ("Sp(4)\nN₈ (104B)", anc["Ah"][8], "#B24745"),
    ]
    xa = np.arange(len(bars))
    va = [v for _, v, _ in bars]
    ax.bar(xa, va, width=0.60, color=[c for _, _, c in bars])
    for i, v in enumerate(va):
        ax.text(i, v + 1.2, f"{v:.1f}", ha="center", fontsize=8.0, fontweight="bold")
    ax.set_ylim(0, max(va) * 1.24)
    ax.set_xticks(xa); ax.set_xticklabels([l for l, _, _ in bars], fontsize=7.9)
    ax.set_ylabel("Calibrated A_MSbar (L=4 Wilson flow + 1-loop 4D)")
    ax.set_title("B1: Complete 100% Native L=4 Multi-Thickness Anchor Bank (ξ=6)")
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Native L=4 Parity Map (N4=8, Nh=7, t_br=2, PS_chiR)
    ax = axes[0, 1]
    psl = b1["cold_flow_parity_slice_N4_8_Nh_7_t2_chiR"]
    ext = exp101a.PDG2024_EXTERNAL_BUNDLE
    s2_c, s2_t = ext["sin2_thetaW_MSbar_MZ_5f"], ext["sin2_thetaW_tol_theory"]
    a0_c, a0_t = ext["inv_alpha_OS_0"], ext["inv_alpha_0_tol_theory"]
    rect = plt.Rectangle((s2_c - s2_t, a0_c - a0_t), 2 * s2_t, 2 * a0_t, facecolor="#54A24B", alpha=0.30, edgecolor="#2ca02c", lw=1.4, label="PDG 2024 target box")
    ax.add_patch(rect)
    ax.plot(s2_c, a0_c, "*", color="#1b7837", ms=10, zorder=5)
    for r in psl:
        ev = r["pdg_eval"]
        s2v, a0v = ev["sin2_thetaW_5f"], ev["inv_alpha_OS_0"]
        nl, nr = r["NL"], r["NR"]
        is_even = ((nl + nr) == 14)
        col = "#E45756" if is_even else "#4C78A8"
        ax.scatter([s2v], [a0v], c=col, marker=("D" if nl == nr else "o"), s=56, zorder=4)
        dy = -3.4 if is_even else 2.2
        ax.annotate(f"({nl},{nr})", (s2v, a0v), xytext=(0, dy * 3.0), textcoords="offset points", ha="center", fontsize=7.8, fontweight=("bold" if is_even else "normal"), color=col)
    e14 = sorted([r for r in psl if r["NL"] + r["NR"] == 14], key=lambda z: z["pdg_eval"]["sin2_thetaW_5f"])
    ax.plot([r["pdg_eval"]["sin2_thetaW_5f"] for r in e14], [r["pdg_eval"]["inv_alpha_OS_0"] for r in e14], "--", color="#E45756", lw=1.3, label="Native L=4 N_L+N_R=14 parity line")
    ax.set_xlim(0.190, 0.335); ax.set_ylim(114, 156)
    ax.set_xlabel("Weak mixing angle sin²θ_W(M_Z) [5f MSbar]")
    ax.set_ylabel("Inverse EM coupling 1/α_OS(0)")
    ax.set_title("B1: Native L=4 144-Row Court Parity Obstruction (0/144 Triple)")
    ax.legend(fontsize=7.5, loc="upper left", framealpha=0.92)
    ax.grid(True, alpha=0.22)

    # Panel C: 3-Regime Cliff-Proximity Climb of Raw X = D_L - D_T & Normalized Q (H1 & H2)
    ax = axes[1, 0]
    p32 = b2["primary_8block_tail32"]
    br = p32["by_regime"]
    h1 = p32["hypotheses"]["H1_raw_curvature_excess_X"]
    h2 = p32["hypotheses"]["H2_normalized_curvature_excess_Q"]
    xc = np.arange(3)
    rlabs = ["Far\n(δ₀=+0.08)", "Mid\n(δ₀=0.00)", "Near\n(δ₀=−0.08)"]
    x_m = [br[r]["X_mean"] * 1e3 for r, _ in REGIMES]
    x_e = [br[r]["X_se"] * 1e3 for r, _ in REGIMES]
    q_m = [br[r]["Q_blockwise_mean"] for r, _ in REGIMES]
    q_e = [br[r]["Q_blockwise_se"] for r, _ in REGIMES]
    ax2 = ax.twinx()
    l1 = ax.errorbar(xc - 0.08, x_m, yerr=x_e, fmt="o-", color="#4C78A8", lw=2.0, capsize=4, label=f"Raw X=D_L−D_T (×10⁻³, p_t7={h1['p_holm_t7_companion']:.1e})")
    l2 = ax2.errorbar(xc + 0.08, q_m, yerr=q_e, fmt="s--", color="#E45756", lw=2.0, capsize=4, label=f"Normalized Q (p_t7={h2['p_holm_t7_companion']:.1e})")
    ax.set_xticks(xc); ax.set_xticklabels(rlabs, fontsize=8.4)
    ax.set_ylabel("Raw curvature excess X (×10⁻³)", color="#4C78A8")
    ax2.set_ylabel("Normalized curvature excess Q", color="#E45756")
    ax.set_ylim(0, max(x_m) * 1.40)
    ax2.set_ylim(0, max(q_m) * 1.40)
    ax.set_title(f"B2 (H1/H2): Cliff Climb (Sign p_Holm={h1['p_holm_sign_primary']:.4f} / {h2['p_holm_sign_primary']:.4f})")
    lines_c = [l1, l2]
    ax.legend(lines_c, [l.get_label() for l in lines_c], fontsize=7.3, loc="upper left", framealpha=0.92)
    ax.grid(axis="y", alpha=0.22)

    # Panel D: 3-Regime Living Compliance DiD R = m_L - m_T Across All 4 Windows (H3)
    ax = axes[1, 1]
    h3 = p32["hypotheses"]["H3_compliance_did_R"]
    wins = [("Primary tail32", b2["primary_8block_tail32"], "#4C78A8"),
            ("Sens. tail24", b2["sensitivity_8block_tail24"], "#54A24B"),
            ("Sens. tail16", b2["sensitivity_8block_tail16"], "#F58518"),
            ("103B ep25–40", b2["sensitivity_8block_ep25_40"], "#B279A2")]
    w = 0.18
    for wi, (wlbl, wd, col) in enumerate(wins):
        vals = [wd["by_regime"][r]["R_blockwise_mean"] for r, _ in REGIMES]
        errs = [wd["by_regime"][r]["R_blockwise_se"] for r, _ in REGIMES]
        ax.bar(xc + (wi - 1.5) * w, vals, w, yerr=errs, capsize=3, color=col, label=wlbl)
    ax.set_ylim(0, max(br[r]["R_blockwise_mean"] + br[r]["R_blockwise_se"] for r, _ in REGIMES) * 1.38)
    ax.set_xticks(xc); ax.set_xticklabels(rlabs, fontsize=8.4)
    ax.set_ylabel("Compliance DiD R = m_L − m_T")
    ax.set_title(f"B2 (H3): Compliance DiD Cliff Climb (Sign p_Holm={h3['p_holm_sign_primary']:.4f}, t₇={h3['p_holm_t7_companion']:.1e})")
    ax.legend(fontsize=7.4, loc="upper left", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


# ==============================================================================
# MAIN DRIVER & 8 PREREGISTERED AUDIT GATES (ASTRA CO-DESIGN G1-G8)
# ==============================================================================

def main() -> None:
    t0 = time.perf_counter()
    git_head, git_dirty = git_info()
    print(f"=== EXP-LP-105B: Native L=4 Multi-Thickness Court & 3-Regime Cliff-Proximity Scaling (threads={MAX_WORKERS}) ===", flush=True)

    b0 = run_part_b0_self_tests()
    if "--b0-only" in sys.argv:
        print(f"B0_ONLY_SUMMARY: G1={b0['G1_pass']}")
        assert b0["G1_pass"]
        return

    d103a = json.loads(LOCKED_103A.read_text())
    d103b = json.loads(LOCKED_103B.read_text())
    d104a = json.loads(LOCKED_104A.read_text())
    d104b = json.loads(LOCKED_104B.read_text())
    clr = exp100b.MultiGroupCLRSolver(exp075)

    b1 = run_part_b1_native_L4_and_144_court(clr, d103a, d103b, d104a, d104b)
    b2 = run_part_b2_3regime_cliff_scaling(clr)
    make_figure(b1, b2)

    r_l4 = b1["new_L4_12_runs"]
    liv_tags = [k for k, v in r_l4.items() if v["mode"] == "living"]
    frz_prof_tags = [k for k, v in r_l4.items() if v["mode"] == "frozen_profile"]
    p32 = b2["primary_8block_tail32"]
    hy = p32["hypotheses"]

    gates = {
        "G1_predecessor_digests_gauge_polar_flow_and_philox_domains": bool(b0["G1_pass"]),
        "G2_locked_ladders_monotone_and_all_12_new_L4_runs_strictly_interior": bool(
            b1["locked_ladders_monotone"]["su2"]
            and b1["locked_ladders_monotone"]["su4"]
            and all(
                r["nonpert_calibration"]["from_P0"]["strictly_interior"]
                and r["nonpert_calibration"]["from_P0_flow"]["strictly_interior"]
                and r["zeromode"]["branch_failures"] == 0
                for r in r_l4.values()
            )
        ),
        "G3_all_12_new_L4_runs_living_stationary_and_frozen_profiles_exact": bool(
            len(r_l4) == 12
            and all(r_l4[k]["stationarity_status"] == "stationary_alive" and r_l4[k]["all_h_and_v_bonds_alive"] for k in liv_tags)
            and all(r_l4[k]["profile_match_to_liv_cold_max_err"] < 1e-14 for k in frz_prof_tags)
        ),
        "G4_complete_144row_L4_court_zero_leakage_and_4_sensitivities": bool(
            b1["L4_clean_court_zero_leakage"]["byte_identical"]
            and all(v["n_rows"] == 144 and v["n_unique_valid"] == 108 for v in b1["native_L4_144row_court_by_sensitivity"].values())
            and all(v["converged"] for v in b1["L4_continuous_electroweak_inversion_diagnostic"].values())
        ),
        "G5_b2_8blocks_3regimes_6arms_philox_and_matched_sweeps": bool(
            p32["n_blocks"] == 8
            and b2["all_sweeps_exact_match"]
            and b2["all_local_f_positive"]
        ),
        "G6_b2_all_baselines_and_144_continuations_stationary_unclipped_above_Kstar": bool(
            b2["all_baselines_stationary_alive"]
            and b2["all_144_continuation_arms_stationary_alive"]
            and b2["all_no_clipping"]
            and b2["all_above_Kstar"]
            and b2["baseline_proximity_strictly_ordered"]
        ),
        "G7_b2_all_12_denominators_snr_ge_5_and_endpoint_id_err_lt_1e11": bool(
            p32["all_12_denominators_valid_snr_ge_5"]
            and b2["max_discrete_endpoint_id_err"] < 1e-11
        ),
        "G8_b2_canonical_recomputation_and_all_3_iu_holm_finite": bool(
            b2["canonical_recomp_max_diff"] < 1e-13
            and len(b2["per_block_tail32_custody"]) == 8
            and all(
                math.isfinite(hy[k]["p_holm_sign_primary"]) and math.isfinite(hy[k]["p_holm_t7_companion"])
                for k in ("H1_raw_curvature_excess_X", "H2_normalized_curvature_excess_Q", "H3_compliance_did_R")
            )
        ),
    }
    all_passed = all(gates.values())
    elapsed = time.perf_counter() - t0

    payload = {
        "experiment": "EXP-LP-105B",
        "title": "Complete Native L=4 Multi-Thickness Direct Pati-Salam Court (144 Rows) & Preregistered 3-Regime Living Cliff-Proximity Philox4x32-10 Scaling Confirmation",
        "lean_module": str(MOD105_LEAN.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(MOD105_LEAN),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(SCRIPT_PATH),
        "git_head": git_head,
        "git_worktree_dirty": git_dirty,
        "elapsed_s": elapsed,
        "locked_input_sha256s": {
            "exp_lp071d_results.json": sha256_file(LOCKED_071D),
            "exp_lp103a_results.json": sha256_file(LOCKED_103A),
            "exp_lp103b_results.json": sha256_file(LOCKED_103B),
            "exp_lp104a_results.json": sha256_file(LOCKED_104A),
            "exp_lp104b_results.json": sha256_file(LOCKED_104B),
            "exp_lp105a_results.json": sha256_file(LOCKED_105A),
        },
        "verdicts": {
            "audit_integrity": "AUDIT_PASS" if all_passed else "AUDIT_FAIL",
            "physics_outcomes": {
                "B1_L4_144row_triple_passes_all4_sensitivities": {
                    k: int(v["pass_hist_labeled"]["3"]) for k, v in b1["native_L4_144row_court_by_sensitivity"].items()
                },
                "B1_L4_parity_obstruction_confirmed": bool(
                    all(int(v["pass_hist_labeled"]["3"]) == 0 for v in b1["native_L4_144row_court_by_sensitivity"].values())
                ),
                "B2_H1_raw_excess_sig_holm_sign_primary": hy["H1_raw_curvature_excess_X"]["sig_0p05_holm_sign_primary"],
                "B2_H2_norm_excess_sig_holm_sign_primary": hy["H2_normalized_curvature_excess_Q"]["sig_0p05_holm_sign_primary"],
                "B2_H3_compli_did_sig_holm_sign_primary": hy["H3_compliance_did_R"]["sig_0p05_holm_sign_primary"],
                "B2_H1_raw_excess_sig_holm_t7": hy["H1_raw_curvature_excess_X"]["sig_0p05_holm_t7_companion"],
                "B2_H2_norm_excess_sig_holm_t7": hy["H2_normalized_curvature_excess_Q"]["sig_0p05_holm_t7_companion"],
                "B2_H3_compli_did_sig_holm_t7": hy["H3_compliance_did_R"]["sig_0p05_holm_t7_companion"],
            },
        },
        "gates": gates,
        "all_gates_passed": all_passed,
        "parts": {
            "b0_predecessor_integrity_and_kernel_checks": b0,
            "b1_native_L4_new_slabs_and_144row_court": b1,
            "b2_3regime_living_cliff_proximity_philox_scaling": b2,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    json_sha = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{json_sha}  {OUT_JSON.name}\n")

    print(f"=== EXP-LP-105B DONE in {elapsed:.1f}s | all_gates_passed={all_passed} ({sum(gates.values())}/{len(gates)}) | dirty={git_dirty} ===", flush=True)
    for k, v in gates.items():
        print(f"  {k}: {v}")
    assert all_passed, f"EXP-LP-105B gates failed: {[k for k, v in gates.items() if not v]}"


if __name__ == "__main__":
    main()
