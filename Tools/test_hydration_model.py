"""Off-panel unit, mathematical, kink/tangent-derivative, living-cap invariant,
group-scaling, eligibility, blinding-isolation, and transitive-manifest test suite
for docs/audits/hydration-shell.

Uses ONLY synthetic checks and archived `docs/audits/water-response/inputs.json.gz`
off-panel geometries. Never executes production seeds or touches the fresh evaluation panel.
"""
import ast
import ctypes as ct
import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np

from bend_model import properties
from check_collective_return import read as read_archive
from check_hydration import SHARED_GATE_KEYS as CHECK_GATE_KEYS, _indep_eligibility
from check_elastic_results import measured
from directional_grade import recognition_eligibility
from fit_angles import angles
from fit_model import SLOTS
from funnel_model import initialize
from hydration_calibrate import (
    WATER_INPUTS,
    WATER_PIN,
    build_hydration_lib,
    calibrate_amplitudes,
    compose_burial,
    eval_hydration_shell,
)
from hydration_grade import SHARED_GATE_KEYS as GRADE_GATE_KEYS, _cell_summary, check_case
from hydration_panel import (
    PRIOR_SEED_BASES,
    PRIOR_SHUFFLE_SEEDS,
    SEED_BASE,
    SHUFFLE_SEED,
    generated_seeds,
    match_and_seal_targets,
)
from hydration_study import lock
from hydration_verify import (
    HB_R,
    _scipy_r0,
    analyze_moves,
    arm_scales,
    eval_np_cap_live_scipy,
    shape_metrics,
    verify_trial,
)
from hydration_worker import (
    ALPHA_ALL,
    ALPHA_BB,
    ARMS,
    PRIMARY_ARM,
    _base_decomp,
    predict,
    run as run_worker,
)
from test_capacity_model import scipy_log_i0, scipy_opt_k, scipy_vmin
from tip_archive import HERE, ROOT, checked, pack, save
from tip_coarse import pose


def _quintic(u):
    u = np.clip(np.asarray(u, float), 0.0, 1.0)
    return u ** 3 * (10.0 + u * (-15.0 + 6.0 * u))


def _fall(d, lo, hi):
    return _quintic((hi - d) / (hi - lo))


def _load_off_panel_case(target_len=36):
    raw = checked(WATER_INPUTS)
    pkt = json.loads(gzip.decompress(raw))
    springs = np.array(pkt["springs"], float)
    item = next(it for it in pkt["items"] if len(it["sequence"]) == target_len)
    return item, springs


def test_radial_switch_and_volume_identities():
    d = np.linspace(0.0, 12.0, 120001)
    w_fs40 = _fall(d, 4.0, 7.0)
    w_iso = _fall(d, 5.5, 10.5)
    assert np.all(w_fs40 >= 0.0) and np.all(w_fs40 <= 1.0)
    assert np.all(w_fs40 <= w_iso + 1e-15), "short window must be pointwise <= long window"
    assert np.all(np.diff(w_fs40) <= 1e-15), "fall must be antitone"

    # Exact 3D spherical weighted-volume moment formula & 4807/14936 ratio
    m_fs = 0.5 * (4.0 + 7.0)
    m_iso = 0.5 * (5.5 + 10.5)
    exact_fs = (m_fs ** 3) / 3.0 + m_fs * ((7.0 - 4.0) ** 2) / 28.0
    exact_iso = (m_iso ** 3) / 3.0 + m_iso * ((10.5 - 5.5) ** 2) / 28.0
    quad_fs = float(np.trapezoid((d ** 2) * w_fs40, d))
    quad_iso = float(np.trapezoid((d ** 2) * w_iso, d))
    assert abs(quad_fs - exact_fs) < 1e-8, (quad_fs, exact_fs)
    assert abs(quad_iso - exact_iso) < 1e-8, (quad_iso, exact_iso)
    assert abs((exact_fs / exact_iso) - (4807.0 / 14936.0)) < 1e-15
    print("PASS test_radial_switch_and_volume_identities")


def test_pure_python_shell_parity():
    item, springs = _load_off_panel_case(56)
    aa = np.array(item["sequence"], np.int32)
    n = len(aa)
    data = properties(aa)
    with TemporaryDirectory() as td:
        lib = build_hydration_lib(Path(td))
        t = initialize(lib, aa, data, springs, item["bb"])
        xyz = np.ascontiguousarray(pose(aa, t), float)
        sh = eval_hydration_shell(lib, aa, data, xyz, need_edges=True)

        frames_p = {ph: np.ascontiguousarray(pose(aa, dict(t, phase=[ph] * len(t["phase"])))) for ph in (2, 6, 10)}
        ca = frames_p[2][:, 1, :]
        idx_all = np.arange(n)
        max_err = 0.0
        for res_i, slot, *_ in t["sites"]:
            res_i, slot = int(res_i), int(slot)
            g = 3 * res_i + SLOTS.index(min(slot, 5))
            geom_slot = 7 if (slot == 5 and int(aa[res_i]) in (18, 19)) else slot
            anchor = 0 if geom_slot == 4 else (2 if geom_slot == 3 else (1 if geom_slot == 5 else 6))
            phases = (2, 6, 10) if geom_slot == 7 else (2,)
            ca_nl = ca[np.abs(idx_all - res_i) >= 3]
            bi = bf = b40 = b35 = br = 0.0
            for ph in phases:
                fr = frames_p[ph]
                pt = fr[res_i, geom_slot]
                ray = pt - fr[res_i, anchor]
                u = ray / np.linalg.norm(ray)
                dv = ca_nl - pt
                d = np.linalg.norm(dv, axis=1)
                ct_v = np.clip((dv @ u) / np.maximum(d, 1e-12), -1.0, 1.0)
                w105 = np.where(d < 10.5, _fall(d, 5.5, 10.5), 0.0)
                w40 = np.where(d < 7.0, _fall(d, 4.0, 7.0), 0.0)
                w35 = np.where(d < 6.5, _fall(d, 3.5, 6.5), 0.0)
                s_i = float(w105.sum())
                s_f = float((w105 * np.where(ct_v > 0.0, _quintic(ct_v), 0.0)).sum())
                s_r = float((w105 * np.where(ct_v < 0.0, _quintic(-ct_v), 0.0)).sum())
                s_40 = float(w40.sum())
                s_35 = float(w35.sum())
                invp = 1.0 / len(phases)
                bi += (s_i / (6.0 + s_i)) * invp
                bf += (s_f / (1.5 + s_f)) * invp
                b40 += (s_40 / (6.0 + s_40)) * invp
                b35 += (s_35 / (6.0 + s_35)) * invp
                br += (s_r / (1.5 + s_r)) * invp
            max_err = max(
                max_err,
                abs(bi - sh["b_iso"][g]),
                abs(bf - sh["b_fwd"][g]),
                abs(b40 - sh["b_fs40"][g]),
                abs(b35 - sh["b_fs35"][g]),
                abs(br - sh["b_rev"][g]),
            )
            assert sh["b_fs40"][g] <= sh["b_iso"][g] + 1e-15
        assert max_err < 1e-12, f"pure python shell mismatch {max_err}"
    print(f"PASS test_pure_python_shell_parity (max_err={max_err:.2e})")


def test_cap_live_identities_kink_and_single_edge_opposition():
    """Verify:
    1) Positive-part rewrite, equilibrium identity, 0 <= L_NP <= L_pair, discrete step6 descent.
    2) Single-edge contact-formation repulsion under cap_eq vs zero opposition under cap_live.
    3) Exact one-sided derivatives at transverse V_e = 0 kink!
    """
    rng = np.random.default_rng(20261219)
    n = 6
    h_cap = np.array([1.2, 1.5, 0.9, 1.6, 1.1, 1.4], float)
    res_a = np.array([0, 0, 1, 2, 2, 2], int)
    res_b = np.array([1, 2, 3, 4, 4, 4], int)
    ph_idx = np.array([-1, -1, -1, 0, 1, 2], int)
    w_full = np.array([5.0, 4.0, 3.5, 6.0, 6.0, 6.0], float)
    w_avg = np.where(ph_idx == -1, w_full, w_full / 3.0)

    for _ in range(25):
        c = rng.uniform(0.0, 0.95, size=len(w_full))
        k = rng.uniform(0.01, 2.5, size=len(w_full))
        k_star = scipy_opt_k(c, np.full(len(w_full), HB_R))
        e_eq, cap_eq, pair_eq, rw_eq = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c, k_star, h_cap)
        e_lv, cap_lv, pair_lv, rw_lv = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c, k, h_cap)
        assert rw_eq < 1e-13 and rw_lv < 1e-13
        l_pair = pair_lv - pair_eq
        l_np = e_lv - e_eq
        assert -1e-12 <= l_np <= l_pair + 1e-12, (l_np, l_pair)
        # Simultaneous step6 Lyapunov descent
        k_next = k + c * _scipy_r0(k) - k / 3.0
        e_next, _, _, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c, k_next, h_cap)
        assert e_next <= e_lv + 1e-12, (e_lv, e_next)
        # Alignment monotonicity (all_nonneg)
        c_up = c + rng.uniform(0.0, 0.05, size=len(w_full))
        e_up, _, _, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c_up, k, h_cap)
        assert e_up <= e_lv + 1e-12

    # Explicit single-edge contact-formation contrast (cap_eq opposes equilibrium, cap_live does NOT!)
    c0 = np.array([0.90, 0.60, 0.0, 0.0, 0.0, 0.0], float)
    c1 = np.array([0.90, 0.85, 0.0, 0.0, 0.0, 0.0], float)  # edge 1 forms contact; edge 0 already loaded!
    k_live = np.array([scipy_opt_k(np.array([0.90]), np.array([6.0]))[0], 0.05, 0.0, 0.0, 0.0, 0.0], float)
    ks0 = scipy_opt_k(c0, np.full(6, HB_R))
    ks1 = scipy_opt_k(c1, np.full(6, HB_R))
    e_eq0, cap_eq0, _, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c0, ks0, h_cap)
    e_eq1, cap_eq1, _, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c1, ks1, h_cap)
    d_eq = e_eq1 - e_eq0
    assert d_eq < -0.05  # equilibrium strongly favors forming contact 1

    # Phase 4 cap_eq energy: pair_live + cap_eq
    _, _, pl0, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c0, k_live, h_cap)
    _, _, pl1, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c1, k_live, h_cap)
    d_cap_eq = (pl1 + cap_eq1) - (pl0 + cap_eq0)
    assert d_cap_eq > 0.0, f"expected cap_eq fake repulsion, got {d_cap_eq}"

    # Phase 5 cap_live energy: strictly <= 0!
    el0, _, _, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c0, k_live, h_cap)
    el1, _, _, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c1, k_live, h_cap)
    d_cap_live = el1 - el0
    assert d_cap_live <= 0.0, f"cap_live violated monotonicity: {d_cap_live}"

    # Exact one-sided derivatives at transverse V_e = 0 kink (Astra §3 formula!)
    # Set edge 1 at exact V_1 = 0 with K_1 = 1.2 -> c_crit = (K_1^2 / 6) / log I0(K_1), while edge 0 loads residue 0!
    k1 = 1.2
    L1 = float(scipy_log_i0(np.array([k1]))[0])
    c_crit = (k1 * k1 / 6.0) / L1
    k_kink = np.array([float(scipy_opt_k(np.array([0.90]), np.array([6.0]))[0]), k1, 0.0, 0.0, 0.0, 0.0], float)
    c_kink = np.array([0.90, c_crit, 0.0, 0.0, 0.0, 0.0], float)
    # Pre-existing loads at V_1 = 0: only edge 0 (residues 0 and 1) is active; residue 2 has z_2 = 0
    v0 = float(scipy_vmin(np.array([0.90]), np.array([6.0]))[0])
    z_a = -0.5 * w_full[0] * v0  # residue 0
    z_b = 0.0                     # residue 2
    exp_deriv_V_pos = -w_full[1] * L1
    exp_deriv_V_neg = -0.5 * w_full[1] * L1 * ((h_cap[0] / (h_cap[0] + z_a)) ** 2 + (h_cap[2] / (h_cap[2] + z_b)) ** 2)

    eps = 1e-7
    e_c0, _, _, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c_kink, k_kink, h_cap)
    c_minus = c_kink.copy(); c_minus[1] -= eps  # V > 0 side
    c_plus = c_kink.copy(); c_plus[1] += eps    # V < 0 side
    e_cm, _, _, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c_minus, k_kink, h_cap)
    e_cp, _, _, _ = eval_np_cap_live_scipy(res_a, res_b, ph_idx, w_full, c_plus, k_kink, h_cap)
    num_V_pos = (e_c0 - e_cm) / eps
    num_V_neg = (e_cp - e_c0) / eps
    assert abs(num_V_pos - exp_deriv_V_pos) < 1e-6, (num_V_pos, exp_deriv_V_pos)
    assert abs(num_V_neg - exp_deriv_V_neg) < 1e-6, (num_V_neg, exp_deriv_V_neg)
    assert abs(exp_deriv_V_pos - exp_deriv_V_neg) > 0.1, "expected genuine slope jump at nonzero load"
    print(f"PASS test_cap_live_identities_kink_and_single_edge_opposition "
          f"(cap_eq dE={d_cap_eq:+.4f} vs cap_live dE={d_cap_live:+.4f}, kink jump={exp_deriv_V_neg - exp_deriv_V_pos:+.4f})")


def test_tangent_probe_group_scales_and_multiscale():
    """Verify same-step decomposed vs direct central differences AND multiscale convergence
    away from switches across Arm 1 (split_fs40+cap_live), Arm 5 (split_iso_amp, bb_scale != sc_scale),
    Arm 6 (iso_amp_fs40), and Arm 8 (cap_eq)."""
    item, springs = _load_off_panel_case(36)
    aa = np.array(item["sequence"], np.int32)
    n = len(aa)
    data = properties(aa)
    with TemporaryDirectory() as td:
        lib = build_hydration_lib(Path(td))
        t = initialize(lib, aa, data, springs, item["bb"])
        xyz = np.ascontiguousarray(pose(aa, t), float)
        theta = np.ascontiguousarray(angles(t["bb"]), float)
        sh0 = eval_hydration_shell(lib, aa, data, xyz)

        for arm in (
            PRIMARY_ARM,
            "split_iso_amp_hb_live_np_live_cap_live",
            "iso_amp_fs40_hb_live_np_live_cap_live",
            "split_fs40_hb_live_np_live_cap_eq",
        ):
            _, bb_sh, sc_sh, sc_code, hb_m, np_m, cap_m = ARMS[arm]
            bb_sc, sc_sc = arm_scales(bb_sh, sc_sh, sc_code, ALPHA_BB, ALPHA_ALL)
            b_init = np.ascontiguousarray(compose_burial(bb_sh, sc_sh, sh0), float)

            # Same-step h = 1e-5 parity check + one-sided probe verification
            max_h = 256
            sol = np.zeros(max_h); dr = np.zeros(max_h); dp = np.zeros(max_h); dm = np.zeros(max_h)
            cr = np.zeros((max_h, 2), np.int32); cnt = np.zeros(1, np.int32)
            code = lib.hydration_tangent_probe(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b_init.ctypes.data, springs.ctypes.data, theta.ctypes.data,
                0, bb_sh, sc_sh, hb_m, np_m, cap_m, float(bb_sc), float(sc_sc),
                2, 1e-5, sol.ctypes.data, dr.ctypes.data, dp.ctypes.data, dm.ctypes.data,
                cr.ctypes.data, cnt.ctypes.data,
            )
            assert code == 0, f"tangent probe failed {arm} code={code}"
            k = int(cnt[0])
            assert k > 0
            # Verify exact identity: central difference == average of forward & backward one-sided diffs
            err_avg_1s = float(np.max(np.abs(0.5 * (dp[:k] + dm[:k]) - dr[:k])))
            assert err_avg_1s < 1e-10, f"one-sided average mismatch {arm}: {err_avg_1s}"
            smooth = (cr[:k, 0] == 0) & (cr[:k, 1] == 0)
            assert np.any(smooth), f"no smooth hinges found for {arm}"
            err_same = float(np.max(np.abs(sol[:k][smooth] - dr[:k][smooth])))
            assert err_same < 1e-5, f"same-step tangent mismatch {arm}: {err_same}"
            assert np.all(np.isfinite(dp[:k])) and np.all(np.isfinite(dm[:k]))
            gap_1e5 = np.abs(dp[:k] - dm[:k])

            # Multiscale convergence check on smooth hinges (h = 1e-4 vs 1e-6)
            dr_hi = np.zeros(max_h); dr_lo = np.zeros(max_h); sol_tmp = np.zeros(max_h)
            dp_lo = np.zeros(max_h); dm_lo = np.zeros(max_h)
            cr_hi = np.zeros((max_h, 2), np.int32); cr_lo = np.zeros((max_h, 2), np.int32)
            for h_val, out_d, out_p, out_m, out_c in (
                (1e-4, dr_hi, 0, 0, cr_hi),
                (1e-6, dr_lo, dp_lo.ctypes.data, dm_lo.ctypes.data, cr_lo),
            ):
                c2 = lib.hydration_tangent_probe(
                    n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                    b_init.ctypes.data, springs.ctypes.data, theta.ctypes.data,
                    0, bb_sh, sc_sh, hb_m, np_m, cap_m, float(bb_sc), float(sc_sc),
                    2, h_val, sol_tmp.ctypes.data, out_d.ctypes.data, out_p, out_m,
                    out_c.ctypes.data, cnt.ctypes.data,
                )
                assert c2 == 0
            smooth_all = smooth & (cr_hi[:k, 0] == 0) & (cr_hi[:k, 1] == 0) & (cr_lo[:k, 0] == 0) & (cr_lo[:k, 1] == 0)
            assert np.any(smooth_all)
            err_ms = float(np.max(np.abs(sol[:k][smooth_all] - dr_lo[:k][smooth_all])))
            gap_1e6 = np.abs(dp_lo[:k][smooth_all] - dm_lo[:k][smooth_all])
            # On smooth hinges, |dp - dm| = h * |E''(0)| shrinks linearly (~10x) from 1e-5 to 1e-6
            assert np.all(gap_1e6 <= 0.15 * gap_1e5[smooth_all] + 1e-5), (
                f"non-O(h) one-sided gap on smooth hinges {arm}: max1e5={gap_1e5[smooth_all].max()}, max1e6={gap_1e6.max()}"
            )
            err_1s_lo = float(np.max(gap_1e6))
            assert err_ms < 5e-4, f"multiscale tangent mismatch {arm}: {err_ms}"
            print(f"  {arm:42s}: k={k}, smooth={int(smooth_all.sum())}, err(1e-5)={err_same:.2e}, err(1e-6)={err_ms:.2e}, 1s(1e-6)={err_1s_lo:.2e}")

        # Explicit off-panel polar B=I switch-crossing check on hydration_tangent_probe
        raw_pool = json.loads(gzip.decompress(checked(WATER_INPUTS)))
        bi_cross_found = 0
        for cand in raw_pool["items"][::6]:
            aa_c = np.array(cand["sequence"], np.int32)
            n_c = len(aa_c)
            d_c = properties(aa_c)
            t_c = initialize(lib, aa_c, d_c, springs, cand["bb"])
            xyz_c = np.ascontiguousarray(pose(aa_c, t_c), float)
            th_c = np.ascontiguousarray(angles(t_c["bb"]), float)
            sh_c = eval_hydration_shell(lib, aa_c, d_c, xyz_c)
            b_c = np.ascontiguousarray(compose_burial(2, 1, sh_c), float)
            sol_c = np.zeros(512); dr_c = np.zeros(512); dp_c = np.zeros(512); dm_c = np.zeros(512)
            cr_c = np.zeros((512, 2), np.int32); cnt_c = np.zeros(1, np.int32)
            rc = lib.hydration_tangent_probe(
                n_c, aa_c.ctypes.data, d_c.ctypes.data, xyz_c.ctypes.data,
                b_c.ctypes.data, springs.ctypes.data, th_c.ctypes.data,
                0, 2, 1, 3, 2, 1, 1.0, 1.0, 2, 5e-2,
                sol_c.ctypes.data, dr_c.ctypes.data, dp_c.ctypes.data, dm_c.ctypes.data,
                cr_c.ctypes.data, cnt_c.ctypes.data,
            )
            assert rc == 0
            kc = int(cnt_c[0])
            mask_bi = cr_c[:kc, 1] > 0
            if np.any(mask_bi):
                bi_cross_found += int(mask_bi.sum())
                assert float(np.max(np.abs(0.5 * (dp_c[:kc][mask_bi] + dm_c[:kc][mask_bi]) - dr_c[:kc][mask_bi]))) < 1e-10
                assert float(np.max(np.abs(dp_c[:kc][mask_bi] - dm_c[:kc][mask_bi]))) > 1e-4
                break
        assert bi_cross_found > 0, "expected at least one off-panel polar B=I switch crossing"
    print(f"PASS test_tangent_probe_group_scales_and_multiscale (polar B=I crossings verified: {bi_cross_found})")


def test_all_12_arms_off_panel_scipy_replay():
    item, springs = _load_off_panel_case(36)
    aa = np.array(item["sequence"], np.int32)
    ref = np.asarray(item["bb"], float)  # arbitrary reference frame for move shape checks
    with TemporaryDirectory() as td:
        lib = build_hydration_lib(Path(td))
        row = predict(lib, springs, item, ALPHA_BB, ALPHA_ALL)
        t = row["initial"]
        max_e = {}
        for arm, cfg in ARMS.items():
            for tr in row["arms"][arm]:
                errs, _ = verify_trial(t, aa, tr, cfg, ALPHA_BB, ALPHA_ALL)
                for k, v in errs.items():
                    max_e[k] = max(max_e.get(k, 0.0), float(v))
            pick = row["starts"][arm]
            mvs = analyze_moves(t, aa, row["arms"][arm][pick], cfg, ref, ALPHA_BB, ALPHA_ALL)
            assert len(mvs) == 8
            # Verify derivs are finite and non-trivial on moved slots
            for m in mvs:
                assert all(np.isfinite(v) for v in m["derivs"].values())
        # Verify Arm 1 diverges from iso & eq controls on off-panel geometry
        bb1 = np.asarray(row["arms"][PRIMARY_ARM][0]["bb"], float)
        bb3 = np.asarray(row["arms"]["uniform_iso_hb_live_np_live_cap_live"][0]["bb"], float)
        bb5 = np.asarray(row["arms"]["split_iso_amp_hb_live_np_live_cap_live"][0]["bb"], float)
        assert float(np.max(np.abs(bb1 - bb3))) > 1e-4, "Arm 1 must differ from uniform_iso"
        assert float(np.max(np.abs(bb1 - bb5))) > 1e-4, "Arm 1 must differ from split_iso_amp"
        # Verify Arm 9 (np_eq) & Arm 11 (hb_eq) have exact zero NP/HB lag
        assert row["arms"]["split_fs40_hb_live_np_eq_cap_eq"][0]["np_lag"] == 0.0
        assert row["arms"]["split_fs40_hb_eq_np_live_cap_live"][0]["hb_lag"] == 0.0
        # Verify fs35 is strictly neutral-only (absent from dynamic checkpoints)
        assert "score_fs35_common" in row["neutral"]
        for arm in ARMS:
            for tr in row["arms"][arm]:
                assert "score_fs35_common" not in tr and "score_fs35_common" not in tr["mid"]
        # Verify exact Phase 4 background energy C_i in neutral score_common
        bd, hb0 = _base_decomp(t)
        assert abs(row["neutral"]["score_common"] - (bd + row["neutral"]["clash"] + hb0 + row["neutral"]["polar_split_fs40"])) < 1e-10
        # Also exercise hydration_grade.check_case + _cell_summary end-to-end on off-panel geometry
        ref_1vii = measured("1vii")[1]
        r0_1vii, _, _, _, _, _ = shape_metrics(item["bb"], ref_1vii)
        lbl = dict(index=0, target="1vii", band="near", stratum="compact", rmsd=r0_1vii)
        _, gcase, gerrs = check_case((0, item, lbl, row, ALPHA_BB, ALPHA_ALL, td))
        assert max(gerrs.values()) < 1e-7, gerrs
        fake_nat = dict(gate_C_native_end=True, gate_C_native_mid=False)
        cell = _cell_summary([gcase, gcase], [[0, 1]], "1vii", "compact", True, fake_nat)
        assert tuple(cell["gates"].keys()) == GRADE_GATE_KEYS
        # Verify mixed-stratum pooled "all" omits signed-R_g Gate B verdicts
        cell_all = _cell_summary([gcase, gcase], [[0, 1]], "pooled", "all", True, fake_nat)
        assert cell_all["gates"]["gate_B_directional"] is None
        assert cell_all["gates"]["gate_B_restoration"] is None
        worst = max(max(max_e.values()), max(gerrs.values()))
        assert worst < 1e-7, f"off-panel SciPy replay error {max_e}"
    print(f"PASS test_all_12_arms_off_panel_scipy_replay (12 arms x 3 starts + check_case + _cell_summary, max_err={worst:.2e})")


def test_panel_adapter_and_blinding_schema():
    """Exercise hydration_panel.match_and_seal_targets on archived directional-shell candidate
    pools (zero fresh seeds!) and verify strict blind packet schema enforcement."""
    ds_dir = ROOT / "docs/audits/directional-shell"
    ds_inputs = read_archive(ds_dir / "inputs.json.gz")
    seq_by_len = {len(it["sequence"]): it["sequence"] for it in ds_inputs["items"]}
    pools = []
    archived_balances = {}
    for pid, n_res in (("1vii", 36), ("1crn", 46), ("1pgb", 56)):
        arc = read_archive(ds_dir / f"{pid}.json.gz")
        archived_balances[pid] = arc["balance"]
        pools.append(dict(
            pid=pid,
            sequence=seq_by_len[n_res],
            r0=arc["r0"],
            gen_stats=arc["gen_stats"],
            rows=arc["rows"],
            coordinates=arc["coordinates"],
        ))
    with TemporaryDirectory() as td:
        out_dir = Path(td) / "sealed"
        in_sha, lab_sha = match_and_seal_targets(
            pools, ds_inputs["springs"], out_dir, seed_base=99900000, shuffle_seed=99909999
        )
        assert len(in_sha) == 64 and len(lab_sha) == 64
        sealed_in = read_archive(out_dir / "inputs.json.gz")
        sealed_lab = read_archive(out_dir / "labels.json.gz")
        # Exact blind schema: NO seed_base, NO shuffle_seed in inputs.json.gz!
        assert set(sealed_in.keys()) == {"springs", "items", "pairs"}
        assert len(sealed_in["items"]) == 144 and len(sealed_in["pairs"]) == 72
        for it in sealed_in["items"]:
            assert set(it.keys()) == {"sequence", "bb"}
        # Seeds live exclusively in labels.json.gz; matching reproduces archived balance identically
        assert sealed_lab["seed_base"] == 99900000 and sealed_lab["shuffle_seed"] == 99909999
        for pid in ("1vii", "1crn", "1pgb"):
            assert (out_dir / f"{pid}.json.gz").exists()
            assert sealed_lab["provenance"][pid]["matching"] == archived_balances[pid]
        # Verify worker rejects tainted blind packet containing shuffle_seed or tainted item
        tainted_path = Path(td) / "tainted_inputs.json.gz"
        save(tainted_path, pack(dict(sealed_in, shuffle_seed=99909999)))
        try:
            run_worker(Path(td) / "scratch", tainted_path, Path(td) / "out_bad")
            raise AssertionError("worker failed to reject tainted blind packet")
        except ValueError as exc:
            assert "blind packet schema" in str(exc)
        try:
            predict(None, np.asarray(sealed_in["springs"], float), dict(sealed_in["items"][0], band="near"))
            raise AssertionError("predict failed to reject tainted blind item")
        except ValueError as exc:
            assert "blind item schema" in str(exc)
    print("PASS test_panel_adapter_and_blinding_schema (archived 3-target adapter exact + schema guard)")


def test_archived_background_score_and_neutral_eligibility():
    """Verify (1) Phase 4 background constant C_i reproduces the archived pair [134, 64]
    ranking sign, and (2) eligible=False forces both neutral Gate A sub-gates and Gate A
    geometry to False even under 100% raw accuracy."""
    ds_dir = ROOT / "docs/audits/directional-shell"
    ds_in = read_archive(ds_dir / "inputs.json.gz")
    ds_lab = read_archive(ds_dir / "labels.json.gz")
    # Load only the two shards containing archived pair indices 64 (shard 0) and 134 (shard 6)
    ds_rows = {}
    for idx_c in (64, 134):
        part = read_archive(ds_dir / f"trajectories-{idx_c % 8}.json.gz")
        ds_rows[idx_c] = part[idx_c // 8]
    with TemporaryDirectory() as td:
        lib = build_hydration_lib(Path(td))
        def _neu_fs40_scores(idx_c):
            it = ds_in["items"][idx_c]
            row = ds_rows[idx_c]
            t = row["initial"]
            aa = np.array(it["sequence"], np.int32)
            sh = eval_hydration_shell(lib, aa, properties(aa), np.ascontiguousarray(pose(aa, t)), need_edges=False)
            site_idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])
            bb_m = (site_idx % 3) != 2
            I0 = np.asarray(row["neutral"]["I"], float)
            b_split = np.where(bb_m, sh["b_fs40"][site_idx], sh["b_fwd"][site_idx])
            p_fs40 = float(1.60 * np.sum(np.maximum(b_split - I0, 0.0)))
            bd, hb0 = _base_decomp(t)
            full_s = bd + float(row["neutral"]["clash"]) + hb0 + p_fs40
            trunc_s = float(t["terms"]["burial"]) + float(t["terms"]["shielded"]) + float(row["neutral"]["clash"]) + hb0 + p_fs40
            return full_s, trunc_s
        f134, t134 = _neu_fs40_scores(134)
        f64, t64 = _neu_fs40_scores(64)
        assert ds_lab["cases"][64]["band"] == "near" and ds_lab["cases"][134]["band"] == "far"
        gap_trunc = t134 - t64
        gap_full = f134 - f64
        assert gap_trunc < -0.25 and gap_full > 0.15, f"expected reversal: trunc={gap_trunc}, full={gap_full}"

    # Verify eligible=False blocks gate_A_neutral_sc, gate_A_neutral_full, and gate_A_geometry
    near_stub = dict(
        neutral=dict(
            clash=0.0, score_common=0.0, score_split_iso_common=1.0, score_iso_common=1.0,
            score_fwd_common=1.0, score_split_iso_amp_common=1.0, score_iso_amp_fs40_common=1.0,
            score_fs40_iso_sc_common=1.0, score_fs35_common=1.0, score_rev_sc_common=1.0,
            polar_split_fs40=0.0, polar_split_iso=1.0, polar_iso=1.0, polar_fwd=1.0,
            polar_fs40_bb=0.0, polar_iso_bb=1.0, polar_fwd_bb=1.0, polar_fs35_bb=0.0,
            polar_fwd_sc=0.0, polar_iso_sc=1.0, polar_rev_sc_only=1.0,
        ),
        arms={},
    )
    far_stub = dict(
        neutral=dict(
            clash=0.0, score_common=5.0, score_split_iso_common=0.5, score_iso_common=0.5,
            score_fwd_common=0.5, score_split_iso_amp_common=0.5, score_iso_amp_fs40_common=0.5,
            score_fs40_iso_sc_common=0.5, score_fs35_common=0.5, score_rev_sc_common=0.5,
            polar_split_fs40=5.0, polar_split_iso=0.5, polar_iso=0.5, polar_fwd=0.5,
            polar_fs40_bb=5.0, polar_iso_bb=0.5, polar_fwd_bb=0.5, polar_fs35_bb=5.0,
            polar_fwd_sc=5.0, polar_iso_sc=0.5, polar_rev_sc_only=0.5,
        ),
        arms={},
    )
    empty_pop = dict(
        n=0, entry_n=0, w_sum=0.0, k0_sum=0.0, k_mid_sum=0.0, k_end_sum=0.0,
        k_star_sum=0.0, entry_k_sum=0.0, dwell_sum=0, lag_sum=0.0,
        vmin_sum=0.0, vcur_sum=0.0, first_pos_hist={}, first_sup_hist={},
    )
    empty_hb = dict(
        n_edges=0, n_touched=0, n_untouched=0, sup0_n=0, sup_mid_n=0, sup_end_n=0,
        ever_sup_from_zero=0, ever_sup_from_weak=0, prop_zero_sup=0, untouched_lag=0.0,
        persistent=empty_pop, lost=empty_pop, recruited_zero=empty_pop, recruited_weak=empty_pop,
        subcrit_touched=empty_pop, shared_donor_edges=0, shared_acc_edges=0, shared_any_edges=0,
        total_hb_reward=0.0, marginal_bb_credit_fs40=0.0, marginal_bb_credit_iso=0.0,
    )
    empty_np = dict(
        n_states=0, n_touched=0, n_untouched=0, sup0_n=0, sup_mid_n=0, sup_end_n=0,
        ever_sup_from_zero=0, ever_sup_from_weak=0, prop_zero_sup=0, untouched_lag=0.0,
        persistent=empty_pop, lost=empty_pop, recruited_zero=empty_pop, recruited_weak=empty_pop,
        subcrit_touched=empty_pop, n_tip_states_touched=0, n_invar_states_touched=0,
        np_cap_live_end=0.0, np_pair_lag_end=0.0, np_lag_end=0.0,
    )
    for arm in ARMS:
        is_p = (arm == PRIMARY_ARM)
        for stub, sc in ((near_stub, 0.0 if is_p else 1.0), (far_stub, 5.0 if is_p else 0.5)):
            stub["arms"][arm] = dict(
                score_common=sc, score_own=sc, score_iso_selected_iso=sc, clash=0.0,
                delta=-0.2 if is_p else 0.0, d_shape=-0.1 if is_p else 0.0,
                d_rg=0.1, d_rerr=-0.1, d_rg_sq=-0.1, d_ds_sq=-0.1,
                all_delta=[-0.2 if is_p else 0.0] * 3, all_d_shape=[-0.1 if is_p else 0.0] * 3,
                all_d_rg=[0.1] * 3, iso_delta=0.0, iso_d_shape=0.0, own_delta=0.0, own_d_shape=0.0,
                mid=dict(score_common=sc, delta=0.0, d_shape=0.0, d_rg=0.0),
                same_start_common_iso=True, same_start_common_own=True,
                hb_lag=0.0, np_lag=0.0, np_pair_lag=0.0, np_cap_live=0.0,
                bb_end_hash="a" if is_p else "x",
                bb_end_hashes=["a", "b", "c"] if is_p else ["x", "y", "z"],
                moves=[], moves_mid=[], hb_diag=empty_hb, np_diag=empty_np,
                diag_counts=dict(degenerate_proposals=0),
            )
    nat_ok = dict(gate_C_native_end=True, gate_C_native_mid=True)
    cell_elig = _cell_summary([near_stub, far_stub], [[0, 1]], "1pgb", "compact", True, nat_ok)
    cell_inelig = _cell_summary([near_stub, far_stub], [[0, 1]], "1pgb", "compact", False, nat_ok)
    assert cell_elig["gates"]["gate_A_neutral_sc"] is True
    assert cell_elig["gates"]["gate_A_neutral_full"] is True
    assert cell_elig["gates"]["gate_A_geometry"] is True
    assert cell_inelig["gates"]["gate_A_neutral_sc"] is False
    assert cell_inelig["gates"]["gate_A_neutral_full"] is False
    assert cell_inelig["gates"]["gate_A_dynamic"] is True
    assert cell_inelig["gates"]["gate_A_geometry"] is False
    assert cell_inelig["gates"]["gate_D_recognition_common"] is False
    assert cell_inelig["gates"]["gate_D_recognition_own"] is False
    print("PASS test_archived_background_score_and_neutral_eligibility")


def test_disjoint_calibration_constants():
    cal = calibrate_amplitudes()
    assert cal["input_sha256"] == WATER_PIN
    assert cal["n_geometries"] == 24
    assert cal["max_b_iso_parity"] < 1e-12
    assert abs(cal["alpha_bb"] - ALPHA_BB) < 1e-14
    assert abs(cal["alpha_all"] - ALPHA_ALL) < 1e-14
    print(f"PASS test_disjoint_calibration_constants (ALPHA_BB={ALPHA_BB:.6f}, ALPHA_ALL={ALPHA_ALL:.6f})")


def test_seeds_gates_and_strict_eligibility():
    cur = generated_seeds(SEED_BASE)
    for prior in PRIOR_SEED_BASES:
        assert cur.isdisjoint(generated_seeds(prior))
    assert SHUFFLE_SEED not in PRIOR_SHUFFLE_SEEDS
    assert GRADE_GATE_KEYS == CHECK_GATE_KEYS and len(GRADE_GATE_KEYS) == 19

    # Target-wide strict eligibility checks (both extended-only failure and pooled-only failure)
    good = dict(
        ok=True,
        strata=dict(compact=dict(ok=True), extended=dict(ok=True)),
        pooled=dict(gates=dict(smd=True, ks=True, sign=True)),
    )
    assert recognition_eligibility(good, "compact") and _indep_eligibility(good)

    ext_fail = dict(
        ok=False,
        strata=dict(compact=dict(ok=True), extended=dict(ok=False)),
        pooled=dict(gates=dict(smd=True, ks=True, sign=True)),
    )
    assert not recognition_eligibility(ext_fail, "compact")
    assert not _indep_eligibility(ext_fail)

    pool_fail = dict(
        ok=True,
        strata=dict(compact=dict(ok=True), extended=dict(ok=True)),
        pooled=dict(gates=dict(smd=True, ks=False, sign=True)),
    )
    assert not recognition_eligibility(pool_fail, "compact")
    assert not _indep_eligibility(pool_fail)
    print("PASS test_seeds_gates_and_strict_eligibility")


def test_blinding_isolation_and_manifest_completeness():
    worker_src = (HERE / "hydration_worker.py").read_text()
    tree = ast.parse(worker_src)
    forbidden = {"labels", "measured", "hydration_panel", "hydration_grade", "hydration_native", "check_hydration"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name not in forbidden, f"forbidden worker import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            assert mod not in forbidden, f"forbidden worker import {mod}"
            for alias in node.names:
                assert alias.name not in forbidden, f"forbidden worker symbol {alias.name}"

    # Verify transitive import completeness of lock()["sources"]
    info = lock()
    hashed = set(info["sources"].keys())
    visited = set()
    queue = [
        HERE / "hydration_study.py",
        HERE / "hydration_worker.py",
        HERE / "hydration_model.cpp",
        HERE / "test_hydration_model.py",
    ]
    while queue:
        p = queue.pop()
        if p in visited or not p.exists():
            continue
        visited.add(p)
        rel = str(p.relative_to(ROOT))
        assert rel in hashed, f"missing transitive file in manifest: {rel}"
        src = p.read_text()
        if p.suffix == ".py":
            t_ast = ast.parse(src)
            for node in ast.walk(t_ast):
                mods = []
                if isinstance(node, ast.Import):
                    mods = [a.name for a in node.names]
                elif isinstance(node, ast.ImportFrom) and node.module:
                    mods = [node.module]
                for m in mods:
                    cand = HERE / f"{m.split('.')[0]}.py"
                    if cand.exists():
                        queue.append(cand)
        elif p.suffix in (".cpp", ".hpp"):
            for line in src.splitlines():
                line = line.strip()
                if line.startswith('#include "'):
                    inc = line.split('"')[1]
                    cand = p.parent / inc
                    if cand.exists():
                        queue.append(cand)
    # Verify check_hydration.py never calls save() (standalone check is read-only / non-clobbering)
    chk_src = (HERE / "check_hydration.py").read_text()
    assert "save(" not in chk_src, "check_hydration.py must not write/clobber verification.json"
    print(f"PASS test_blinding_isolation_and_manifest_completeness ({len(info['sources'])} hashed files, {len(visited)} walked)")


if __name__ == "__main__":
    test_radial_switch_and_volume_identities()
    test_pure_python_shell_parity()
    test_cap_live_identities_kink_and_single_edge_opposition()
    test_tangent_probe_group_scales_and_multiscale()
    test_all_12_arms_off_panel_scipy_replay()
    test_panel_adapter_and_blinding_schema()
    test_archived_background_score_and_neutral_eligibility()
    test_disjoint_calibration_constants()
    test_seeds_gates_and_strict_eligibility()
    test_blinding_isolation_and_manifest_completeness()
    print("ALL HYDRATION-SHELL OFF-PANEL TESTS PASSED!")
