"""Off-panel verification suite for Tools/capacity_model.cpp.

Uses only synthetic coordinates (no protein panel or reference structures).
Verifies:
1. High-precision Bessel log I0 / R0 and optimal_k / V_min against SciPy across k in [0, 80].
2. Extended shell (B, S, r_eff, burial, shielded) parity, rigid-motion invariance, and TIP averaging.
3. Bit-tight parity (< 1e-11) of LAW_R6_LAG and LAW_R6_OMIT against inherited response_model.cpp.
4. Chain-rule directional derivative agreement across all 6 laws (including d(K^2/r)/dx and dV_min/dx).
5. Monotonic Lyapunov descent, energy conservation, warm-init identity, and independent SciPy recomputation.
"""
import ctypes as ct
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.spatial.transform import Rotation
from scipy.special import i0e, i1e

from bend_model import FLAGS, HERE, properties
from contact_panel import require
from fit_angles import angles
from fit_model import SLOTS, solve as inherited_solve
from funnel_model import initialize
from response_worker import library as inherited_lib
from tip_coarse import pose

WEIGHT = 1.60


def scipy_log_i0(k):
    k = np.asarray(k, float)
    return np.log(i0e(k)) + np.abs(k)


def scipy_r0(k):
    k = np.asarray(k, float)
    return i1e(k) / i0e(k)


def scipy_opt_k(c, r):
    c = np.asarray(c, float)
    r = np.asarray(r, float)
    out = np.zeros_like(c, dtype=float)
    mask = (c > 0.0) & (r > 0.0) & (c * r > 4.0)
    if np.any(mask):
        cm, rm = c[mask], r[mask]
        lo = np.zeros_like(cm)
        hi = 0.5 * cm * rm
        for _ in range(64):
            mid = 0.5 * (lo + hi)
            up = cm * scipy_r0(mid) > 2.0 * mid / rm
            lo = np.where(up, mid, lo)
            hi = np.where(up, hi, mid)
        out[mask] = 0.5 * (lo + hi)
    return out


def scipy_vmin(c, r):
    c = np.asarray(c, float)
    r = np.asarray(r, float)
    k = scipy_opt_k(c, r)
    out = np.zeros_like(c, dtype=float)
    mask = k > 0.0
    if np.any(mask):
        km, cm, rm = k[mask], c[mask], r[mask]
        out[mask] = km * km / rm - cm * scipy_log_i0(km)
    return out


def build_capacity_lib(work):
    path = work / "capacity.so"
    subprocess.run(["clang++", *FLAGS, str(HERE / "capacity_model.cpp"), "-o", str(path)], check=True)
    lib = ct.CDLL(str(path))
    i, d, p = ct.c_int, ct.c_double, ct.c_void_p
    lib.funnel_offset.argtypes = [i] + [p] * 6
    lib.funnel_offset.restype = i
    lib.return_comfort.argtypes = [i] + [p] * 5
    lib.return_comfort.restype = i
    lib.response_run.argtypes = [i] + [p] * 6 + [i] * 4 + [p] * 11 + [i, i, p]
    lib.response_run.restype = i
    lib.fit_run.argtypes = [i] + [p] * 6 + [i] * 4 + [p] * 10
    lib.fit_run.restype = i
    lib.return_run.argtypes = [*lib.fit_run.argtypes, p]
    lib.return_run.restype = i
    lib.capacity_shell.argtypes = [i, p, p, p, p, p, p, p]
    lib.capacity_shell.restype = i
    lib.capacity_bessel_eval.argtypes = [i, p, p, p]
    lib.capacity_bessel_eval.restype = i
    lib.capacity_opt_eval.argtypes = [i, p, p, p, p]
    lib.capacity_opt_eval.restype = i
    lib.capacity_slope_probe.argtypes = [i] + [p] * 7 + [i, i, p, p, p]
    lib.capacity_slope_probe.restype = i
    lib.capacity_run.argtypes = (
        [i] + [p] * 7 + [i] * 6 + [d] + [p] * 13
    )
    lib.capacity_run.restype = i
    return lib


def eval_shell(lib, aa, data, xyz):
    n = len(aa)
    b = np.empty(3 * n)
    s = np.empty(3 * n)
    r = np.empty(3 * n)
    off = np.empty(2)
    code = lib.capacity_shell(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        b.ctypes.data, s.ctypes.data, r.ctypes.data, off.ctypes.data,
    )
    require(code == 0, f"capacity_shell error {code}")
    return b, s, r, off


def run_capacity(lib, aa, data, springs, t, b_full, r_full, start, motion, living, law, init_mode, alpha):
    n = len(aa)
    xyz = np.ascontiguousarray(pose(aa, t))
    theta = angles(t["bb"])
    values = np.empty(6)
    state = np.empty(n, np.int32)
    coord = np.zeros((n, 10, 3))
    names = np.zeros((n, 10), dtype="S5")
    field = np.zeros((3 * n, 3))
    bb = np.empty((n, 4, 3))
    result = np.empty_like(theta)
    hits = np.zeros((3 * n, 3 * n))
    init_hits = np.zeros((3 * n, 3 * n))
    trace = np.empty(97)
    steps = np.zeros((4, 3))
    ledger = np.zeros((4, 16 + 12 * n))
    history = np.zeros((4, 2, 2 + 12 * n))
    code = lib.capacity_run(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        b_full.ctypes.data, r_full.ctypes.data, springs.ctypes.data, theta.ctypes.data,
        start, 3, motion, int(living), int(law), int(init_mode), float(alpha),
        values.ctypes.data, state.ctypes.data, coord.ctypes.data, names.ctypes.data,
        field.ctypes.data, bb.ctypes.data, result.ctypes.data, hits.ctypes.data,
        trace.ctypes.data, steps.ctypes.data, ledger.ctypes.data, history.ctypes.data,
        init_hits.ctypes.data,
    )
    require(code == 0, f"capacity_run error {code}")
    return dict(values=values, state=state, field=field, bb=bb, angles=result,
                hits=hits, init_hits=init_hits, trace=trace, steps=steps,
                ledger=ledger, history=history)


def test_bessel_and_opt(lib):
    ks = np.ascontiguousarray(np.concatenate([
        np.linspace(0.0, 29.5, 100),
        np.array([29.999, 30.0, 30.001, 30.1, 35.0, 50.0, 80.0]),
    ]))
    log_out = np.empty_like(ks)
    r0_out = np.empty_like(ks)
    require(lib.capacity_bessel_eval(len(ks), ks.ctypes.data, log_out.ctypes.data, r0_out.ctypes.data) == 0, "bessel")
    m_lo = ks <= 30.0
    err_log_lo = float(np.max(np.abs(log_out[m_lo] - scipy_log_i0(ks[m_lo]))))
    err_r0_lo = float(np.max(np.abs(r0_out[m_lo] - scipy_r0(ks[m_lo]))))
    err_log = float(np.max(np.abs(log_out - scipy_log_i0(ks))))
    err_r0 = float(np.max(np.abs(r0_out - scipy_r0(ks))))
    require(err_log_lo < 1e-14 and err_r0_lo < 1e-14, f"bessel k<=30 err {err_log_lo}, {err_r0_lo}")
    require(err_log < 1e-13 and err_r0 < 1e-13, f"bessel k<=80 err {err_log}, {err_r0}")

    rng = np.random.default_rng(101)
    cs = np.ascontiguousarray(np.concatenate([[0.0, 0.2, 0.5, 0.66666, 0.66667, 1.0], rng.uniform(0.0, 1.0, 80)]))
    rs = np.ascontiguousarray(np.concatenate([[2.0, 6.0, 6.0, 6.0, 6.0, 16.0], rng.uniform(2.0, 24.0, 80)]))
    k_out = np.empty_like(cs)
    v_out = np.empty_like(cs)
    require(lib.capacity_opt_eval(len(cs), cs.ctypes.data, rs.ctypes.data, k_out.ctypes.data, v_out.ctypes.data) == 0, "opt")
    err_k = np.max(np.abs(k_out - scipy_opt_k(cs, rs)))
    err_v = np.max(np.abs(v_out - scipy_vmin(cs, rs)))
    require(err_k < 1e-12 and err_v < 1e-12, f"opt err {err_k}, {err_v}")
    print(f"[PASS] bessel & opt: err_log={err_log:.2e}, err_r0={err_r0:.2e}, err_k={err_k:.2e}, err_v={err_v:.2e}")


def test_shell_and_parity(lib, old_lib):
    rng = np.random.default_rng(3315)
    springs = np.array([250., 345., 230.])
    n = 20
    aa = np.arange(n, dtype=np.int32)
    data = properties(aa)
    base = np.array([[1.458, 0., 0.], [0., 0., 0.], [-.5, 1.44, 0.], [-.9, 2.1, 1.]])
    bb = rng.normal(0., 4.2, (n, 1, 3)) + base[None, :, :]
    t = initialize(lib, aa, data, springs, bb)
    xyz = np.ascontiguousarray(pose(aa, t))
    b, s, r, off = eval_shell(lib, aa, data, xyz)
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])
    b_ref = np.array([z[2] for z in t["sites"]])
    require(np.max(np.abs(b[idx] - b_ref)) < 1e-14, "shell b parity")
    require(abs(off[0] - t["terms"]["burial"]) < 1e-14, "shell burial parity")
    require(abs(off[1] - t["terms"]["shielded"]) < 1e-14, "shell shielded parity")
    require(np.all(r[idx] >= 2.0), "r >= 2 everywhere")

    # Rigid motion invariance
    rot = Rotation.random(random_state=rng).as_matrix()
    shift = np.array([12.3, -4.5, 7.8])
    bb_rot = bb @ rot.T + shift
    t_rot = initialize(lib, aa, data, springs, bb_rot)
    b2, s2, r2, off2 = eval_shell(lib, aa, data, np.ascontiguousarray(pose(aa, t_rot)))
    require(np.max(np.abs(b2 - b)) < 1e-13 and np.max(np.abs(s2 - s)) < 1e-13 and
            np.max(np.abs(r2 - r)) < 1e-13 and np.max(np.abs(off2 - off)) < 1e-13, "rigid invariance")

    # Exact parity against inherited response_model.cpp for R6_LAG (live/fixed) and R6_OMIT (live)
    max_diff = 0.0
    for motion in (3, 4):
        for law, omit, living in ((0, 0, 1), (0, 0, 0), (1, 1, 1)):
            detail = np.zeros((4, 12 + 12 * n))
            hist = np.zeros((4, 2, 2 + 9 * n))
            old = inherited_solve(old_lib, aa, data, springs, t, 1, (3, motion, bool(living)),
                                  detail=detail, response=(True, bool(omit), hist))
            new = run_capacity(lib, aa, data, springs, t, b, r, 1, motion, living, law, 0, 1.0)
            old_solv = float((hist[-1, 1, :2] - hist[0, 0, :2]).sum())
            old_polar = old["polar"] - old_solv
            diffs = [
                abs(new["values"][0] - old["clash"]),
                abs(new["values"][1] - old_polar),
                abs(new["values"][2] - old["internal"]),
                abs(new["values"][3] - old["lag"]),
                abs(new["values"][5] - old_solv),
                np.max(np.abs(new["trace"] - np.asarray(old["trace"]))),
                np.max(np.abs(new["bb"] - np.asarray(old["bb"]))),
                np.max(np.abs(new["field"][idx, 0] - np.asarray(old["I"]))),
                np.max(np.abs(new["field"][idx, 1] - np.asarray(old["K"]))),
            ]
            max_diff = max(max_diff, max(diffs))
            require(max(diffs) < 1e-11, f"parity mismatch motion={motion} law={law} liv={living}: {diffs}")
            require(np.array_equal(new["state"], np.asarray(old["state"])), "state parity")
    print(f"[PASS] shell rigid invariance & response_model parity: max_diff={max_diff:.2e}")


def test_chain_rule_derivatives(work):
    source = r'''
#include "capacity_model.cpp"
extern "C" int test_deriv(int n, const int* aa, const double* data, const double* xyz,
                          const double* b_in, const double* r_in, const double* spring,
                          const double* torsions, int law, int mode, double alpha, double* out) {
    cap::Trial t(n, aa, data, xyz, b_in, r_in, spring, torsions, 1, 3, law, alpha);
    cap::FreshWater fw(t);
    t.energy();
    if (law != cap::LAW_REFF_EQ) {
        // One living step so K is nonuniform across sites.
        for (int g : t.p->active) {
            const double r = cap::eff_r(law, t.coord[g]);
            const double c = std::min(t.burial[g], 1. - t.p->remaining[g]);
            t.p->k[g] += c * cap::bessel(t.p->k[g]).response - 2. * t.p->k[g] / r;
        }
    }
    t.energy();
    const Chain force = t.contact_gradient();
    const double eps = 1.e-6;
    int count = 0;
    for (auto h : t.windows(mode)) {
        const auto a = t.propose_hinge(h, eps), b = t.propose_hinge(h, -eps);
        double anal = fit::internal(t.aa, t.spring, a.angle) - fit::internal(t.aa, t.spring, b.angle);
        for (int i = 0; i < t.n; ++i) for (int j = 0; j <= HYD; ++j)
            anal += dot(force[i][j], a.x[i][j] - b.x[i][j]);
        anal += fw.partial(t, a.x) - fw.partial(t, b.x);
        const double num = (fw.evaluate(t, a.x) + fit::internal(t.aa, t.spring, a.angle))
                         - (fw.evaluate(t, b.x) + fit::internal(t.aa, t.spring, b.angle));
        out[2 * count] = anal / (2. * eps);
        out[2 * count + 1] = num / (2. * eps);
        ++count;
    }
    return count;
}
'''
    cpp, so = work / "deriv_probe.cpp", work / "deriv_probe.so"
    cpp.write_text(source)
    subprocess.run(["clang++", *FLAGS, "-I", str(HERE), str(cpp), "-o", str(so)], check=True)
    dlib = ct.CDLL(str(so))
    i, d, p = ct.c_int, ct.c_double, ct.c_void_p
    dlib.funnel_offset.argtypes = [i] + [p] * 6
    dlib.funnel_offset.restype = i
    dlib.capacity_shell.argtypes = [i] + [p] * 7
    dlib.capacity_shell.restype = i
    dlib.test_deriv.argtypes = [i] + [p] * 7 + [i, i, d, p]
    dlib.test_deriv.restype = i

    rng = np.random.default_rng(89320005)
    n = 20
    aa = np.arange(n, dtype=np.int32)
    data = properties(aa)
    springs = np.array([250., 345., 230.])
    base = np.array([[1.458, 0., 0.], [0., 0., 0.], [-.5, 1.44, 0.], [-.9, 2.1, 1.]])
    bb = rng.normal(0., 3.5, (n, 1, 3)) + base @ Rotation.random(n, random_state=rng).as_matrix()
    t = initialize(dlib, aa, data, springs, bb)
    xyz = np.ascontiguousarray(pose(aa, t))
    b, _, r, _ = eval_shell(dlib, aa, data, xyz)
    theta = angles(bb)

    worst = 0.0
    for law in range(6):
        for mode in (2, 3):
            out = np.empty((3 * n, 2))
            m = dlib.test_deriv(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b.ctypes.data, r.ctypes.data, springs.ctypes.data, theta.ctypes.data,
                law, mode, 0.45, out.ctypes.data,
            )
            require(m > 0, "deriv probe count")
            err = float(np.max(np.abs(out[:m, 0] - out[:m, 1])))
            sig = float(np.max(np.abs(out[:m, 0])))
            worst = max(worst, err)
            require(sig > 1e-3 and err < 1e-4, f"deriv mismatch law={law} mode={mode} err={err} sig={sig}")
    print(f"[PASS] chain-rule derivatives across all 6 laws x 2 motions: max_err={worst:.2e}")


def test_all_laws_descent_and_warm_init(lib):
    rng = np.random.default_rng(7711)
    n = 22
    aa = np.arange(n, dtype=np.int32) % 20
    data = properties(aa)
    springs = np.array([250., 345., 230.])
    base = np.array([[1.458, 0., 0.], [0., 0., 0.], [-.5, 1.44, 0.], [-.9, 2.1, 1.]])
    # Compact synthetic cluster so several interior sites cross cr > 4!
    bb = rng.normal(0., 3.2, (n, 1, 3)) + base[None, :, :]
    t = initialize(lib, aa, data, springs, bb)
    xyz = np.ascontiguousarray(pose(aa, t))
    b, _, r, _ = eval_shell(lib, aa, data, xyz)
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])

    alpha = 0.37
    configs = [
        (0, 0, 1), (1, 0, 1), (2, 0, 1),
        (3, 0, 1), (3, 0, 0), (3, 1, 1), (3, 1, 0),
        (4, 0, 0), (5, 1, 1),
    ]
    warm_k0 = {}
    max_energy_err = 0.0
    max_recomp_err = 0.0
    for motion in (3, 4):
        for law, init_mode, living in configs:
            res = run_capacity(lib, aa, data, springs, t, b, r, 0, motion, living, law, init_mode, alpha)
            tr = res["trace"]
            vals = res["values"]
            # Exact energy identity and strict Lyapunov descent
            e_err = abs(float(vals.sum()) - float(tr[-1]))
            max_energy_err = max(max_energy_err, e_err)
            require(e_err < 1e-7, f"energy identity err {e_err}")
            require(float(np.max(np.diff(tr))) <= 1e-8, f"non-monotone trace law={law}")
            require(vals[3] >= -1e-12, f"negative lag {vals[3]}")
            if law == 4:
                require(vals[3] == 0.0, "eq lag must be identically zero")

            # Independent SciPy recomputation of endpoint polar, v_eq, lag
            hist = res["history"]
            b_end = hist[-1, 1, 2:2 + 3 * n][idx]
            r_end = hist[-1, 1, 2 + 3 * n:2 + 6 * n][idx]
            I_end = res["field"][idx, 0]
            K_end = res["field"][idx, 1]
            r_use = np.full_like(r_end, 6.0) if law in (0, 1) else r_end
            c_end = np.minimum(b_end, I_end)
            polar_ref = 0.0 if law == 1 else float(WEIGHT * np.sum(b_end - c_end))
            vmin_c = scipy_vmin(c_end, r_use)
            if law == 3 or law == 4:
                veq_ref = float(WEIGHT * np.sum(vmin_c))
            elif law == 5:
                veq_ref = float(WEIGHT * alpha * np.sum(scipy_vmin(b_end, r_use)))
            else:
                veq_ref = 0.0
            if law == 4:
                lag_ref = 0.0
            else:
                vk = K_end * K_end / r_use - c_end * scipy_log_i0(K_end)
                lag_ref = float(WEIGHT * np.sum(vk - vmin_c))
            rec_err = max(abs(polar_ref - vals[1]), abs(veq_ref - vals[4]), abs(lag_ref - vals[3]))
            max_recomp_err = max(max_recomp_err, rec_err)
            require(rec_err < 1e-8, f"scipy recomp err law={law}: {rec_err}")

            if init_mode == 1 and motion == 4:
                # K before sweep 0 is identical across fixed_warm (never changes!)
                if law == 3 and living == 0:
                    warm_k0["fixed_warm"] = res["field"][idx, 1].copy()
                    require(np.all(warm_k0["fixed_warm"] > 0.05), "warm init strictly positive")
                # Also check trace[0] of live_warm and fixed_warm match bit-identically!
                warm_k0[(law, living)] = float(res["trace"][0])

    require(abs(warm_k0[(3, 1)] - warm_k0[(3, 0)]) < 1e-14, "live_warm vs fixed_warm identical start")
    print(f"[PASS] all 9 configs x 2 motions descent & SciPy recomp: energy_err={max_energy_err:.2e}, recomp_err={max_recomp_err:.2e}")


def test_end_to_end_pipeline(work):
    """Exercise worker predict -> grade check_case -> summarize_cell -> check_capacity on synthetic chains."""
    from collections import defaultdict
    from capacity_grade import check_case, recognition_eligibility, summarize_cell
    from capacity_verify import ca_radius, shape_metrics
    from capacity_worker import ARMS, BLIND_ALPHA, choose_all, predict
    from check_capacity import _indep_eligibility, _indep_eval_suite, _indep_shape, _trial_from_raw
    from return_worker import comfort

    lib = build_capacity_lib(work)
    rng = np.random.default_rng(994411)
    springs = np.array([250., 345., 230.])
    n = 20
    aa = np.arange(n, dtype=np.int32)
    data = properties(aa)
    base = np.array([[1.458, 0., 0.], [0., 0., 0.], [-.5, 1.44, 0.], [-.9, 2.1, 1.]])
    ref = rng.normal(0., 3.8, (n, 1, 3)) + base[None, :, :]
    r0 = ca_radius(ref)

    items, labels, rows = [], [], []
    for band, scale in (("near", 0.05), ("far", 0.35)):
        bb = ref + rng.normal(0., scale, ref.shape)
        c_info = comfort(lib, aa, data, springs, bb)
        d0, _, rg0, _ = shape_metrics(bb, ref)
        item = dict(sequence=aa.tolist(), bb=bb.tolist())
        row = predict(lib, springs, item, BLIND_ALPHA)
        items.append(item)
        labels.append(dict(pid="synthetic", band=band, stratum="compact",
                           rmsd=d0, rg=rg0, r0=r0, state=c_info["state"]))
        rows.append(row)

    fixtures = [[0, 1]]
    sealed = choose_all(rows, fixtures)
    errors = defaultdict(float)
    cases = [check_case(it, lb, rw, ref, springs, lib, BLIND_ALPHA, errors)
             for it, lb, rw in zip(items, labels, rows, strict=True)]
    summary = summarize_cell([(0, 1)], cases, "compact", True)
    require(len(summary["arms"]) == len(ARMS) and len(sealed["decomp"]) == len(ARMS), "pipeline arm count")

    # Cross-check independent check_capacity raw extraction and gate evaluation against grader
    d0, ds0, _, _ = _indep_shape(items[0]["bb"], ref)
    indep_raw = {0: {}, 1: {}}
    for idx_c in (0, 1):
        di, dsi, _, _ = _indep_shape(items[idx_c]["bb"], ref)
        for arm, cfg in ARMS.items():
            _, law, _, _ = cfg
            pick = rows[idx_c]["starts"][arm]
            trials = rows[idx_c]["arms"][arm]
            all_m = [_indep_shape(tr["bb"], ref) for tr in trials]
            sel = _trial_from_raw(trials[pick], rows[idx_c]["initial"], ref, law)
            indep_raw[idx_c][arm] = dict(
                sel=sel,
                all_delta=[m[0] - di for m in all_m],
                all_d_shape=[m[1] - dsi for m in all_m],
            )
    for arm in ARMS:
        require(abs(indep_raw[0][arm]["sel"]["delta"] - cases[0]["arms"][arm]["delta"]) < 1e-12, "indep delta")
        require(abs(indep_raw[0][arm]["sel"]["d_shape"] - cases[0]["arms"][arm]["d_shape"]) < 1e-12, "indep Ds")
        require(abs(indep_raw[0][arm]["sel"]["cross_decomp_clr"] - cases[0]["arms"][arm]["cross_decomp_clr"]) < 1e-12,
                "indep cross clr")
    got_g = _indep_eval_suite(
        [(0, 1)], indep_raw, "compact", True,
        "single_reff_clr_live_warm", "single_r6_lag_live_high",
        "single_reff_clr_fixed_warm", "single_reff_clr_eq", "single_blind_comp_live_warm",
    )
    exp_g = summary["gates"]["primary_single_warm"]
    for gk, gv in got_g.items():
        require(gv == bool(exp_g[gk]), f"indep gate parity {gk}")

    # Regression test for R1 P1 #1: two individually passing strata with failing pooled KS (6/24 > 4/24)
    # Within each stratum: KS = 3/12 (passes <= 3/12), SMD = 0.0, max_gap = 0.2.
    # Pooled across both strata: KS = 6/24 (fails <= 4/24!).
    syn_labels = []
    syn_pairs = dict(compact=[], extended=[])
    for st_idx, (st, rg_base) in enumerate((("compact", 9.75), ("extended", 10.25))):
        near_strains = [1.0, 2.0, 3.0, 4.9, 4.9, 4.9, 6.0, 7.0, 8.2, 8.2, 8.2, 9.0]
        far_strains  = [1.0, 2.0, 3.0, 5.1, 5.1, 5.1, 6.0, 7.0, 8.0, 8.0, 8.0, 9.0]
        for k_p in range(12):
            rg_n = rg_base + (0.01 if k_p % 2 == 0 else -0.01)
            rg_f = rg_base + (-0.01 if k_p % 2 == 0 else 0.01)
            i_n = len(syn_labels)
            syn_labels.append(dict(strain=near_strains[k_p], clash=2.0 + 0.1 * k_p,
                                   local=1.0 + 0.05 * k_p, backbone=0.5 + 0.02 * k_p, rg=rg_n))
            i_f = len(syn_labels)
            syn_labels.append(dict(strain=far_strains[k_p], clash=2.0 + 0.1 * k_p,
                                   local=1.0 + 0.05 * k_p, backbone=0.5 + 0.02 * k_p, rg=rg_f))
            syn_pairs[st].append((i_n, i_f))

    # Build matching balance dict matching capacity_match's exact output for this scenario
    from capacity_match import FIELDS, _metrics_for
    all_p = syn_pairs["compact"] + syn_pairs["extended"]
    vals_m = np.array([[r[f] for f in (*FIELDS, "rg")] for r in syn_labels], float)
    syn_bal = dict(strata={}, pooled={})
    for st in ("compact", "extended"):
        a = np.array([p[0] for p in syn_pairs[st]])
        b = np.array([p[1] for p in syn_pairs[st]])
        m = _metrics_for(vals_m, a, b, (*FIELDS, "rg"))
        cal = {f: 1.0 for f in FIELDS}
        cal["rg"] = 0.05
        syn_bal["strata"][st] = dict(
            ok=True, calipers=cal,
            gates=dict(count=True, calipers=True, smd=True, ks=True, rg_sign=True),
        )
    a_all = np.array([p[0] for p in all_p])
    b_all = np.array([p[1] for p in all_p])
    pm = _metrics_for(vals_m, a_all, b_all, (*FIELDS, "rg"))
    require(pm["strain"]["ks"] == 6.0 / 24.0, "synthetic pooled KS must be 6/24")
    syn_bal["pooled"] = dict(metrics=pm, gates=dict(count=True, smd=True, ks=False))
    syn_bal["ok"] = False

    # Both grader eligibility AND independent checker eligibility MUST return False for BOTH strata!
    require(recognition_eligibility(syn_bal, "compact") is False, "grader compact pooled gate")
    require(recognition_eligibility(syn_bal, "extended") is False, "grader extended pooled gate")
    indep_elig = _indep_eligibility(syn_pairs, syn_labels, syn_bal)
    require(indep_elig == dict(compact=False, extended=False), f"indep pooled gate {indep_elig}")
    # Verify ineligible cell forces Gate D, Gate E recognition, and Gate E combined to False
    # while leaving Gates A, B, C, and E_refinement unchanged!
    sum_inelig = summarize_cell([(0, 1)], cases, "compact", False)
    g_el = summary["gates"]["primary_single_warm"]
    g_in = sum_inelig["gates"]["primary_single_warm"]
    require(not g_in["gate_D_recognition"] and not g_in["gate_E_living_recognition"]
            and not g_in["gate_E_living_combined"], "ineligible disqualifies recognition gates")
    for keep_k in ("gate_A_activation", "gate_B_restoration", "gate_C_wrong_way", "gate_E_living_refinement"):
        require(g_in[keep_k] == g_el[keep_k], f"ineligible must preserve {keep_k}")
    print(f"[PASS] end-to-end pipeline + indep checker + pooled-KS eligibility regression: max_err={max(errors.values()):.2e}")


def main():
    with TemporaryDirectory() as td:
        work = Path(td)
        lib = build_capacity_lib(work)
        old_lib = inherited_lib(work)
        test_bessel_and_opt(lib)
        test_shell_and_parity(lib, old_lib)
        test_chain_rule_derivatives(work)
        test_all_laws_descent_and_warm_init(lib)
        test_end_to_end_pipeline(work)
        print("ALL OFF-PANEL CAPACITY MODEL TESTS PASSED.")


if __name__ == "__main__":
    main()
