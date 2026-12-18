"""Off-panel verification suite for Tools/backbone_model.cpp, matcher, verifier, and checker.

Tests ONLY measured/off-panel synthetic geometries and read-only archived rows;
never touches the locked production seeds (89510000 / 89519999).
"""
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from backbone_calibrate import build_backbone_lib, eval_backbone_shell
from backbone_grade import _site_role_breakdown, recognition_eligibility
from backbone_match import match_target
from backbone_study import lock as study_lock
from backbone_verify import (
    HB_R,
    HB_WEIGHT,
    R_CAP,
    coord_transforms,
    replay_hb_scipy,
    site_n_local,
    verify_trial,
)
from backbone_worker import ARMS, BLIND_ALPHA_SAT, predict
from bend_model import properties
from capacity_panel import evolve_stratum
from check_backbone import _indep_eligibility, _indep_eval_gates, _indep_neutral, _indep_smd_ks
from check_elastic_results import measured
from fit_angles import angles
from fit_model import SLOTS
from funnel_model import initialize
from return_panel import POOL
from test_capacity_model import WEIGHT, build_capacity_lib, eval_shell, scipy_vmin
from tip_archive import ROOT, checked
from tip_coarse import pose


def _load_seqs_and_springs():
    prior = json.loads(gzip.decompress(checked(POOL)))
    seqs = {len(x["sequence"]): x["sequence"] for x in prior["items"]}
    springs = np.array(prior["springs"], float)
    return seqs, springs


def test_saturation_math():
    s = np.array([0.0, 1.0, 4.0, 6.623475382979799, 10.0, 24.0, 50.0, 200.0])
    for n_loc in (2, 3, 4):
        nl = np.full_like(s, float(n_loc))
        r_unb, r_sat, r_tanh = coord_transforms(nl, s)
        assert np.all(r_sat >= n_loc) and np.all(r_sat < R_CAP)
        assert np.all(r_sat <= r_unb + 1e-15)
        assert np.all(r_tanh >= n_loc) and np.all(r_tanh <= R_CAP)
        assert np.all(r_tanh[s <= 50.0] < R_CAP)
        # Compression identity (n + S) - r_sat = S^2 / (12 - n + S)
        lhs = r_unb - r_sat
        rhs = (s * s) / ((R_CAP - n_loc) + s)
        assert np.max(np.abs(lhs - rhs)) < 1e-12
    # Exact terminal rSat(2, 0) = 2
    _, r_term, _ = coord_transforms(np.array([2.0]), np.array([0.0]))
    assert r_term[0] == 2.0
    # Exact interior thresholds: S_crit = (3 + sqrt(105))/2 and S_fast = 24
    s_crit = (3.0 + np.sqrt(105.0)) / 2.0
    for eps in (-1e-5, 1e-5):
        sv = np.array([s_crit + eps])
        _, rs, _ = coord_transforms(np.array([4.0]), sv)
        prod = (sv / (6.0 + sv)) * rs
        assert (prod[0] > 4.0) == (eps > 0.0)
    for eps in (-1e-5, 1e-5):
        sv = np.array([24.0 + eps])
        _, rs, _ = coord_transforms(np.array([4.0]), sv)
        prod = (sv / (6.0 + sv)) * rs
        assert (prod[0] > 8.0) == (eps > 0.0)
    # Uniform equilibrium floor -3 < V_min(c, r_sat) <= 0
    v = scipy_vmin(np.ones_like(s), coord_transforms(np.full_like(s, 4.0), s)[1])
    assert np.all(v > -3.0) and np.all(v <= 0.0)
    print("[PASS] saturation math, thresholds, and uniform energy floor")


def test_shell_and_solver_parity(lib_bb, lib_cap, seqs, springs):
    aa = np.array(seqs[36], np.int32)
    data = properties(aa)
    ref = measured("1vii")[1]
    # Off-panel test geometry (disjoint pilot seed 7771001)
    cands, _ = evolve_stratum(ref, aa, "near", "extended", 8, 7771001)
    bb_in = cands[0][0]
    t = initialize(lib_bb, aa, data, springs, bb_in)
    xyz = np.ascontiguousarray(pose(aa, t))

    b_c, s_c, r_c, off_c = eval_shell(lib_cap, aa, data, xyz)
    b_b, s_b, ru_b, rs_b, off_b, hb_meta, hb_c = eval_backbone_shell(lib_bb, aa, data, xyz, need_hb=True)

    assert np.max(np.abs(b_b - b_c)) < 1e-14
    assert np.max(np.abs(s_b - s_c)) < 1e-14
    assert np.max(np.abs(ru_b - r_c)) < 1e-14
    assert np.max(np.abs(off_b[:2] - off_c)) < 1e-13
    assert abs(off_b[2] - t["terms"]["hb"]) < 1e-12, f"hb_eq init parity {off_b[2]} vs {t['terms']['hb']}"
    hb_eq_scipy = float(HB_WEIGHT * np.sum(scipy_vmin(hb_c, np.full(len(hb_c), HB_R))))
    assert abs(hb_eq_scipy - off_b[2]) < 1e-12

    # Exact parity of backbone_run (HB_HELD) vs capacity_run on R6_LAG and UNB_CLR
    n = len(aa)
    nh = len(hb_meta)
    theta = angles(t["bb"])
    for cap_law, coord_mode, site_law, init_m in ((0, 0, 0, 0), (3, 1, 1, 1)):
        v_c = np.empty(6); st_c = np.empty(n, np.int32); co_c = np.zeros((n, 10, 3))
        nm_c = np.zeros((n, 10), dtype="S5"); fl_c = np.zeros((3 * n, 3)); bb_c = np.empty((n, 4, 3))
        an_c = np.empty_like(theta); ht_c = np.zeros((3 * n, 3 * n)); ih_c = np.zeros((3 * n, 3 * n))
        tr_c = np.empty(97); sp_c = np.zeros((4, 3)); lg_c = np.zeros((4, 16 + 12 * n))
        hs_c = np.zeros((4, 2, 2 + 12 * n))
        rc = lib_cap.capacity_run(
            n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
            b_c.ctypes.data, r_c.ctypes.data, springs.ctypes.data, theta.ctypes.data,
            0, 3, 4, 1, cap_law, init_m, 0.54,
            v_c.ctypes.data, st_c.ctypes.data, co_c.ctypes.data, nm_c.ctypes.data,
            fl_c.ctypes.data, bb_c.ctypes.data, an_c.ctypes.data, ht_c.ctypes.data,
            tr_c.ctypes.data, sp_c.ctypes.data, lg_c.ctypes.data, hs_c.ctypes.data, ih_c.ctypes.data,
        )
        assert rc == 0

        v_b = np.empty(8); st_b = np.empty(n, np.int32); co_b = np.zeros((n, 10, 3))
        nm_b = np.zeros((n, 10), dtype="S5"); fl_b = np.zeros((3 * n, 4)); bb_b = np.empty((n, 4, 3))
        an_b = np.empty_like(theta); ht_b = np.zeros((3 * n, 3 * n)); ih_b = np.zeros((3 * n, 3 * n))
        tr_b = np.empty(97); sp_b = np.zeros((4, 3)); lg_b = np.zeros((4, 20 + 12 * n))
        hs_b = np.zeros((4, 2, 3 + 15 * n)); hm_b = np.empty((nh, 2), np.int32); htr_b = np.empty((nh, 7))
        rb = lib_bb.backbone_run(
            n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
            b_b.ctypes.data, ru_b.ctypes.data, rs_b.ctypes.data, springs.ctypes.data, theta.ctypes.data,
            0, 3, 4, coord_mode, site_law, init_m, 1, 0, BLIND_ALPHA_SAT,
            v_b.ctypes.data, st_b.ctypes.data, co_b.ctypes.data, nm_b.ctypes.data,
            fl_b.ctypes.data, bb_b.ctypes.data, an_b.ctypes.data, ht_b.ctypes.data,
            tr_b.ctypes.data, sp_b.ctypes.data, lg_b.ctypes.data, hs_b.ctypes.data,
            ih_b.ctypes.data, hm_b.ctypes.data, htr_b.ctypes.data,
        )
        assert rb == 0
        assert np.max(np.abs(v_b[:6] - v_c)) < 1e-12
        assert v_b[6] == 0.0 and v_b[7] == 0.0
        assert np.max(np.abs(tr_b - tr_c)) < 1e-12
        assert np.max(np.abs(bb_b - bb_c)) < 1e-12
        assert np.max(np.abs(fl_b[:, :2] - fl_c[:, :2])) < 1e-12
    print("[PASS] shell + HB init parity and HB_HELD exact parity vs capacity_model.cpp")


def test_multistep_derivatives(lib_bb, seqs, springs):
    aa = np.array(seqs[36], np.int32)
    n = len(aa)
    data = properties(aa)
    ref = measured("1vii")[1]
    cands, _ = evolve_stratum(ref, aa, "near", "extended", 8, 7772001)
    bb_in = cands[0][0]
    t = initialize(lib_bb, aa, data, springs, bb_in)
    xyz = np.ascontiguousarray(pose(aa, t))
    b, _, ru, rs, _, _, hb_c = eval_backbone_shell(lib_bb, aa, data, xyz, need_hb=True)
    theta = angles(t["bb"])
    # Verify test geometry has active HB edges (including nonzero & supercritical)
    assert int(np.sum(hb_c > 0.0)) > 0 and int(np.sum(6.0 * hb_c > 4.0)) > 0

    configs = [
        (2, 1, 1, 0, 3),  # SAT + CLR + HB_HELD + single
        (2, 1, 1, 1, 3),  # SAT + CLR + HB_EQ + single
        (2, 1, 1, 2, 3),  # SAT + CLR + HB_FIXED + single
        (2, 1, 1, 3, 3),  # SAT + CLR + HB_LIVE + single
        (2, 2, 0, 3, 3),  # SAT + SITE_EQ + HB_LIVE + single
        (2, 3, 1, 3, 3),  # SAT + BLIND + HB_LIVE + single
        (1, 1, 1, 3, 3),  # UNB + CLR + HB_LIVE + single
        (2, 1, 1, 3, 2),  # SAT + CLR + HB_LIVE + block
    ]
    for coord_mode, site_law, site_init, hb_mode, mode in configs:
        for h_eps in (1e-4, 1e-5, 1e-6):
            s_sol = np.empty(4 * n)
            s_dir = np.empty(4 * n)
            cnt = np.empty(1, np.int32)
            code = lib_bb.backbone_tangent_probe(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b.ctypes.data, ru.ctypes.data, rs.ctypes.data,
                springs.ctypes.data, theta.ctypes.data,
                0, coord_mode, site_law, site_init, hb_mode, BLIND_ALPHA_SAT,
                mode, float(h_eps), s_sol.ctypes.data, s_dir.ctypes.data, cnt.ctypes.data,
            )
            assert code == 0 and int(cnt[0]) > 0
            m = int(cnt[0])
            diff = np.abs(s_sol[:m] - s_dir[:m])
            scale = np.maximum(1.0, np.abs(s_dir[:m]))
            rel = float(np.max(diff / scale))
            tol = 5e-4 if h_eps == 1e-4 else (5e-5 if h_eps == 1e-5 else 5e-4)
            assert rel < tol, f"tangent mismatch cfg={(coord_mode, site_law, hb_mode, mode)} eps={h_eps}: rel={rel}"
    print("[PASS] multi-step-size (1e-4, 1e-5, 1e-6) tangent derivatives across all 4 HB modes & laws")


def test_all_14_arms_and_scipy_verify(lib_bb, seqs, springs):
    aa = np.array(seqs[36], np.int32)
    data = properties(aa)
    ref = measured("1vii")[1]
    cands, _ = evolve_stratum(ref, aa, "near", "compact", 8, 7773001)
    item = dict(sequence=seqs[36], bb=cands[0][0].tolist())
    row = predict(lib_bb, springs, item, BLIND_ALPHA_SAT)
    t = row["initial"]
    assert set(row["arms"]) == set(ARMS) and len(ARMS) == 14

    # Shared warm prefix across #6, #8, #9
    for k in range(3):
        t6 = row["arms"]["single_hb_live_sat_clr_live_warm"][k]["trace"][:3]
        t8 = row["arms"]["single_hb_fixed_sat_clr_live_warm"][k]["trace"][:3]
        t9 = row["arms"]["single_hb_live_sat_clr_fixed_warm"][k]["trace"][:3]
        assert t6 == t8 and t6 == t9

    # Independent neutral score reconstruction parity & tamper detection
    rebuilt_n = _indep_neutral(row["neutral"], t, len(aa), BLIND_ALPHA_SAT)
    assert max(abs(rebuilt_n[k] - row["neutral"][k]) for k in rebuilt_n) < 1e-12
    bad_n = dict(row["neutral"], score_common=row["neutral"]["score_common"] + 0.01)
    caught_n = False
    try:
        _indep_neutral(bad_n, t, len(aa), BLIND_ALPHA_SAT)
    except ValueError:
        caught_n = True
    assert caught_n, "_indep_neutral failed to catch tampered neutral score"

    max_err = 0.0
    for arm, cfg in ARMS.items():
        _, coord_mode, site_law, _, _, hb_mode = cfg
        for k, tr in enumerate(row["arms"][arm]):
            errs, _ = verify_trial(t, tr, cfg, BLIND_ALPHA_SAT)
            max_err = max(max_err, max(errs.values()))
            # Arm-actual role_veq must sum exactly to tr["v_eq"] across all site laws
            b_end = np.asarray(tr["shell"]["exposure"][-1], float)
            ru_end = np.asarray(tr["r_unb"], float)
            rs_end = np.asarray(tr["r_sat"], float)
            I_end = np.asarray(tr["I"], float)
            role = _site_role_breakdown(aa, t["sites"], coord_mode, site_law, b_end, ru_end, rs_end, I_end, BLIND_ALPHA_SAT)
            assert abs(role["total"] - tr["v_eq"]) < 1e-11, f"role_veq mismatch on {arm}: {role['total']} vs {tr['v_eq']}"
            # Check invariant boxes: K_site in [0, 6] under r_sat, K_hb in (0, 3] under live/fixed
            k_site = np.asarray(tr["K"], float)
            if coord_mode == 2:
                assert np.all(k_site >= 0.0) and np.all(k_site <= 6.0 + 1e-12)
            if hb_mode in (2, 3):
                arr = np.asarray(tr["hb_touched"], float).reshape(-1, 10)
                if len(arr):
                    assert np.all(arr[:, 8] > 0.0) and np.all(arr[:, 8] <= 3.0)
                    assert np.all(arr[:, 9] > 0.0) and np.all(arr[:, 9] <= 3.0)
                assert 0.0 < tr["hb_untouched"]["k_end_untouched"] <= 3.0
    assert max_err < 1e-7, f"verify_trial max_err={max_err}"
    print(f"[PASS] all 14 arms x 3 starts verified independently in SciPy + role_veq + neutral (max_err={max_err:.3e})")


def test_matcher_clears_archived_1pgb():
    pgb_path = ROOT / "docs/audits/fold-capacity/1pgb.json.gz"
    if not pgb_path.exists():
        print("[SKIP] archived 1pgb.json.gz not present")
        return
    doc = json.loads(gzip.decompress(checked(pgb_path)))
    pairs, bal = match_target(doc["rows"])
    assert len(pairs) == 24 and bal["ok"], f"lexicographic matcher failed on archived 1PGB: {bal}"
    assert bal["strata"]["compact"]["ok"] and bal["strata"]["extended"]["ok"]
    assert all(bal["pooled"]["gates"].values())
    print(
        f"[PASS] lexicographic matcher clears archived 1PGB: ok={bal['ok']} "
        f"ext_local_smd={bal['strata']['extended']['metrics']['local']['smd']:+.4f} "
        f"pooled_bb_ks={bal['pooled']['metrics']['backbone']['ks']:.4f}"
    )


def test_eligibility_and_checker_regression():
    # Two individually passing strata + failing pooled KS MUST be ineligible for recognition!
    bal_fail_pooled = dict(
        ok=False,
        strata=dict(
            compact=dict(ok=True, gates=dict(count=True, calipers=True, smd=True, ks=True, rg_sign=True)),
            extended=dict(ok=True, gates=dict(count=True, calipers=True, smd=True, ks=True, rg_sign=True)),
        ),
        pooled=dict(gates=dict(count=True, smd=True, ks=False)),
    )
    assert recognition_eligibility(bal_fail_pooled, "compact") is False
    assert recognition_eligibility(bal_fail_pooled, "extended") is False
    assert recognition_eligibility(bal_fail_pooled, "all") is False

    # Case 2: one stratum passes + pooled passes + sibling stratum fails -> target-wide False!
    bal_one_fail = dict(
        ok=False,
        strata=dict(
            compact=dict(ok=True, gates=dict(count=True, calipers=True, smd=True, ks=True, rg_sign=True)),
            extended=dict(ok=False, gates=dict(count=True, calipers=True, smd=False, ks=True, rg_sign=True)),
        ),
        pooled=dict(gates=dict(count=True, smd=True, ks=True)),
    )
    assert recognition_eligibility(bal_one_fail, "compact") is False
    assert recognition_eligibility(bal_one_fail, "extended") is False
    assert recognition_eligibility(bal_one_fail, "all") is False

    # Case 2b: Astra's exact archived 1PGB truncation (extended draw < 238)
    pgb_path = ROOT / "docs/audits/fold-capacity/1pgb.json.gz"
    if pgb_path.exists():
        doc = json.loads(gzip.decompress(checked(pgb_path)))
        sub_rows = [r for r in doc["rows"] if r["stratum"] == "compact" or r["draw"] < 238]
        pairs_sub, bal_sub = match_target(sub_rows)
        if bal_sub["strata"]["compact"]["ok"] and all(bal_sub["pooled"]["gates"].values()) and not bal_sub["strata"]["extended"]["ok"]:
            assert not bal_sub["ok"]
            assert recognition_eligibility(bal_sub, "compact") is False
            assert recognition_eligibility(bal_sub, "extended") is False
            elig_indep = _indep_eligibility(
                dict(compact=pairs_sub[:12], extended=pairs_sub[12:]), sub_rows, bal_sub
            )
            assert elig_indep == dict(compact=False, extended=False)

    bal_pass = dict(
        ok=True,
        strata=bal_fail_pooled["strata"],
        pooled=dict(gates=dict(count=True, smd=True, ks=True)),
    )
    assert recognition_eligibility(bal_pass, "compact") is True
    assert recognition_eligibility(bal_pass, "extended") is True
    assert recognition_eligibility(bal_pass, "all") is True

    # Transitive Python source lock check
    import sys
    hashed = set(study_lock()["sources"].keys())
    for mod in list(sys.modules.values()):
        f = getattr(mod, "__file__", None)
        if f:
            p = Path(f).resolve()
            if str(p).startswith(str(ROOT.resolve())):
                rel = str(p.relative_to(ROOT.resolve()))
                assert rel in hashed, f"missing transitive Python source in lock(): {rel}"

    # Verify _indep_eligibility catches mismatched pooled gate claims
    labels = []
    comp_pairs, ext_pairs = [], []
    for st in ("compact", "extended"):
        for p in range(12):
            i = len(labels)
            j = i + 1
            # Within-stratum KS = 3/12 (passes <= 3/12); pooled KS = 6/24 (fails <= 4/24)
            base = float(p)
            shift = 3.5 if p < 3 else 0.0
            labels.append(dict(strain=base, clash=base, local=base, backbone=base,
                               rg=10.0 + (-0.2 if st == "compact" else 0.2)))
            labels.append(dict(strain=base, clash=base, local=base, backbone=base + shift,
                               rg=10.0 + (-0.2 if st == "compact" else 0.2)))
            (comp_pairs if st == "compact" else ext_pairs).append((i, j))
    _, ks_bb, _ = _indep_smd_ks(
        [labels[i]["backbone"] for i, _ in comp_pairs + ext_pairs],
        [labels[j]["backbone"] for _, j in comp_pairs + ext_pairs],
    )
    assert ks_bb > 4.0 / 24.0, f"expected pooled ks > 4/24, got {ks_bb}"
    fake_bal = dict(
        pooled=dict(gates=dict(count=True, smd=True, ks=True)),  # FALSE CLAIM
        strata=dict(
            compact=dict(ok=True, calipers={k: 1.0 for k in ("strain", "clash", "local", "backbone")}),
            extended=dict(ok=True, calipers={k: 1.0 for k in ("strain", "clash", "local", "backbone")}),
        ),
    )
    caught = False
    try:
        _indep_eligibility(dict(compact=comp_pairs, extended=ext_pairs), labels, fake_bal)
    except ValueError:
        caught = True
    assert caught, "_indep_eligibility failed to catch forged pooled KS claim"
    print("[PASS] pooled-KS eligibility & independent checker tamper detection")


def main():
    test_saturation_math()
    seqs, springs = _load_seqs_and_springs()
    with TemporaryDirectory() as td:
        lib_bb = build_backbone_lib(Path(td))
        lib_cap = build_capacity_lib(Path(td))
        test_shell_and_solver_parity(lib_bb, lib_cap, seqs, springs)
        test_multistep_derivatives(lib_bb, seqs, springs)
        test_all_14_arms_and_scipy_verify(lib_bb, seqs, springs)
    test_matcher_clears_archived_1pgb()
    test_eligibility_and_checker_regression()
    print("[ALL PASS] test_backbone_model.py")


if __name__ == "__main__":
    main()
