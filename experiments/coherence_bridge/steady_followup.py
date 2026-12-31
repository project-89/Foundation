"""Post-lock physics diagnostics and interactive visual for CB-003Z."""
import json
from pathlib import Path
import sys

import numpy as np

from average_paths import A, BLOCK, N, R, REPEATS, SIZE, WALL
from interior_design import I
from interior_score import X
from steady_control import BRANCH_KEYS, MODEL
from steady_model import HORIZON, SHOCK_STEP, TERM_END, TERM_START, WIN_END, WIN_START
from steady_score import exact_sign_p
from thickness_study import encode, manifest

HERE = Path(__file__).resolve().parent
OUT = HERE / 'receipts/cb-003z'
FOLLOWUP = HERE / 'receipts/followup-003z.json'
TEMPLATE = HERE / 'steady_view.html.in'
VIEW = HERE / 'steady-003z.html'

# Mirror reflection permutation on all 21 slab links:
# horizontal layers 0..10 reflect via 10 - i; vertical interlayer links 11..20 reflect via 31 - i.
MIRROR_21 = np.array([10 - i for i in range(N)] + [31 - i for i in range(N, SIZE)], dtype=int)
assert np.array_equal(MIRROR_21[MIRROR_21], np.arange(SIZE))


def _parity_split(arr):
    """Split array whose last axis has length 21 into (even, odd) under MIRROR_21."""
    rev = arr[..., MIRROR_21]
    return 0.5 * (arr + rev), 0.5 * (arr - rev)


def _se(vec):
    v = np.asarray(vec, dtype=float)
    return float(v.std(ddof=1) / np.sqrt(len(v)))


def _slope_per_step(y_t):
    """OLS slope per update across the last axis of y_t (shape (n, T))."""
    t = np.arange(y_t.shape[1], dtype=float)
    t_c = t - t.mean()
    return (y_t @ t_c) / float(t_c @ t_c)


def derive():
    assert manifest(OUT) == (OUT / 'SHA256SUMS').read_text()
    summary = json.loads((OUT / 'summary.json').read_bytes())

    # Collect per-world (32, 2, 40, ...) raw arrays across all 13 arms.
    k_all = {k: [] for k in BRANCH_KEYS}
    s_all = {k: [] for k in BRANCH_KEYS}
    p_all = {k: [] for k in BRANCH_KEYS}
    c_all = {k: [] for k in BRANCH_KEYS}
    batch_ids = []

    for path in sorted(OUT.glob('world-*.npz')):
        with np.load(path, allow_pickle=False) as f:
            raw = dict(f)
        batch_ids.append(int(raw['case'][3]))
        for k in BRANCH_KEYS:
            kr, sr, pr, cr = [], [], [], []
            for rep in REPEATS:
                base = f'{rep}_{k}'
                post = raw[base + '_post']
                sout = raw[base + '_slow_out']
                blocks = raw[base + '_plaq'].reshape(HORIZON, BLOCK, SIZE).mean(axis=1)
                calign = np.maximum(blocks, 0.0) @ A.T
                kr.append(post)
                sr.append(sout)
                pr.append(blocks)
                cr.append(calign)
            k_all[k].append(np.stack(kr))
            s_all[k].append(np.stack(sr))
            p_all[k].append(np.stack(pr))
            c_all[k].append(np.stack(cr))

    # Pool repeats A, B at preparation level (n = 32 independent preparations): shape (32, 40, 21).
    K = {k: np.stack(v).mean(axis=1) for k, v in k_all.items()}
    S = {k: np.stack(v).mean(axis=1) for k, v in s_all.items()}
    P = {k: np.stack(v).mean(axis=1) for k, v in p_all.items()}
    C = {k: np.stack(v).mean(axis=1) for k, v in c_all.items()}
    n = len(batch_ids)
    assert n == 32

    win = slice(WIN_START - 1, WIN_END)
    term = slice(TERM_START - 1, TERM_END)

    # 1. Executed-policy nonlinear fidelity (batch-specific P forecasts vs observed, n=32 SE).
    fs_mid = K['full_support'][:, :, WALL].mean(axis=2) - X
    sham_mid = K['sham'][:, :, WALL].mean(axis=2) - X
    pred_sham_w = np.array([MODEL['batches'][b]['forecasts']['sham']['mean_21_40'] for b in batch_ids])
    obs_drop_w = (sham_mid - fs_mid)[:, win].mean(axis=1)

    even_fidelity = {}
    for arm in ('sham', 'coast', 'trickle', 'maint_sparse', 'trickle_distance'):
        arm_mid = K[arm][:, :, WALL].mean(axis=2) - X
        obs_err = (arm_mid - fs_mid)[:, win].mean(axis=1)
        obs_t40 = (arm_mid - fs_mid)[:, -1]
        pred_err = np.array([MODEL['batches'][b]['forecasts'][arm]['mean_21_40'] for b in batch_ids])
        pred_t40 = np.array([MODEL['batches'][b]['forecasts'][arm]['t40'] for b in batch_ids])
        obs_lift = obs_err - obs_drop_w
        pred_lift = pred_err - pred_sham_w
        entry = dict(
            obs_rel_fs_21_40=float(obs_err.mean()),
            obs_rel_fs_21_40_se=_se(obs_err),
            pred_21_40=float(pred_err.mean()),
            obs_rel_fs_t40=float(obs_t40.mean()),
            obs_rel_fs_t40_se=_se(obs_t40),
            pred_t40=float(pred_t40.mean()),
        )
        if arm != 'sham':
            ratio = float(obs_lift.mean() / pred_lift.mean())
            ratio_per = obs_lift / pred_lift
            entry.update(
                obs_lift_21_40=float(obs_lift.mean()),
                obs_lift_21_40_se=_se(obs_lift),
                pred_lift_21_40=float(pred_lift.mean()),
                lift_fidelity_vs_linear=ratio,
                lift_fidelity_se=_se(ratio_per),
                drop_cancelled_fraction=float(obs_lift.mean() / (-obs_drop_w.mean())),
            )
        else:
            entry['drop_amplification_vs_linear'] = float(obs_drop_w.mean() / pred_sham_w.mean())
        even_fidelity[arm] = entry

    # Estimate implied steady-state nonlinear trickle boost needed to center walls at t=40.
    tr_drop_t40 = float((K['sham'][:, -1, WALL].mean(axis=1) - K['full_support'][:, -1, WALL].mean(axis=1)).mean())
    tr_lift_t40 = float((K['trickle'][:, -1, WALL].mean(axis=1) - K['sham'][:, -1, WALL].mean(axis=1)).mean())
    tr_cancel_t40 = tr_lift_t40 / (-tr_drop_t40)
    implied_amp_boost = 1.0 / tr_cancel_t40
    implied_b_ss_boost = implied_amp_boost ** 2

    odd_fidelity = {}
    for arm in ('grad_plus', 'grad_minus', 'grad_sparse', 'grad_distance'):
        obs_wgap = (K[arm][:, win, 0] - K[arm][:, win, 10]).mean(axis=1)
        obs_igap = (K[arm][:, win, 1] - K[arm][:, win, 9]).mean(axis=1)
        obs_cgap = (C[arm][:, win, 0] - C[arm][:, win, 10]).mean(axis=1)
        obs_wgap_t = (K[arm][:, term, 0] - K[arm][:, term, 10]).mean(axis=1)
        pred_wgap = float(MODEL['executed_at_j_mean'][arm]['wall_diff_21_40'])
        pred_igap = float(MODEL['executed_at_j_mean'][arm]['int_diff_21_40'])
        pred_wgap_t = float(MODEL['executed_at_j_mean'][arm]['wall_diff_term_36_40'])
        odd_fidelity[arm] = dict(
            obs_wall_gap_21_40=float(obs_wgap.mean()),
            obs_wall_gap_21_40_se=_se(obs_wgap),
            pred_wall_gap_21_40=pred_wgap,
            wall_fidelity_21_40=float(obs_wgap.mean() / pred_wgap),
            obs_wall_gap_36_40=float(obs_wgap_t.mean()),
            obs_wall_gap_36_40_se=_se(obs_wgap_t),
            pred_wall_gap_36_40=pred_wgap_t,
            wall_fidelity_36_40=float(obs_wgap_t.mean() / pred_wgap_t),
            obs_int_gap_21_40=float(obs_igap.mean()),
            obs_int_gap_21_40_se=_se(obs_igap),
            pred_int_gap_21_40=pred_igap,
            int_fidelity_21_40=float(obs_igap.mean() / pred_igap),
            obs_c_gap_21_40=float(obs_cgap.mean()),
            obs_c_gap_21_40_se=_se(obs_cgap),
        )

    # 2. Parity cancellation of first-order mobility softening R'(K_I).
    rp = {arm: R(K[arm][:, win, :N], 1).mean(axis=1) for arm in ('full_support', 'trickle', 'grad_plus', 'grad_minus')}
    rp_fs = rp['full_support'].mean(axis=0)
    rp_tr = rp['trickle'].mean(axis=0)
    rp_gp = rp['grad_plus'].mean(axis=0)
    rp_gm = rp['grad_minus'].mean(axis=0)
    mobility_softening = dict(
        full_support_int_mean=float(rp_fs[I].mean()),
        trickle_int_mean=float(rp_tr[I].mean()),
        trickle_vs_fs_rel=float((rp_tr[I].mean() - rp_fs[I].mean()) / rp_fs[I].mean()),
        grad_plus_left_layer1_rel=float((rp_gp[1] - rp_tr[1]) / rp_tr[1]),
        grad_plus_right_layer9_rel=float((rp_gp[9] - rp_tr[9]) / rp_tr[9]),
        grad_minus_left_layer1_rel=float((rp_gm[1] - rp_tr[1]) / rp_tr[1]),
        grad_minus_right_layer9_rel=float((rp_gm[9] - rp_tr[9]) / rp_tr[9]),
        mean_odd_dR_cancellation=float(((rp_gp[I] + rp_gm[I]) / 2.0 - rp_tr[I]).mean() / rp_tr[I].mean()),
        layer_rp_trickle=rp_tr.tolist(),
        layer_rp_grad_plus=rp_gp.tolist(),
        layer_rp_grad_minus=rp_gm.tolist(),
    )

    # 3. Full 21-link parity decomposition of D_Y = (Y_+ - Y_-)/2 and C_Y = (Y_+ + Y_-)/2 - Y_trickle.
    parity_profiles = {}
    for wname, wsl in (('win_21_40', win), ('term_36_40', term)):
        wout = {}
        for yname, Y in (('K', K), ('S', S), ('c', C), ('p', P)):
            d_y = 0.5 * (Y['grad_plus'][:, wsl, :] - Y['grad_minus'][:, wsl, :]).mean(axis=1)   # (32, 21)
            c_y = (0.5 * (Y['grad_plus'][:, wsl, :] + Y['grad_minus'][:, wsl, :]) - Y['trickle'][:, wsl, :]).mean(axis=1)
            d_even, d_odd = _parity_split(d_y)
            c_even, c_odd = _parity_split(c_y)
            wout[yname] = dict(
                D_odd_mean=d_odd.mean(axis=0).tolist(),
                D_odd_se=[_se(d_odd[:, i]) for i in range(SIZE)],
                D_even_leak_mean=d_even.mean(axis=0).tolist(),
                D_even_leak_se=[_se(d_even[:, i]) for i in range(SIZE)],
                C_even_shift_mean=c_even.mean(axis=0).tolist(),
                C_even_shift_se=[_se(c_even[:, i]) for i in range(SIZE)],
                C_odd_asym_mean=c_odd.mean(axis=0).tolist(),
                C_odd_asym_se=[_se(c_odd[:, i]) for i in range(SIZE)],
                D_odd_horiz_l1_l9=float((d_odd[:, 1] - d_odd[:, 9]).mean()),
                D_odd_wall_l0_l10=float((d_odd[:, 0] - d_odd[:, 10]).mean()),
                D_even_max_abs_horiz=float(np.abs(d_even.mean(axis=0)[:N]).max()),
                C_even_wall_mean=float(c_even[:, WALL].mean()),
                C_odd_max_abs_horiz=float(np.abs(c_odd.mean(axis=0)[:N]).max()),
            )
        parity_profiles[wname] = wout

    # 4. Differential shock restoration r_a(t) = m_{a,shock}(t) - m_a(t) across t=17..40.
    shock_curves = {}
    for pname, sk, bk in (('trickle', 'trickle_shock', 'trickle'),
                          ('coast', 'coast_shock', 'coast'),
                          ('full_support', 'full_support_shock', 'full_support')):
        r_mat = (K[sk][:, :, WALL].mean(axis=2) - K[bk][:, :, WALL].mean(axis=2))  # (32, 40)
        r_term = r_mat[:, term].mean(axis=1)
        r_t17 = r_mat[:, SHOCK_STEP]
        shock_curves[pname] = dict(
            curve_mean=r_mat.mean(axis=0).tolist(),
            t17_mean=float(r_t17.mean()),
            t17_se=_se(r_t17),
            term_36_40_mean=float(r_term.mean()),
            term_36_40_se=_se(r_term),
            attenuation_36_40_vs_kick=float(1.0 - abs(r_term.mean()) / 0.020),
            per_world_term_mean=r_term,
        )

    def _pair_diff(a_vec, b_vec):
        d = a_vec - b_vec
        w = int((np.abs(a_vec) < np.abs(b_vec)).sum())
        l = int((np.abs(a_vec) > np.abs(b_vec)).sum())
        return dict(mean_diff=float(d.mean()), se=_se(d), smaller_abs_wins=w, losses=l, p_two_sided=exact_sign_p(w, l))

    shock_diff_restoration = dict(
        trickle_vs_coast=_pair_diff(shock_curves['trickle']['per_world_term_mean'],
                                    shock_curves['coast']['per_world_term_mean']),
        trickle_vs_full_support=_pair_diff(shock_curves['trickle']['per_world_term_mean'],
                                           shock_curves['full_support']['per_world_term_mean']),
        coast_vs_full_support=_pair_diff(shock_curves['coast']['per_world_term_mean'],
                                         shock_curves['full_support']['per_world_term_mean']),
    )
    for pname in shock_curves:
        del shock_curves[pname]['per_world_term_mean']

    # 5. Temporal stationarity across full t=21..40 vs prespecified terminal t=36..40.
    d_k_wall_t = 0.5 * ((K['grad_plus'][:, :, 0] - K['grad_plus'][:, :, 10]) -
                        (K['grad_minus'][:, :, 0] - K['grad_minus'][:, :, 10]))
    d_k_int_t = 0.5 * ((K['grad_plus'][:, :, 1] - K['grad_plus'][:, :, 9]) -
                       (K['grad_minus'][:, :, 1] - K['grad_minus'][:, :, 9]))
    d_c_wall_t = 0.5 * ((C['grad_plus'][:, :, 0] - C['grad_plus'][:, :, 10]) -
                        (C['grad_minus'][:, :, 0] - C['grad_minus'][:, :, 10]))
    tr_wall_t = K['trickle'][:, :, WALL].mean(axis=2) - X

    def _stab_stats(mat, s0, s1):
        sub = mat[:, s0:s1]
        half = (s1 - s0) // 2
        early = sub[:, :half].mean(axis=1)
        late = sub[:, -half:].mean(axis=1)
        delta = late - early
        slopes = _slope_per_step(sub)
        m_val = float(sub.mean())
        return dict(
            mean=m_val, se=_se(sub.mean(axis=1)),
            early_mean=float(early.mean()), late_mean=float(late.mean()),
            delta_late_minus_early=float(delta.mean()), delta_se=_se(delta),
            rel_change=float(abs(delta.mean()) / max(abs(m_val), 1e-12)),
            slope_per_step=float(slopes.mean()), slope_se=_se(slopes),
            curve_min=float(sub.mean(axis=0).min()), curve_max=float(sub.mean(axis=0).max()),
        )

    stationarity = dict(
        win_21_40=dict(
            D_K_wall=_stab_stats(d_k_wall_t, 20, 40),
            D_K_int=_stab_stats(d_k_int_t, 20, 40),
            D_c_wall=_stab_stats(d_c_wall_t, 20, 40),
            trickle_wall_mid=_stab_stats(tr_wall_t, 20, 40),
        ),
        term_36_40=dict(
            D_K_wall=_stab_stats(d_k_wall_t, 35, 40),
            D_K_int=_stab_stats(d_k_int_t, 35, 40),
            D_c_wall=_stab_stats(d_c_wall_t, 35, 40),
            trickle_wall_mid=_stab_stats(tr_wall_t, 35, 40),
        ),
    )

    # 6. Trajectory curves for interactive visual.
    curves = {}
    for arm in BRANCH_KEYS:
        wm = (K[arm][:, :, WALL].mean(axis=2) - X).mean(axis=0)
        wd = (K[arm][:, :, 0] - K[arm][:, :, 10]).mean(axis=0)
        ig = (K[arm][:, :, 1] - K[arm][:, :, 9]).mean(axis=0)
        cg = (C[arm][:, :, 0] - C[arm][:, :, 10]).mean(axis=0)
        curves[arm] = dict(
            wall_mid=[round(float(v), 6) for v in wm],
            wall_gap=[round(float(v), 6) for v in wd],
            int_gap=[round(float(v), 6) for v in ig],
            c_gap=[round(float(v), 6) for v in cg],
        )

    out = dict(
        summary_verdicts=summary['result'],
        tests={k: {f: summary['tests'][k][f] for f in ('wins', 'losses', 'ties', 'p_raw', 'p_adj', 'passed', 'complete_mean_change')}
               for k in summary['tests']},
        probe_readiness=summary['probe_readiness'],
        even_fidelity=even_fidelity,
        implied_nonlinear_trickle=dict(
            sham_drop_t40=tr_drop_t40,
            trickle_lift_t40=tr_lift_t40,
            cancel_fraction_t40=tr_cancel_t40,
            implied_amp_boost=implied_amp_boost,
            implied_b_ss_boost=implied_b_ss_boost,
            implied_b_ss_high=float(MODEL['b_ss_high'] * implied_b_ss_boost),
            fraction_of_y_ramp_rate=float((MODEL['b_ss_high'] * implied_b_ss_boost) / (MODEL['b_ramp_ref'] / 16.0)),
        ),
        odd_fidelity=odd_fidelity,
        mobility_softening=mobility_softening,
        parity_profiles=parity_profiles,
        shock_curves=shock_curves,
        shock_diff_restoration=shock_diff_restoration,
        stationarity=stationarity,
        arms_compact={k: {f: summary['arms'][k][f] for f in (
            'intact_worlds', 'both_stay_worlds', 'center_stay_worlds',
            'warn_90_win_reps', 'warn_90_term_reps', 'mse_21_40', 'mean_err_21_40',
            'wall_mean_t40', 'wall_gap_21_40', 'wall_gap_36_40', 'int_gap_21_40',
            'int_gap_36_40', 'c_gap_21_40', 'c_gap_36_40', 'mean_even_fuel',
            'mean_phase2_even_fuel', 'mean_odd_fuel', 'mean_phase2_even_distance',
            'mean_odd_distance', 'mean_dissipation', 'mean_partner_loss',
            'mean_rate_work', 'max_peak_lag_win'
        )} for k in BRANCH_KEYS},
        curves=curves,
    )
    return out


def render(data):
    if TEMPLATE.exists():
        html = TEMPLATE.read_text().replace('__DATA__', json.dumps(data, separators=(',', ':')))
        VIEW.write_text(html)


if __name__ == '__main__':
    data = derive()
    FOLLOWUP.write_bytes(encode(data))
    render(data)
    print('Wrote', FOLLOWUP.name, 'and' if TEMPLATE.exists() else '(template pending)', VIEW.name if TEMPLATE.exists() else '')
    print('\n--- Even Fidelity (t=21..40) ---')
    for a, v in data['even_fidelity'].items():
        extra = f" fid={v['lift_fidelity_vs_linear']*100:.1f}%±{v['lift_fidelity_se']*100:.1f}% cancel={v['drop_cancelled_fraction']*100:.1f}%" if 'lift_fidelity_vs_linear' in v else f" amp={v['drop_amplification_vs_linear']:.3f}x"
        print(f"  {a:17s}: obs={v['obs_rel_fs_21_40']:+.5f}±{v['obs_rel_fs_21_40_se']:.5f} (pred={v['pred_21_40']:+.5f}) t40={v['obs_rel_fs_t40']:+.5f}{extra}")
    imp = data['implied_nonlinear_trickle']
    print(f"  Implied nonlinear steady b_ss_high: {imp['implied_b_ss_high']:.6f}/step ({imp['implied_b_ss_boost']:.2f}x linear, {imp['fraction_of_y_ramp_rate']*100:.1f}% of Y ramp rate)")
    print('\n--- Odd Fidelity & Parity Cancellation ---')
    for a, v in data['odd_fidelity'].items():
        print(f"  {a:15s}: gap21..40={v['obs_wall_gap_21_40']:+.5f}±{v['obs_wall_gap_21_40_se']:.5f} (fid={v['wall_fidelity_21_40']*100:.1f}%) "
              f"gap36..40={v['obs_wall_gap_36_40']:+.5f} (fid={v['wall_fidelity_36_40']*100:.1f}%) "
              f"igap={v['obs_int_gap_21_40']:+.5f} (fid={v['int_fidelity_21_40']*100:.1f}%) cgap={v['obs_c_gap_21_40']:+.5f}")
    ms = data['mobility_softening']
    print(f"  R'(K_I) softening: trickle vs fs = {ms['trickle_vs_fs_rel']*100:+.2f}%; "
          f"grad_plus L1={ms['grad_plus_left_layer1_rel']*100:+.2f}%, L9={ms['grad_plus_right_layer9_rel']*100:+.2f}%; "
          f"residual mean shift={ms['mean_odd_dR_cancellation']*100:+.2f}%")
    print('\n--- Differential Shock Restoration (r_a = shock - unshocked, t=36..40) ---')
    for p, v in data['shock_curves'].items():
        print(f"  {p:13s}: t17={v['t17_mean']:+.5f}±{v['t17_se']:.5f} -> t36..40={v['term_36_40_mean']:+.5f}±{v['term_36_40_se']:.5f} (attenuated {v['attenuation_36_40_vs_kick']*100:.1f}%)")
    for k, v in data['shock_diff_restoration'].items():
        print(f"  {k:25s}: diff={v['mean_diff']:+.5f}±{v['se']:.5f} smaller_abs={v['smaller_abs_wins']}-{v['losses']} p={v['p_two_sided']:.4f}")
    print('\n--- Terminal (36..40) vs Full (21..40) Parity Profiles (K & c) ---')
    for wn in ('win_21_40', 'term_36_40'):
        pk = data['parity_profiles'][wn]['K']
        pc = data['parity_profiles'][wn]['c']
        print(f"  [{wn}] D_K_wall={pk['D_odd_wall_l0_l10']:+.5f} D_K_int={pk['D_odd_horiz_l1_l9']:+.5f} "
              f"max|D_even_leak|={pk['D_even_max_abs_horiz']:.5f} C_even_wall={pk['C_even_wall_mean']:+.5f} "
              f"D_c_wall={pc['D_odd_wall_l0_l10']:+.5f} D_c_int={pc['D_odd_horiz_l1_l9']:+.5f}")
    print('\n--- Stationarity (21..40 vs 36..40) ---')
    for wn in ('win_21_40', 'term_36_40'):
        st = data['stationarity'][wn]
        print(f"  [{wn}] D_K_wall rel={st['D_K_wall']['rel_change']*100:.2f}%, "
              f"D_K_int rel={st['D_K_int']['rel_change']*100:.2f}%, "
              f"D_c_wall rel={st['D_c_wall']['rel_change']*100:.2f}%, "
              f"trickle_mid delta={st['trickle_wall_mid']['delta_late_minus_early']:+.5f}")
