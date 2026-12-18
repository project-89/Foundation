"""Off-panel unit, mathematical, tangent-derivative, bridge-parity, degenerate-guard,
eligibility, isolation, and manifest-completeness test suite for docs/audits/directional-shell.

Uses ONLY synthetic checks and archived `docs/audits/water-response/inputs.json.gz`
off-panel geometries. Never executes production seeds or touches the fresh evaluation panel.
"""
import ast
import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np

from bend_model import properties
from check_directional import SHARED_GATE_KEYS as CHECK_GATE_KEYS, _indep_eligibility
from check_elastic_results import measured
from directional_calibrate import (
    WATER_INPUTS,
    WATER_PIN,
    build_directional_lib,
    calibrate_iso_amp,
    directional_counts,
    eval_directional_shell,
)
from directional_grade import (
    SHARED_GATE_KEYS as GRADE_GATE_KEYS,
    _agg_lattice_diag,
    _hb_diagnostics,
    _np_diagnostics,
    check_case,
    recognition_eligibility,
)
from directional_panel import PRIOR_SEED_BASES, SEED_BASE, SHUFFLE_SEED, generated_seeds
from directional_study import lock
from directional_verify import HB_R, shape_metrics, verify_trial
from directional_worker import ARMS, ISO_AMP_SCALE, PRIMARY_ARM, predict
from fit_angles import angles
from fit_model import SLOTS
from funnel_model import initialize
from test_capacity_model import scipy_opt_k
from tip_archive import HERE, ROOT, checked
from tip_coarse import pose


def _quintic(u):
    u = np.clip(np.asarray(u, float), 0.0, 1.0)
    return u ** 3 * (10.0 + u * (-15.0 + 6.0 * u))


def _fall(d, lo=5.5, hi=10.5):
    u = np.clip((hi - d) / (hi - lo), 0.0, 1.0)
    return _quintic(u)


def _load_off_panel_case(target_len=36):
    raw = checked(WATER_INPUTS)
    pkt = json.loads(gzip.decompress(raw))
    springs = np.array(pkt["springs"], float)
    item = next(it for it in pkt["items"] if len(it["sequence"]) == target_len)
    return item, springs


def test_angular_means_and_burial_identities():
    t = np.linspace(-1.0, 1.0, 200001)
    w_fwd = np.where(t > 0.0, _quintic(t), 0.0)
    w_cone = ((1.0 + t) / 2.0) ** 2
    w_hemi = _quintic((1.0 + t) / 2.0)
    m_fwd = 0.5 * float(np.trapezoid(w_fwd, t))
    m_cone = 0.5 * float(np.trapezoid(w_cone, t))
    m_hemi = 0.5 * float(np.trapezoid(w_hemi, t))
    assert abs(m_fwd - 0.25) < 1e-10, m_fwd
    assert abs(m_cone - 1.0 / 3.0) < 1e-10, m_cone
    assert abs(m_hemi - 0.5) < 1e-10, m_hemi

    # Exact weighted-moment invariance & front-sparse reduction & 3-phase Jensen concavity
    for s_iso in (0.0, 0.5, 2.4, 8.0, 25.0):
        s_fwd = s_iso / 4.0
        assert abs(s_fwd / (1.5 + s_fwd) - s_iso / (6.0 + s_iso)) < 1e-15
        if s_iso > 0.0:
            assert (0.8 * s_fwd) / (1.5 + 0.8 * s_fwd) < s_iso / (6.0 + s_iso)
    s1, s2, s3 = 0.2, 1.5, 4.8
    m = (s1 + s2 + s3) / 3.0
    avg_b = (s1 / (1.5 + s1) + s2 / (1.5 + s2) + s3 / (1.5 + s3)) / 3.0
    assert avg_b < m / (1.5 + m)


def test_directional_shell_cpp_vs_pure_python():
    """Independently reconstruct all 5 directional shells (including 3-phase TIP) in Python."""
    item, springs = _load_off_panel_case(46)
    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    with TemporaryDirectory() as td:
        lib = build_directional_lib(Path(td))
        t = initialize(lib, aa, data, springs, item["bb"])
        xyz = np.ascontiguousarray(pose(aa, t))
        sh = eval_directional_shell(lib, aa, data, xyz, need_edges=True)

        # Verify parity vs backbone_shell
        b_bb = np.empty(3 * n)
        s_bb = np.empty(3 * n)
        ru_bb = np.empty(3 * n)
        rs_bb = np.empty(3 * n)
        off_bb = np.empty(3)
        nh_arr = np.empty(1, np.int32)
        assert lib.backbone_nh(n, aa.ctypes.data, data.ctypes.data, nh_arr.ctypes.data) == 0
        hb_c_bb = np.empty(int(nh_arr[0]))
        assert lib.backbone_shell(
            n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
            b_bb.ctypes.data, s_bb.ctypes.data, ru_bb.ctypes.data, rs_bb.ctypes.data,
            off_bb.ctypes.data, 0, hb_c_bb.ctypes.data,
        ) == 0
        assert np.max(np.abs(sh["b_iso"] - b_bb)) < 1e-13
        assert np.max(np.abs(sh["s_iso"] - s_bb)) < 1e-13
        assert np.max(np.abs(sh["r_sat"] - rs_bb)) < 1e-13
        assert abs(sh["burial"] - off_bb[0]) < 1e-13
        assert abs(sh["shielded"] - off_bb[1]) < 1e-13
        assert abs(sh["hb_eq"] - off_bb[2]) < 1e-13
        assert np.max(np.abs(sh["hb_c"] - hb_c_bb)) < 1e-13
        assert np.all(sh["hb_c"] >= 0.0) and np.all(sh["np_c"] >= 0.0), "negative alignment roundoff"
        assert abs((sh["np_cap_avg"] + sh["np_pair_eq"]) - sh["shielded"]) < 1e-13

        # Independent pure-Python reconstruction of b_fwd, b_cone, b_hemi, b_rev across 3 TIP phases
        # Slots: 4=HYD (anchor 0=N), 3=OXY (anchor 2=C), 5=SC (anchor 1=CA), 7=TIP (anchor 6=CB)
        frames_p = {}
        for ph in (2, 6, 10):
            frames_p[ph] = np.ascontiguousarray(pose(aa, dict(t, phase=[ph] * len(t["phase"]))))
        max_dir_err = 0.0
        for res_i, slot, *_ in t["sites"]:
            res_i, slot = int(res_i), int(slot)
            g = 3 * res_i + SLOTS.index(min(slot, 5))
            geom_slot = 7 if (slot == 5 and int(aa[res_i]) in (18, 19)) else slot
            anchor = 0 if geom_slot == 4 else (2 if geom_slot == 3 else (1 if geom_slot == 5 else 6))
            phases = (2, 6, 10) if geom_slot == 7 else (2,)
            acc_vals = np.zeros(5)
            for ph in phases:
                fr = frames_p[ph]
                pt = fr[res_i, geom_slot]
                ray = pt - fr[res_i, anchor]
                u = ray / np.linalg.norm(ray)
                s_i = s_f = s_c = s_h = s_r = 0.0
                for j in range(n):
                    if abs(j - res_i) < 3:
                        continue
                    dv = fr[j, 1] - pt
                    d = float(np.linalg.norm(dv))
                    if d >= 10.5:
                        continue
                    w = float(_fall(d))
                    ct = float(np.clip(np.dot(dv, u) / d, -1.0, 1.0))
                    s_i += w
                    if ct > 0.0:
                        s_f += w * float(_quintic(ct))
                    if ct < 0.0:
                        s_r += w * float(_quintic(-ct))
                    s_c += w * (0.5 * (1.0 + ct)) ** 2
                    s_h += w * float(_quintic(0.5 * (1.0 + ct)))
                acc_vals += np.array([
                    s_i / (6.0 + s_i), s_f / (1.5 + s_f), s_c / (2.0 + s_c),
                    s_h / (3.0 + s_h), s_r / (1.5 + s_r),
                ]) / len(phases)
            cpp_vals = np.array([
                sh["b_iso"][g], sh["b_fwd"][g], sh["b_cone"][g], sh["b_hemi"][g], sh["b_rev"][g]
            ])
            max_dir_err = max(max_dir_err, float(np.max(np.abs(acc_vals - cpp_vals))))
        assert max_dir_err < 1e-12, f"pure-Python directional shell mismatch {max_dir_err}"


def test_degenerate_vector_rejection():
    item, springs = _load_off_panel_case(36)
    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    with TemporaryDirectory() as td:
        lib = build_directional_lib(Path(td))
        t = initialize(lib, aa, data, springs, item["bb"])
        xyz = np.ascontiguousarray(pose(aa, t))
        shells = np.empty((3 * n, 8), float)
        offsets = np.empty(5, float)

        # Case 1: non-local CA coincides with residue 0 OXY (d = 0)
        xyz_bad1 = xyz.copy()
        xyz_bad1[5, 1] = xyz_bad1[0, 3]
        code1 = lib.directional_shell(
            n, aa.ctypes.data, data.ctypes.data, xyz_bad1.ctypes.data,
            shells.ctypes.data, offsets.ctypes.data, 0, 0, 0, 0, 0,
        )
        assert code1 == 702, f"expected 702 for coincident CA, got {code1}"

        # Case 2: zero-length anchor ray (OXY == C on residue 0)
        xyz_bad2 = xyz.copy()
        xyz_bad2[0, 3] = xyz_bad2[0, 2]
        code2 = lib.directional_shell(
            n, aa.ctypes.data, data.ctypes.data, xyz_bad2.ctypes.data,
            shells.ctypes.data, offsets.ctypes.data, 0, 0, 0, 0, 0,
        )
        assert code2 == 702, f"expected 702 for zero-length ray, got {code2}"


def test_historical_bridge_arm12_matches_backbone_arm14():
    """Verify Arm 12 sweep-32 checkpoint matches backbone_model.cpp Arm 14 to < 1e-12 across all 3 starts."""
    item, springs = _load_off_panel_case(36)
    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    with TemporaryDirectory() as td:
        lib = build_directional_lib(Path(td))
        t = initialize(lib, aa, data, springs, item["bb"])
        xyz = np.ascontiguousarray(pose(aa, t))
        theta = angles(t["bb"])
        sh = eval_directional_shell(lib, aa, data, xyz, need_edges=False)
        nh, n_np = directional_counts(lib, aa, data)

        # Also query r_unb for backbone_run
        b_bb = np.empty(3 * n)
        s_bb = np.empty(3 * n)
        ru_bb = np.empty(3 * n)
        rs_bb = np.empty(3 * n)
        off_bb = np.empty(3)
        assert lib.backbone_shell(
            n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
            b_bb.ctypes.data, s_bb.ctypes.data, ru_bb.ctypes.data, rs_bb.ctypes.data,
            off_bb.ctypes.data, 0, 0,
        ) == 0

        for start in range(3):
            # Backbone Arm 14: motion=3 (block), coord=2 (SAT), site_law=1 (CLR), site_init=1, site_live=1, hb_mode=3 (LIVE)
            bb_vals = np.empty(8)
            bb_state = np.empty(n, np.int32)
            bb_coord = np.zeros((n, 10, 3))
            bb_names = np.zeros((n, 10), dtype="S5")
            bb_field = np.zeros((3 * n, 4))
            bb_out = np.empty((n, 4, 3))
            bb_ang = np.empty_like(theta)
            bb_hits = np.zeros((3 * n, 3 * n))
            bb_ihits = np.zeros((3 * n, 3 * n))
            bb_trace = np.empty(97)
            bb_steps = np.zeros((4, 3))
            bb_ledger = np.zeros((4, 20 + 12 * n))
            bb_hist = np.zeros((4, 2, 3 + 15 * n))
            bb_hbm = np.empty((nh, 2), np.int32)
            bb_hbt = np.empty((nh, 7))
            code_bb = lib.backbone_run(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b_bb.ctypes.data, ru_bb.ctypes.data, rs_bb.ctypes.data,
                springs.ctypes.data, theta.ctypes.data,
                start, 3, 3, 2, 1, 1, 1, 3, 0.41138713015862033,
                bb_vals.ctypes.data, bb_state.ctypes.data, bb_coord.ctypes.data, bb_names.ctypes.data,
                bb_field.ctypes.data, bb_out.ctypes.data, bb_ang.ctypes.data, bb_hits.ctypes.data,
                bb_trace.ctypes.data, bb_steps.ctypes.data, bb_ledger.ctypes.data, bb_hist.ctypes.data,
                bb_ihits.ctypes.data, bb_hbm.ctypes.data, bb_hbt.ctypes.data,
            )
            assert code_bb == 0, f"backbone_run {code_bb}"

            # Directional Arm 12: motion=3, shell=0 (ISO), site_law=1 (SAT_CLR), hb=3 (LIVE), np=0 (EQ), scale=1.0
            d_vals = np.empty(9)
            d_state = np.empty(n, np.int32)
            d_field = np.zeros((3 * n, 3))
            d_bb = np.empty((n, 4, 3))
            d_sh = np.zeros((3 * n, 6))
            m_vals = np.empty(9)
            m_state = np.empty(n, np.int32)
            m_field = np.zeros((3 * n, 3))
            m_bb = np.empty((n, 4, 3))
            m_sh = np.zeros((3 * n, 6))
            d_ang = np.empty_like(theta)
            d_hits = np.zeros((3 * n, 3 * n))
            d_ihits = np.zeros((3 * n, 3 * n))
            d_trace = np.empty(193)
            d_steps = np.zeros((8, 3))
            d_ledger = np.zeros((8, 22 + 12 * n))
            d_hist = np.zeros((8, 2, 6 + 15 * n))
            d_hbm = np.empty((nh, 2), np.int32)
            d_hbt = np.empty((nh, 12))
            d_npm = np.empty((n_np, 4), np.int32)
            d_npw = np.empty(n_np)
            d_npt = np.empty((n_np, 12))
            d_diag = np.zeros(3, np.int32)
            code_d = lib.directional_run(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                sh["b_iso"].ctypes.data, sh["r_sat"].ctypes.data,
                springs.ctypes.data, theta.ctypes.data,
                start, 3, 3, 0, 1, 3, 0, 1.0,
                d_vals.ctypes.data, d_state.ctypes.data, d_field.ctypes.data, d_bb.ctypes.data, d_sh.ctypes.data,
                m_vals.ctypes.data, m_state.ctypes.data, m_field.ctypes.data, m_bb.ctypes.data, m_sh.ctypes.data,
                d_ang.ctypes.data, d_hits.ctypes.data, d_ihits.ctypes.data,
                d_trace.ctypes.data, d_steps.ctypes.data, d_ledger.ctypes.data, d_hist.ctypes.data,
                d_hbm.ctypes.data, d_hbt.ctypes.data,
                d_npm.ctypes.data, d_npw.ctypes.data, d_npt.ctypes.data,
                d_diag.ctypes.data,
            )
            assert code_d == 0, f"directional_run {code_d}"
            assert np.array_equal(m_state, bb_state), f"start {start} mid_state mismatch"
            assert np.max(np.abs(m_bb - bb_out)) < 1e-12, f"start {start} mid_bb mismatch"
            assert np.max(np.abs(m_vals[:8] - bb_vals)) < 1e-12, f"start {start} mid_vals mismatch"
            assert m_vals[8] == 0.0
            assert np.max(np.abs(d_trace[:97] - bb_trace)) < 1e-12, f"start {start} trace[:97] mismatch"
            assert np.max(np.abs(d_steps[:4] - bb_steps)) < 1e-12, f"start {start} steps[:4] mismatch"
            assert np.max(np.abs(d_hbt[:, :5] - bb_hbt[:, :5])) < 1e-12, f"start {start} hb c mismatch"
            assert np.max(np.abs(d_hbt[:, 10] - bb_hbt[:, 6])) < 1e-12, f"start {start} hb k_mid mismatch"


def test_multi_step_tangent_derivatives():
    item, springs = _load_off_panel_case(36)
    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    configs = [
        # (shell_mode, site_law, hb_mode, np_mode, polar_scale, mode)
        (1, 0, 3, 2, 1.0, 2),             # Arm 1: block, fwd, polar-only, hb_live, np_live
        (2, 0, 3, 2, ISO_AMP_SCALE, 2),   # Arm 3: block, iso_amp, polar-only, hb_live, np_live
        (1, 0, 1, 0, 1.0, 2),             # block, fwd, hb_eq, np_eq
        (1, 0, 0, 1, 1.0, 3),             # single, fwd, hb_held, np_fixed
        (0, 1, 3, 0, 1.0, 2),             # Arm 12: block, iso, sat_clr, hb_live, np_eq
    ]
    with TemporaryDirectory() as td:
        lib = build_directional_lib(Path(td))
        t = initialize(lib, aa, data, springs, item["bb"])
        xyz = np.ascontiguousarray(pose(aa, t))
        theta = angles(t["bb"])
        sh = eval_directional_shell(lib, aa, data, xyz, need_edges=False)
        for sh_m, s_law, hb_m, np_m, p_sc, mode in configs:
            b_in = sh["b_fwd"] if sh_m == 1 else sh["b_iso"]
            for h_eps in (1e-4, 1e-5, 1e-6):
                sol = np.empty(4 * n)
                drc = np.empty(4 * n)
                cnt = np.empty(1, np.int32)
                code = lib.directional_tangent_probe(
                    n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                    b_in.ctypes.data, sh["r_sat"].ctypes.data,
                    springs.ctypes.data, theta.ctypes.data, 0,
                    sh_m, s_law, hb_m, np_m, float(p_sc), mode, float(h_eps),
                    sol.ctypes.data, drc.ctypes.data, cnt.ctypes.data,
                )
                assert code == 0 and int(cnt[0]) > 0, f"tangent probe failed {code}"
                m = int(cnt[0])
                err = float(np.max(np.abs(sol[:m] - drc[:m])))
                tol = 2e-3 if h_eps == 1e-4 else 5e-5
                assert err < tol, f"tangent err={err} cfg={(sh_m, s_law, hb_m, np_m, mode)} h={h_eps}"


def test_full_12_arm_scipy_verification_and_shared_prefix():
    """Verify all 36 trials in SciPy, shared prefix, midpoint-selected moves_mid, and entry_k diagnostics."""
    item, springs = _load_off_panel_case(36)
    ref = measured("1vii")[1]
    rmsd0, _, rg0, _ = shape_metrics(item["bb"], ref)
    with TemporaryDirectory() as td:
        lib = build_directional_lib(Path(td))
        row = predict(lib, springs, item, ISO_AMP_SCALE)
        t = row["initial"]
        for k in range(3):
            t1 = row["arms"][PRIMARY_ARM][k]["trace"][:3]
            t7 = row["arms"]["block_fwd_hb_fixed_np_live"][k]["trace"][:3]
            t9 = row["arms"]["block_fwd_hb_live_np_fixed"][k]["trace"][:3]
            assert t1 == t7 and t1 == t9, "shared warm prefix Arm 1 == Arm 7 == Arm 9"
        for arm, cfg in ARMS.items():
            for tr in row["arms"][arm]:
                errs, _ = verify_trial(t, tr, cfg, ISO_AMP_SCALE)
                assert max(errs.values()) < 1e-8, f"{arm} verify_trial err {errs}"

        # Exercise check_case end-to-end on the archived 36-residue case
        lbl = dict(
            pid="1vii", band="near", stratum="compact",
            rmsd=rmsd0, rg=rg0, r0=shape_metrics(ref, ref)[2],
            state=row["neutral"]["state"],
        )
        errs_case = {}
        from collections import defaultdict
        errs_case = defaultdict(float)
        graded = check_case(item, lbl, row, ref, springs, lib, ISO_AMP_SCALE, errs_case)
        assert max(errs_case.values()) < 1e-7, errs_case

        # Regression for R1 P1 #1: moves_mid MUST match mid_starts (not final starts)
        for arm in ARMS:
            g_arm = graded["arms"][arm]
            assert len(g_arm["moves_mid"]) == 4
            mid_pick = row["mid_starts"][arm]
            mid_rmsd_exp = shape_metrics(row["arms"][arm][mid_pick]["mid"]["bb"], ref)[0]
            assert abs(g_arm["moves_mid"][-1]["after"] - mid_rmsd_exp) < 1e-10, (
                f"{arm} moves_mid did not follow mid_starts={mid_pick}"
            )

        # Regression for R1 P1 #2: entry_k excludes non-entrants & computes exact K*(c_entry, 6) for NP_EQ
        hb1 = _hb_diagnostics(t, row["arms"][PRIMARY_ARM][row["starts"][PRIMARY_ARM]], 3)
        np1 = _np_diagnostics(row["arms"][PRIMARY_ARM][row["starts"][PRIMARY_ARM]], 2)
        for diag_obj, diag_key in ((hb1, "hb_diag"), (np1, "np_diag")):
            sub = diag_obj["subcrit_touched"]
            if sub["first_sup_hist"] == {"-1": sub["n"]}:
                assert sub["entry_n"] == 0 and sub["entry_k_sum"] == 0.0
                agg = _agg_lattice_diag([graded["arms"][PRIMARY_ARM]], diag_key)
                assert agg["subcrit_touched"]["mean_entry_k"] is None

        # Verify Arm 8 (NP_EQ) recruited weak states report exact equilibrium entry K*(c_entry, 6) > 0
        a8 = "block_fwd_hb_live_np_eq"
        tr8 = row["arms"][a8][row["starts"][a8]]
        np8 = _np_diagnostics(tr8, 0)
        rw8 = np8["recruited_weak"]
        if rw8["n"] > 0:
            assert rw8["entry_n"] == rw8["n"]
            assert rw8["entry_k_sum"] > 0.0
            # Verify exact K*(c_entry, 6) sum independently from raw np_touched
            arr8 = np.asarray(tr8["np_touched"], float).reshape(-1, 18)
            c_mat8 = arr8[:, 6:15]
            sup8 = (HB_R * c_mat8) > 4.0
            mask_rw = (c_mat8[:, 0] > 0.0) & (~sup8[:, 0]) & sup8[:, 8]
            exp_sum = 0.0
            for idx_u in np.flatnonzero(mask_rw):
                fs = int(np.flatnonzero(sup8[idx_u])[0])
                exp_sum += float(scipy_opt_k(np.array([c_mat8[idx_u, fs]]), np.array([HB_R]))[0])
            assert abs(rw8["entry_k_sum"] - exp_sum) < 1e-12, (rw8["entry_k_sum"], exp_sum)


def test_shared_gate_keys_parity():
    assert GRADE_GATE_KEYS == CHECK_GATE_KEYS
    assert len(GRADE_GATE_KEYS) == 18
    assert "gate_C_native_mid" in GRADE_GATE_KEYS


def test_target_wide_eligibility_and_checker_parity():
    def mk_bal(ok_c, ok_e, ok_p):
        return dict(
            ok=ok_c and ok_e and ok_p,
            strata=dict(compact=dict(ok=ok_c), extended=dict(ok=ok_e)),
            pooled=dict(gates=dict(rg=ok_p, strain=ok_p)),
        )

    assert recognition_eligibility(mk_bal(True, True, True), "compact") is True
    assert recognition_eligibility(mk_bal(True, True, True), "extended") is True
    assert recognition_eligibility(mk_bal(True, False, True), "compact") is False
    assert recognition_eligibility(mk_bal(False, True, True), "extended") is False
    assert recognition_eligibility(mk_bal(True, True, False), "compact") is False
    assert recognition_eligibility(mk_bal(True, True, False), "extended") is False

    # Exercise _indep_eligibility directly on synthetic matched balanced & failing cases
    cal = dict(strain=1.0, clash=1.0, local=1.0, backbone=1.0)
    labels = []
    for k in range(48):
        val = float((k % 12) * 0.1)
        labels.append(dict(strain=val, clash=val, local=val, backbone=val, rg=10.0 + val * 0.01))
    pairs_c = [(i, i + 12) for i in range(12)]
    pairs_e = [(i + 24, i + 36) for i in range(12)]
    bal_ok = dict(
        ok=True,
        strata=dict(compact=dict(ok=True, calipers=cal), extended=dict(ok=True, calipers=cal)),
        pooled=dict(gates=dict(strain=True, clash=True, local=True, backbone=True, rg=True)),
    )
    res_ok = _indep_eligibility(dict(compact=pairs_c, extended=pairs_e), labels, bal_ok)
    assert res_ok == dict(compact=True, extended=True)

    # Break extended balance only (shift far extended clash by +5.0) -> BOTH strata ineligible
    labels_bad = [dict(x) for x in labels]
    for _, j in pairs_e:
        labels_bad[j]["clash"] += 5.0
    bal_bad = dict(
        ok=False,
        strata=dict(compact=dict(ok=True, calipers=cal), extended=dict(ok=False, calipers=cal)),
        pooled=dict(gates=dict(strain=True, clash=False, local=True, backbone=True, rg=True)),
    )
    res_bad = _indep_eligibility(dict(compact=pairs_c, extended=pairs_e), labels_bad, bal_bad)
    assert res_bad == dict(compact=False, extended=False)
    assert recognition_eligibility(bal_bad, "compact") is False
    assert recognition_eligibility(bal_bad, "extended") is False


def test_calibration_seed_disjointness_and_blinding():
    cal = calibrate_iso_amp()
    assert abs(cal["alpha_iso"] - ISO_AMP_SCALE) < 1e-14, cal["alpha_iso"]
    assert cal["source_sha256"] == WATER_PIN

    cur = generated_seeds(SEED_BASE)
    for prior in PRIOR_SEED_BASES:
        assert cur.isdisjoint(generated_seeds(prior))
    assert SHUFFLE_SEED not in (89419999, 89519999)

    # Verify blind worker & calibrate do not directly import label/measured/native modules
    # (note: bend_model transitively imports contact_panel.require without accessing target IDs/labels)
    forbidden = {"contact_panel", "check_elastic_results", "directional_native", "directional_panel"}
    for fname in ("directional_worker.py", "directional_calibrate.py"):
        tree = ast.parse((HERE / fname).read_text())
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        assert imported.isdisjoint(forbidden), f"{fname} imported forbidden {imported & forbidden}"


def test_lock_manifest_transitive_completeness():
    info = lock()
    sources = set(info["sources"])
    roots = [
        "Tools/directional_calibrate.py",
        "Tools/directional_panel.py",
        "Tools/directional_worker.py",
        "Tools/directional_native.py",
        "Tools/directional_verify.py",
        "Tools/directional_grade.py",
        "Tools/check_directional.py",
        "Tools/directional_study.py",
        "Tools/test_directional_model.py",
    ]
    seen = set()
    stack = list(roots)
    while stack:
        rel = stack.pop()
        if rel in seen:
            continue
        seen.add(rel)
        assert rel in sources, f"missing from lock manifest: {rel}"
        tree = ast.parse((ROOT / rel).read_text())
        for node in ast.walk(tree):
            mods = []
            if isinstance(node, ast.Import):
                mods = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                mods = [node.module]
            for mod in mods:
                top = mod.split(".")[0]
                cand = HERE / f"{top}.py"
                if cand.exists():
                    stack.append(str(cand.relative_to(ROOT)))


def main():
    tests = [
        test_angular_means_and_burial_identities,
        test_directional_shell_cpp_vs_pure_python,
        test_degenerate_vector_rejection,
        test_historical_bridge_arm12_matches_backbone_arm14,
        test_multi_step_tangent_derivatives,
        test_full_12_arm_scipy_verification_and_shared_prefix,
        test_shared_gate_keys_parity,
        test_target_wide_eligibility_and_checker_parity,
        test_calibration_seed_disjointness_and_blinding,
        test_lock_manifest_transitive_completeness,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}", flush=True)
    print(f"ALL {len(tests)}/{len(tests)} OFF-PANEL TESTS PASSED", flush=True)


if __name__ == "__main__":
    main()
