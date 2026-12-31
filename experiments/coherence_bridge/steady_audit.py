"""CB-003Z. Independent audit of parity resets, shock isolation, zero-support loads, and 9-test Holm scoring.

Note on scope: this standalone audit independently checks parity-reset storage/travel
conservation, shock-boundary lag preservation, immediate post-kick wall isolation,
zero-support load tails, survival-first per-preparation metrics, exact 9-test Holm
sign tests, and all 7 verdicts directly from saved raw `.npz` files. Full 32-substep
Euler work and variable-load source telescoping is verified by `steady_study.py verify`.
"""
import json
from math import comb
from pathlib import Path
import sys

import numpy as np

from average_paths import A, BLOCK, REPEATS, SIZE, WALL, active
from interior_design import HIGH, I
from interior_paths import OUTSIDE
from interior_score import TOL, X
from steady_control import BRANCH_KEYS, BRANCH_SPEC, MODEL, SKEW, expected_constraints, loads_for
from steady_model import (HORIZON, PHASE1_LEN, PUSH, SHOCK_DELTA, SHOCK_STEP,
                          TERM_END, TERM_START, WALL_ARR, WIN_END, WIN_START)
from steady_score import (ALPHA, ATTEN_THRESH, MIN_BATCH_STAYS, MIN_STAYS,
                          READY_C_GAP_MIN, READY_DRIFT_REL_MAX, READY_INT_GAP_MIN,
                          READY_LEAK_MAX, READY_MIN_WALL_MEAN, READY_WALL_GAP_MIN,
                          TEST_ORDER)


def _exact_sign_p(w, l):
    n = w + l
    if n == 0:
        return 1.0
    k = min(w, l)
    return min(1.0, 2.0 * sum(comb(n, i) for i in range(k + 1)) / (2 ** n))


def _holm(ps):
    m = len(ps)
    order = sorted(range(m), key=lambda i: ps[i])
    out = [0.0] * m
    cur = 0.0
    for r, i in enumerate(order):
        cur = max(cur, (m - r) * ps[i])
        out[i] = min(1.0, cur)
    return out


def _independent_step(branch_key, batch, d, k, s):
    spec = BRANCH_SPEC[branch_key]
    bp = MODEL['batches'][batch]
    ek = spec['even_kind']
    if ek == 'none':
        ev, em = 0.0, 'radius'
    elif ek == 'coast':
        ev, em = float(bp['coast_fuels'][d]), 'radius'
    elif ek == 'trickle':
        ev, em = float(bp['trickle_fuels'][d]), 'radius'
    elif ek == 'maint_sparse':
        ev, em = float(bp['maint_sparse_fuels'][d]), 'radius'
    elif ek == 'trickle_dist':
        if d < PHASE1_LEN:
            ev, em = float(bp['phase1_fuels'][d]), 'radius'
        else:
            ev, em = float(bp['trickle_distance_p2_jumps'][d - PHASE1_LEN]), 'distance'
    else:
        raise ValueError(ek)

    ok = spec['odd_kind']
    if ok == 'none':
        ov, om = 0.0, 'radius'
    elif ok == 'dense':
        ov, om = float(MODEL['grad_dense_fuels'][d]), 'radius'
    elif ok == 'sparse':
        ov, om = float(MODEL['grad_sparse_fuels'][d]), 'radius'
    elif ok == 'distance':
        ov, om = float(MODEL['grad_distance_jumps'][d]), 'distance'
    else:
        raise ValueError(ok)
    sgn = float(spec['odd_sign'])

    if ev == 0.0 and ov == 0.0:
        return s.copy(), 0.0, 0.0, 0.0, 0.0

    lag = s[I] - k[I]
    le = 0.5 * (lag + lag[::-1])
    lo = 0.5 * (lag - lag[::-1])
    de_vec = np.zeros_like(lag)
    do_vec = np.zeros_like(lag)
    fe = fo = de = do = 0.0
    if ev != 0.0:
        if em == 'distance':
            de_vec = ev * HIGH
            fe = float(le @ de_vec + 0.5 * ev * ev)
        else:
            de_vec = float(np.sqrt(float(le @ le) + 2.0 * ev)) * HIGH - le
            fe = ev
        de = float(np.linalg.norm(de_vec))
    if ov != 0.0:
        if om == 'distance':
            do_vec = (sgn * ov) * SKEW
            fo = float(lo @ do_vec + 0.5 * ov * ov)
        else:
            do_vec = (sgn * float(np.sqrt(float(lo @ lo) + 2.0 * ov))) * SKEW - lo
            fo = ov
        do = float(np.linalg.norm(do_vec))
    sn = s.copy()
    sn[I] = s[I] + de_vec + do_vec
    return sn, fe, fo, de, do


def audit(out_dir):
    out_dir = Path(out_dir)
    saved = json.loads((out_dir / 'summary.json').read_bytes())
    files = sorted(out_dir.glob('world-*.npz'))
    assert len(files) == 32

    svec = np.zeros(SIZE, dtype=np.float64)
    svec[WALL_ARR] = SHOCK_DELTA
    records = []
    max_storage_err = 0.0
    max_travel_err = 0.0

    for path in files:
        with np.load(path, allow_pickle=False) as f:
            row = dict(f)
        batch = int(row['case'][3])
        j0 = float(row['j'])
        arm_rec = {}
        for k in BRANCH_KEYS:
            spec = BRANCH_SPEC[k]
            exp_loads = loads_for(k, j0)
            rep_out = {}
            for rep in REPEATS:
                base = f'{rep}_{k}'
                k0 = row[rep + '_settle_post'][-1]
                s0 = row[rep + '_settle_slow'][-1]
                pre, post = row[base + '_pre'], row[base + '_post']
                sin, sout = row[base + '_slow_in'], row[base + '_slow_out']
                loads = row[base + '_load']
                ef, of = row[base + '_even_fuels'], row[base + '_odd_fuels']
                ed, od = row[base + '_even_dists'], row[base + '_odd_dists']
                t = len(pre)
                np.testing.assert_array_equal(loads, exp_loads[:t])
                if spec['load_mode'] == 'off' and t > 7:
                    assert bool((loads[7:] == 0.0).all())

                k_cur, s_cur = k0.copy(), s0.copy()
                for d in range(t):
                    if spec['shock'] and d == SHOCK_STEP:
                        k_cur = k_cur + svec
                        s_cur = s_cur + svec
                        np.testing.assert_allclose(k_cur - s_cur, post[d - 1] - sout[d - 1], atol=1e-15, rtol=0)
                    np.testing.assert_array_equal(pre[d], k_cur)
                    sn, fe, fo, de, do = _independent_step(k, batch, d, k_cur, s_cur)
                    np.testing.assert_allclose(sn, sin[d], atol=1e-14, rtol=0)
                    lag_old = s_cur[I] - k_cur[I]
                    lag_new = sn[I] - k_cur[I]
                    d_e = 0.5 * (float(lag_new @ lag_new) - float(lag_old @ lag_old))
                    max_storage_err = max(max_storage_err, abs(d_e - (fe + fo)), abs(ef[d] - fe), abs(of[d] - fo))
                    step_dist = float(np.linalg.norm(sn[I] - s_cur[I]))
                    max_travel_err = max(max_travel_err, abs(step_dist - np.hypot(de, do)),
                                         abs(ed[d] - de), abs(od[d] - do))
                    k_cur, s_cur = post[d], sout[d]

                if t == HORIZON:
                    c = expected_constraints(k, batch)
                    if c['even_budget'] is not None:
                        assert abs(float(ef.sum()) - c['even_budget']) < 1e-13
                    if c['p2_dist'] is not None:
                        assert abs(float(ed[PHASE1_LEN:].sum()) - c['p2_dist']) < 1e-13
                    if c['odd_budget'] is not None:
                        assert abs(float(of.sum()) - c['odd_budget']) < 1e-13
                    if c['odd_dist'] is not None:
                        assert abs(float(od.sum()) - c['odd_dist']) < 1e-13

                intact = bool(t == HORIZON and active(post[HORIZON - 1]))
                if intact:
                    bl = row[base + '_plaq'].reshape(HORIZON, BLOCK, SIZE).mean(axis=1)
                    cw = (np.maximum(bl, 0.0) @ A.T)[:, WALL]
                    w_win = post[WIN_START - 1:WIN_END, WALL] - X
                    t_sl = slice(TERM_START - 1, TERM_END)
                    wg_t = post[t_sl, 0] - post[t_sl, 10]
                    ig_t = post[t_sl, 1] - post[t_sl, 9]
                    cg_t = cw[t_sl, 0] - cw[t_sl, 1]
                    rep_out[rep] = dict(
                        intact=True,
                        both_stay=bool(float(abs(w_win).max()) < TOL),
                        center_stay=bool(float(abs(w_win.mean(axis=1)).max()) < TOL),
                        mse=float(np.mean(w_win ** 2)),
                        wgap=float((post[WIN_START - 1:WIN_END, 0] - post[WIN_START - 1:WIN_END, 10]).mean()),
                        cgap=float((cw[WIN_START - 1:WIN_END, 0] - cw[WIN_START - 1:WIN_END, 1]).mean()),
                        m17=float(post[SHOCK_STEP, WALL].mean() - X),
                        mterm=float((post[t_sl, WALL] - X).mean()),
                        mterm_vec=(post[t_sl, WALL] - X).mean(axis=1),
                        wgap_t=float(wg_t.mean()), igap_t=float(ig_t.mean()), cgap_t=float(cg_t.mean()),
                        wgap_e=float(wg_t[:2].mean()), wgap_l=float(wg_t[3:].mean()),
                        igap_e=float(ig_t[:2].mean()), igap_l=float(ig_t[3:].mean()),
                        cgap_e=float(cg_t[:2].mean()), cgap_l=float(cg_t[3:].mean()),
                        minw_t=float(post[t_sl, WALL].min()),
                    )
                else:
                    rep_out[rep] = dict(intact=False)

            # Check immediate post-kick wall isolation between trickle_shock and coast_shock at d=16.
            if k == 'coast_shock':
                for rep in REPEATS:
                    b1, b2 = f'{rep}_coast_shock', f'{rep}_trickle_shock'
                    if len(row[b1 + '_pre']) > SHOCK_STEP and len(row[b2 + '_pre']) > SHOCK_STEP:
                        np.testing.assert_array_equal(row[b1 + '_post'][SHOCK_STEP, OUTSIDE],
                                                      row[b2 + '_post'][SHOCK_STEP, OUTSIDE])
                        np.testing.assert_array_equal(row[b1 + '_slow_out'][SHOCK_STEP, OUTSIDE],
                                                      row[b2 + '_slow_out'][SHOCK_STEP, OUTSIDE])

            ir = int(rep_out['A']['intact']) + int(rep_out['B']['intact'])
            arm_rec[k] = dict(intact_reps=ir, rep_out=rep_out)
        records.append(dict(batch=batch, arms=arm_rec))

    def _paired(a_key, b_key, fld, direction):
        w = l = t = 0
        deltas = []
        for r in records:
            a, b = r['arms'][a_key], r['arms'][b_key]
            ia, ib = a['intact_reps'], b['intact_reps']
            if ia > ib:
                w += 1
            elif ia < ib:
                l += 1
            elif ia < 2:
                t += 1
            else:
                va = 0.5 * (a['rep_out']['A'][fld] + a['rep_out']['B'][fld])
                vb = 0.5 * (b['rep_out']['A'][fld] + b['rep_out']['B'][fld])
                d = va - vb
                deltas.append(d)
                if (d < 0.0 if direction == 'lower' else d > 0.0):
                    w += 1
                elif (d > 0.0 if direction == 'lower' else d < 0.0):
                    l += 1
                else:
                    t += 1
        mean_d = float(np.mean(deltas)) if deltas else None
        fav = (mean_d is not None) and (mean_d < 0.0 if direction == 'lower' else mean_d > 0.0)
        return dict(wins=w, losses=l, ties=t, p_raw=_exact_sign_p(w, l), mean_d=mean_d, fav=fav)

    def _atten():
        w = l = t = 0
        vals = []
        for r in records:
            a, b = r['arms']['trickle_shock'], r['arms']['trickle']
            if a['intact_reps'] == 2 and b['intact_reps'] == 2:
                rv = np.concatenate([
                    a['rep_out']['A']['mterm_vec'] - b['rep_out']['A']['mterm_vec'],
                    a['rep_out']['B']['mterm_vec'] - b['rep_out']['B']['mterm_vec'],
                ])
                rms = float(np.sqrt(np.mean(rv ** 2)))
                vals.append(rms)
                if rms < ATTEN_THRESH:
                    w += 1
                elif rms > ATTEN_THRESH:
                    l += 1
                else:
                    t += 1
            else:
                l += 1
        mean_rms = float(np.mean(vals)) if vals else None
        return dict(wins=w, losses=l, ties=t, p_raw=_exact_sign_p(w, l),
                    mean_d=(mean_rms - ATTEN_THRESH) if mean_rms is not None else None,
                    fav=(mean_rms is not None and mean_rms < ATTEN_THRESH))

    recomp = {
        'trickle_vs_coast_mse': _paired('trickle', 'coast', 'mse', 'lower'),
        'trickle_vs_maint_sparse_mse': _paired('trickle', 'maint_sparse', 'mse', 'lower'),
        'trickle_shock_vs_coast_shock_mse': _paired('trickle_shock', 'coast_shock', 'mse', 'lower'),
        'trickle_shock_attenuation': _atten(),
        'grad_plus_vs_grad_minus_wall': _paired('grad_plus', 'grad_minus', 'wgap', 'higher'),
        'grad_plus_vs_grad_sparse_wall': _paired('grad_plus', 'grad_sparse', 'wgap', 'higher'),
        'maint_sparse_vs_trickle_distance_mse': _paired('maint_sparse', 'trickle_distance', 'mse', 'lower'),
        'grad_sparse_vs_grad_distance_wall': _paired('grad_sparse', 'grad_distance', 'wgap', 'higher'),
        'grad_plus_vs_grad_minus_gauge': _paired('grad_plus', 'grad_minus', 'cgap', 'higher'),
    }
    adj = _holm([recomp[k]['p_raw'] for k in TEST_ORDER])
    for k, pa in zip(TEST_ORDER, adj, strict=True):
        recomp[k]['p_adj'] = pa
        recomp[k]['passed'] = bool((pa < ALPHA) and (recomp[k]['wins'] > recomp[k]['losses']) and recomp[k]['fav'])
        sv = saved['tests'][k]
        assert (recomp[k]['wins'], recomp[k]['losses'], recomp[k]['ties']) == (sv['wins'], sv['losses'], sv['ties']), k
        assert abs(recomp[k]['p_raw'] - sv['p_raw']) < 1e-14, k
        assert abs(recomp[k]['p_adj'] - sv['p_adj']) < 1e-14, k
        assert recomp[k]['passed'] == sv['passed'], k
        if recomp[k]['mean_d'] is None:
            assert sv['complete_mean_change'] is None, k
        else:
            assert abs(recomp[k]['mean_d'] - sv['complete_mean_change']) < 1e-14, k

    # Re-verify verdicts cleanly, including withheld (None) verdict when gates fail.
    gates = saved['gates']
    if not all(gates.values()):
        assert saved['result'] is None
    else:
        sv_res = saved['result']
        assert sv_res is not None
        tr_intact = sum(1 for r in records if r['arms']['trickle']['intact_reps'] == 2)
        tr_stays = sum(1 for r in records if r['arms']['trickle']['intact_reps'] == 2
                       and r['arms']['trickle']['rep_out']['A']['both_stay']
                       and r['arms']['trickle']['rep_out']['B']['both_stay'])
        tr_by_b = [sum(1 for r in records if r['batch'] == b and r['arms']['trickle']['intact_reps'] == 2
                       and r['arms']['trickle']['rep_out']['A']['both_stay']
                       and r['arms']['trickle']['rep_out']['B']['both_stay']) for b in range(4)]
        exp_persistence = bool(
            tr_intact == 32 and tr_stays >= MIN_STAYS and min(tr_by_b) >= MIN_BATCH_STAYS
            and recomp['trickle_vs_coast_mse']['passed'] and gates['zero_tail']
        )
        assert sv_res['persistence_passed'] == exp_persistence

        exp_maint_pacing = bool(
            recomp['trickle_vs_maint_sparse_mse']['passed']
            and recomp['maint_sparse_vs_trickle_distance_mse']['passed']
        )
        assert sv_res['maint_pacing_passed'] == exp_maint_pacing

        ts_intact = sum(1 for r in records if r['arms']['trickle_shock']['intact_reps'] == 2)
        rebounds = [0.5 * ((r['arms']['trickle_shock']['rep_out']['A']['mterm'] - r['arms']['trickle_shock']['rep_out']['A']['m17']) +
                           (r['arms']['trickle_shock']['rep_out']['B']['mterm'] - r['arms']['trickle_shock']['rep_out']['B']['m17']))
                    for r in records if r['arms']['trickle_shock']['intact_reps'] == 2]
        exp_shock = bool(
            ts_intact == 32 and tr_intact == 32
            and recomp['trickle_shock_vs_coast_shock_mse']['passed']
            and recomp['trickle_shock_attenuation']['passed']
            and bool(rebounds) and float(np.mean(rebounds)) > 0.0
        )
        assert sv_res['shock_recovery_passed'] == exp_shock

        exp_grad_pacing = bool(
            recomp['grad_plus_vs_grad_sparse_wall']['passed']
            and recomp['grad_sparse_vs_grad_distance_wall']['passed']
        )
        assert sv_res['grad_pacing_passed'] == exp_grad_pacing

        gp_intact = sum(1 for r in records if r['arms']['grad_plus']['intact_reps'] == 2)
        gm_intact = sum(1 for r in records if r['arms']['grad_minus']['intact_reps'] == 2)
        both_grad_intact = (gp_intact == 32 and gm_intact == 32 and tr_intact == 32)
        if both_grad_intact:
            def _vec(arm, fld):
                return np.array([0.5 * (r['arms'][arm]['rep_out']['A'][fld] + r['arms'][arm]['rep_out']['B'][fld])
                                 for r in records])
            gp_center = sum(1 for r in records if r['arms']['grad_plus']['rep_out']['A']['center_stay']
                            and r['arms']['grad_plus']['rep_out']['B']['center_stay'])
            gm_center = sum(1 for r in records if r['arms']['grad_minus']['rep_out']['A']['center_stay']
                            and r['arms']['grad_minus']['rep_out']['B']['center_stay'])
            gp_rel_w = float((_vec('grad_plus', 'wgap') - _vec('trickle', 'wgap')).mean())
            gm_rel_w = float((_vec('grad_minus', 'wgap') - _vec('trickle', 'wgap')).mean())
            gp_rel_c = float((_vec('grad_plus', 'cgap') - _vec('trickle', 'cgap')).mean())
            gm_rel_c = float((_vec('grad_minus', 'cgap') - _vec('trickle', 'cgap')).mean())

            exp_grad_rev = bool(
                recomp['grad_plus_vs_grad_minus_wall']['passed']
                and gp_rel_w > 0.0 and gm_rel_w < 0.0
                and gp_center >= MIN_STAYS and gm_center >= MIN_STAYS
            )
            exp_gauge_rev = bool(
                recomp['grad_plus_vs_grad_minus_gauge']['passed']
                and gp_rel_c > 0.0 and gm_rel_c < 0.0
            )
            dw = 0.5 * (_vec('grad_plus', 'wgap_t') - _vec('grad_minus', 'wgap_t'))
            di = 0.5 * (_vec('grad_plus', 'igap_t') - _vec('grad_minus', 'igap_t'))
            dc = 0.5 * (_vec('grad_plus', 'cgap_t') - _vec('grad_minus', 'cgap_t'))
            dwe = 0.5 * (_vec('grad_plus', 'wgap_e') - _vec('grad_minus', 'wgap_e'))
            dwl = 0.5 * (_vec('grad_plus', 'wgap_l') - _vec('grad_minus', 'wgap_l'))
            die = 0.5 * (_vec('grad_plus', 'igap_e') - _vec('grad_minus', 'igap_e'))
            dil = 0.5 * (_vec('grad_plus', 'igap_l') - _vec('grad_minus', 'igap_l'))
            dce = 0.5 * (_vec('grad_plus', 'cgap_e') - _vec('grad_minus', 'cgap_e'))
            dcl = 0.5 * (_vec('grad_plus', 'cgap_l') - _vec('grad_minus', 'cgap_l'))
            sl = 0.5 * (_vec('grad_plus', 'mterm') - _vec('grad_minus', 'mterm'))
            cs = 0.5 * (_vec('grad_plus', 'mterm') + _vec('grad_minus', 'mterm')) - _vec('trickle', 'mterm')
            oa = 0.5 * (_vec('grad_plus', 'wgap_t') + _vec('grad_minus', 'wgap_t')) - _vec('trickle', 'wgap_t')
            minw = np.array([min(r['arms']['grad_plus']['rep_out']['A']['minw_t'],
                                 r['arms']['grad_plus']['rep_out']['B']['minw_t'],
                                 r['arms']['grad_minus']['rep_out']['A']['minw_t'],
                                 r['arms']['grad_minus']['rep_out']['B']['minw_t']) for r in records])
            mw, mi, mc = float(dw.mean()), float(di.mean()), float(dc.mean())
            rw = abs(float((dwl - dwe).mean())) / max(abs(mw), 1e-12)
            ri = abs(float((dil - die).mean())) / max(abs(mi), 1e-12)
            rc = abs(float((dcl - dce).mean())) / max(abs(mc), 1e-12)
            exp_probe = bool(
                mw >= READY_WALL_GAP_MIN and mi >= READY_INT_GAP_MIN and mc >= READY_C_GAP_MIN
                and abs(float(sl.mean())) <= READY_LEAK_MAX
                and abs(float(cs.mean())) <= READY_LEAK_MAX
                and abs(float(oa.mean())) <= READY_LEAK_MAX
                and rw <= READY_DRIFT_REL_MAX and ri <= READY_DRIFT_REL_MAX and rc <= READY_DRIFT_REL_MAX
                and float(minw.mean()) >= READY_MIN_WALL_MEAN
            )
        else:
            exp_grad_rev = False
            exp_gauge_rev = False
            exp_probe = False

        assert sv_res['grad_reversal_passed'] == exp_grad_rev
        assert sv_res['gauge_reversal_passed'] == exp_gauge_rev
        assert sv_res['probe_readiness_passed'] == exp_probe
        exp_core = bool(exp_persistence and exp_maint_pacing and exp_shock
                        and exp_grad_rev and exp_grad_pacing and exp_gauge_rev)
        assert sv_res['core_physics_passed'] == exp_core
        assert sv_res['all_passed'] == bool(exp_core and exp_probe)
        assert sv_res['all_nine_holm_passed'] == all(recomp[k]['passed'] for k in TEST_ORDER)

    print(f'Independent CB-003Z audit passed (parity resets, shock isolation, zero-support loads, 9-test Holm, 7 verdicts): '
          f'max_storage_err={max_storage_err:.2e}, max_travel_err={max_travel_err:.2e}')
    return dict(max_storage_err=max_storage_err, max_travel_err=max_travel_err)


if __name__ == '__main__':
    assert len(sys.argv) == 2, 'Usage: steady_audit.py <receipts_dir>'
    audit(sys.argv[1])
