"""CB-003Z. Survival-first paired 9-test Holm scoring, 7 independent verdicts, and CB-004 readiness."""
from math import comb

import numpy as np

from average_paths import A, BLOCK, REPEATS, SIZE, WALL, active
from interior_score import TOL, X
from steady_control import BRANCH_KEYS
from steady_model import HORIZON, PUSH, SHOCK_STEP, TARGET_GRAD, TERM_END, TERM_START, WIN_END, WIN_START

ALPHA = 0.05
MIN_STAYS = 24
MIN_BATCH_STAYS = 4
WARN_FLOOR = 0.90
ATTEN_THRESH = float(PUSH)  # 0.020 kick magnitude

# Prespecified CB-004 terminal-window (t=36..40) probe-readiness thresholds.
READY_WALL_GAP_MIN = 0.030   # >= 75% of 0.040 target wall gap
READY_INT_GAP_MIN = 0.080    # >= ~68% of steady-state 0.1183 interior gap
READY_C_GAP_MIN = 0.0030     # >= ~66% of steady-state 0.00455 gauge gap
READY_LEAK_MAX = 0.005       # <= 0.005 even-odd leakage & residual asymmetry
READY_DRIFT_REL_MAX = 0.10   # <= 10% relative change across terminal window (36..37 vs 39..40)
READY_MIN_WALL_MEAN = 0.91   # comfortable margin above 0.90 warning floor

TEST_ORDER = (
    'trickle_vs_coast_mse',
    'trickle_vs_maint_sparse_mse',
    'trickle_shock_vs_coast_shock_mse',
    'trickle_shock_attenuation',
    'grad_plus_vs_grad_minus_wall',
    'grad_plus_vs_grad_sparse_wall',
    'maint_sparse_vs_trickle_distance_mse',
    'grad_sparse_vs_grad_distance_wall',
    'grad_plus_vs_grad_minus_gauge',
)


def exact_sign_p(wins, losses):
    """Two-sided exact binomial sign-test p-value excluding ties (p=1 if n_eff=0)."""
    n_eff = int(wins) + int(losses)
    if n_eff == 0:
        return 1.0
    k = min(int(wins), int(losses))
    tail = sum(comb(n_eff, j) for j in range(k + 1)) / (2 ** n_eff)
    return float(min(1.0, 2.0 * tail))


def holm_adjust(p_values):
    """Step-down Holm-Bonferroni familywise adjustment."""
    m = len(p_values)
    order = sorted(range(m), key=lambda i: p_values[i])
    adjusted = [0.0] * m
    running = 0.0
    for rank, idx in enumerate(order):
        val = (m - rank) * p_values[idx]
        running = max(running, val)
        adjusted[idx] = float(min(1.0, running))
    return adjusted


def _repeat_metrics(row, rep, branch_key):
    base = f'{rep}_{branch_key}'
    post = row[base + '_post']
    t = len(post)
    intact_40 = bool(t == HORIZON and active(post[HORIZON - 1]))
    exit_info = row[base + '_exit_info'].tolist()
    min_wall_all = float(post[:, WALL].min())
    warn_90_all = bool(min_wall_all < WARN_FLOOR)
    warn_90_win = (bool(post[WIN_START - 1:min(t, WIN_END), WALL].min() < WARN_FLOOR)
                   if t >= WIN_START else None)
    warn_90_term = (bool(post[TERM_START - 1:min(t, TERM_END), WALL].min() < WARN_FLOOR)
                    if t >= TERM_START else None)

    if not intact_40:
        return dict(
            updates=t, intact_40=False,
            lower_detach=int(exit_info[1]), upper_violation=int(exit_info[2]),
            shock_exit=int(exit_info[3]),
            min_wall_all=min_wall_all, warn_90_all=warn_90_all,
            warn_90_win=warn_90_win, warn_90_term=warn_90_term,
            both_stay=False, center_stay=False,
            mse_21_40=None, mean_err_21_40=None, max_abs_err_21_40=None,
            wall_gap_21_40=None, int_gap_21_40=None, c_gap_21_40=None,
            wall_mean_t17=None, wall_mean_36_40=None, wall_mean_t40=None,
            wall_gap_36_40=None, int_gap_36_40=None, c_gap_36_40=None,
            wall_gap_36_37=None, wall_gap_39_40=None,
            int_gap_36_37=None, int_gap_39_40=None,
            c_gap_36_37=None, c_gap_39_40=None,
            min_wall_36_40=None, term_wall_mid_vec=None,
        )

    blocks = row[base + '_plaq'].reshape(HORIZON, BLOCK, SIZE).mean(axis=1)
    c_wall = (np.maximum(blocks, 0.0) @ A.T)[:, WALL]

    w_win = post[WIN_START - 1:WIN_END, WALL] - X
    w_mid_win = w_win.mean(axis=1)
    wg_win = post[WIN_START - 1:WIN_END, 0] - post[WIN_START - 1:WIN_END, 10]
    ig_win = post[WIN_START - 1:WIN_END, 1] - post[WIN_START - 1:WIN_END, 9]
    cg_win = c_wall[WIN_START - 1:WIN_END, 0] - c_wall[WIN_START - 1:WIN_END, 1]

    t_sl = slice(TERM_START - 1, TERM_END)
    w_term = post[t_sl, WALL] - X
    wg_term = post[t_sl, 0] - post[t_sl, 10]
    ig_term = post[t_sl, 1] - post[t_sl, 9]
    cg_term = c_wall[t_sl, 0] - c_wall[t_sl, 1]

    return dict(
        updates=t, intact_40=True,
        lower_detach=0, upper_violation=0, shock_exit=0,
        min_wall_all=min_wall_all, warn_90_all=warn_90_all,
        warn_90_win=warn_90_win, warn_90_term=warn_90_term,
        both_stay=bool(float(abs(w_win).max()) < TOL),
        center_stay=bool(float(abs(w_mid_win).max()) < TOL),
        mse_21_40=float(np.mean(w_win ** 2)),
        mean_err_21_40=float(w_win.mean()),
        max_abs_err_21_40=float(abs(w_win).max()),
        wall_gap_21_40=float(wg_win.mean()),
        int_gap_21_40=float(ig_win.mean()),
        c_gap_21_40=float(cg_win.mean()),
        wall_mean_t17=float(post[SHOCK_STEP, WALL].mean() - X),
        wall_mean_36_40=float(w_term.mean()),
        wall_mean_t40=float(post[HORIZON - 1, WALL].mean() - X),
        wall_gap_36_40=float(wg_term.mean()),
        int_gap_36_40=float(ig_term.mean()),
        c_gap_36_40=float(cg_term.mean()),
        wall_gap_36_37=float(wg_term[:2].mean()),
        wall_gap_39_40=float(wg_term[3:].mean()),
        int_gap_36_37=float(ig_term[:2].mean()),
        int_gap_39_40=float(ig_term[3:].mean()),
        c_gap_36_37=float(cg_term[:2].mean()),
        c_gap_39_40=float(cg_term[3:].mean()),
        min_wall_36_40=float(post[t_sl, WALL].min()),
        term_wall_mid_vec=w_term.mean(axis=1).tolist(),
    )


def world_record(row, ledger_paths):
    """Aggregate one preparation (pooling repeats A and B) across all 13 arms."""
    batch = int(row['case'][3])
    rep_idx = int(row['case'][4])
    j0 = float(row['j'])
    arms = {}
    for k in BRANCH_KEYS:
        ra = _repeat_metrics(row, 'A', k)
        rb = _repeat_metrics(row, 'B', k)
        la = ledger_paths[f'A_{k}']
        lb = ledger_paths[f'B_{k}']
        intact_reps = int(ra['intact_40']) + int(rb['intact_40'])
        intact_40 = intact_reps == 2

        def _pool(field):
            return 0.5 * (ra[field] + rb[field]) if intact_40 else None

        arms[k] = dict(
            intact_reps=intact_reps,
            intact_40=intact_40,
            both_stay=bool(ra['both_stay'] and rb['both_stay']),
            both_stay_reps=int(ra['both_stay']) + int(rb['both_stay']),
            center_stay=bool(ra['center_stay'] and rb['center_stay']),
            center_stay_reps=int(ra['center_stay']) + int(rb['center_stay']),
            warn_90_all_reps=int(ra['warn_90_all']) + int(rb['warn_90_all']),
            warn_90_win_reps=sum(1 for v in (ra['warn_90_win'], rb['warn_90_win']) if v is True),
            unavail_win_reps=sum(1 for v in (ra['warn_90_win'], rb['warn_90_win']) if v is None),
            warn_90_term_reps=sum(1 for v in (ra['warn_90_term'], rb['warn_90_term']) if v is True),
            unavail_term_reps=sum(1 for v in (ra['warn_90_term'], rb['warn_90_term']) if v is None),
            lower_detach_reps=ra['lower_detach'] + rb['lower_detach'],
            upper_viol_reps=ra['upper_violation'] + rb['upper_violation'],
            mse_21_40=_pool('mse_21_40'),
            mean_err_21_40=_pool('mean_err_21_40'),
            wall_gap_21_40=_pool('wall_gap_21_40'),
            int_gap_21_40=_pool('int_gap_21_40'),
            c_gap_21_40=_pool('c_gap_21_40'),
            wall_mean_t17=_pool('wall_mean_t17'),
            wall_mean_36_40=_pool('wall_mean_36_40'),
            wall_mean_t40=_pool('wall_mean_t40'),
            wall_gap_36_40=_pool('wall_gap_36_40'),
            int_gap_36_40=_pool('int_gap_36_40'),
            c_gap_36_40=_pool('c_gap_36_40'),
            wall_gap_36_37=_pool('wall_gap_36_37'),
            wall_gap_39_40=_pool('wall_gap_39_40'),
            int_gap_36_37=_pool('int_gap_36_37'),
            int_gap_39_40=_pool('int_gap_39_40'),
            c_gap_36_37=_pool('c_gap_36_37'),
            c_gap_39_40=_pool('c_gap_39_40'),
            min_wall_36_40=(min(ra['min_wall_36_40'], rb['min_wall_36_40']) if intact_40 else None),
            write_total=0.5 * (la['write_total'] + lb['write_total']),
            even_fuel=0.5 * (la['even_fuel'] + lb['even_fuel']),
            phase2_even_fuel=0.5 * (la['phase2_even_fuel'] + lb['phase2_even_fuel']),
            odd_fuel=0.5 * (la['odd_fuel'] + lb['odd_fuel']),
            even_distance=0.5 * (la['even_distance'] + lb['even_distance']),
            phase2_even_distance=0.5 * (la['phase2_even_distance'] + lb['phase2_even_distance']),
            odd_distance=0.5 * (la['odd_distance'] + lb['odd_distance']),
            euclidean_distance=0.5 * (la['euclidean_distance'] + lb['euclidean_distance']),
            peak_lag_all=max(la['peak_lag_all'], lb['peak_lag_all']),
            peak_lag_win=max(la['peak_lag_win'], lb['peak_lag_win']),
            rate_work=0.5 * (la['rate_work'] + lb['rate_work']),
            dissipation=0.5 * (la['dissipation'] + lb['dissipation']),
            partner_loss=0.5 * (la['partner_loss'] + lb['partner_loss']),
            switch_work=0.5 * (la['switch_work'] + lb['switch_work']),
            shock_source_delta=0.5 * (la['shock_source_delta'] + lb['shock_source_delta']),
            motion_transfer=0.5 * (la['motion_transfer'] + lb['motion_transfer']),
            reps=dict(A=ra, B=rb),
        )

    # Matched shock residuals r_a(t) = m_{a,shock}(t) - m_a(t) over t = 36..40 (pooled across A, B).
    shock_residuals = {}
    for pair_name, sh_key, base_key in (
        ('trickle', 'trickle_shock', 'trickle'),
        ('coast', 'coast_shock', 'coast'),
        ('full_support', 'full_support_shock', 'full_support'),
    ):
        a_sh, a_ba = arms[sh_key], arms[base_key]
        if a_sh['intact_40'] and a_ba['intact_40']:
            res_vecs = []
            for rep in REPEATS:
                v_sh = np.array(a_sh['reps'][rep]['term_wall_mid_vec'])
                v_ba = np.array(a_ba['reps'][rep]['term_wall_mid_vec'])
                res_vecs.append(v_sh - v_ba)
            r_all = np.concatenate(res_vecs)
            shock_residuals[pair_name] = dict(
                intact_pair=True,
                term_rms=float(np.sqrt(np.mean(r_all ** 2))),
                term_mean=float(r_all.mean()),
            )
        else:
            shock_residuals[pair_name] = dict(intact_pair=False, term_rms=None, term_mean=None)

    return dict(batch=batch, rep=rep_idx, j=j0, arms=arms, shock_residuals=shock_residuals)


def paired_test(records, arm_a, arm_b, metric, direction):
    """Survival-first paired comparison on n=32 preparations."""
    assert direction in ('lower', 'higher')
    wins = losses = ties = 0
    survival_wins = survival_losses = 0
    complete_deltas = []
    for rec in records:
        a, b = rec['arms'][arm_a], rec['arms'][arm_b]
        ia, ib = a['intact_reps'], b['intact_reps']
        if ia > ib:
            wins += 1
            survival_wins += 1
        elif ia < ib:
            losses += 1
            survival_losses += 1
        elif ia < 2:
            ties += 1
        else:
            va, vb = float(a[metric]), float(b[metric])
            delta = va - vb
            complete_deltas.append(delta)
            if (delta < 0.0 if direction == 'lower' else delta > 0.0):
                wins += 1
            elif (delta > 0.0 if direction == 'lower' else delta < 0.0):
                losses += 1
            else:
                ties += 1
    p_raw = exact_sign_p(wins, losses)
    complete_mean = float(np.mean(complete_deltas)) if complete_deltas else None
    favorable = (complete_mean is not None) and (
        complete_mean < 0.0 if direction == 'lower' else complete_mean > 0.0
    )
    return dict(
        arm_a=arm_a, arm_b=arm_b, metric=metric, direction=direction,
        wins=wins, losses=losses, ties=ties,
        survival_wins=survival_wins, survival_losses=survival_losses,
        complete_pairs=len(complete_deltas),
        complete_mean_change=complete_mean,
        favorable_mean=favorable,
        p_raw=p_raw,
    )


def attenuation_test(records):
    """Per-preparation exact sign test of terminal residual RMS(t=36..40) < 0.020."""
    wins = losses = ties = 0
    incomplete = 0
    rms_vals, mean_vals = [], []
    for rec in records:
        sr = rec['shock_residuals']['trickle']
        if not sr['intact_pair']:
            losses += 1
            incomplete += 1
        else:
            val = float(sr['term_rms'])
            rms_vals.append(val)
            mean_vals.append(float(sr['term_mean']))
            if val < ATTEN_THRESH:
                wins += 1
            elif val > ATTEN_THRESH:
                losses += 1
            else:
                ties += 1
    p_raw = exact_sign_p(wins, losses)
    mean_rms = float(np.mean(rms_vals)) if rms_vals else None
    mean_res = float(np.mean(mean_vals)) if mean_vals else None
    favorable = (mean_rms is not None) and (mean_rms < ATTEN_THRESH)
    return dict(
        arm_a='trickle_shock - trickle', arm_b=f'threshold<{ATTEN_THRESH:.3f}',
        metric='term_residual_rms_36_40', direction='lower',
        wins=wins, losses=losses, ties=ties,
        incomplete_pairs=incomplete,
        complete_pairs=len(rms_vals),
        complete_mean_rms=mean_rms,
        complete_mean_residual=mean_res,
        complete_mean_change=(mean_rms - ATTEN_THRESH) if mean_rms is not None else None,
        favorable_mean=favorable,
        p_raw=p_raw,
    )


def summarize(records, gates):
    """Produce complete CB-003Z arm table, 9-test Holm family, 7 verdicts, and CB-004 readiness."""
    n = len(records)
    assert n == 32

    arms_out = {}
    for k in BRANCH_KEYS:
        rows = [r['arms'][k] for r in records]
        intact_rows = [r for r in rows if r['intact_40']]
        batches_stay = [sum(1 for r in records if r['batch'] == b and r['arms'][k]['both_stay']) for b in range(4)]

        def _mean(field):
            vals = [r[field] for r in intact_rows if r[field] is not None]
            return float(np.mean(vals)) if vals else None

        arms_out[k] = dict(
            intact_worlds=len(intact_rows),
            intact_reps=sum(r['intact_reps'] for r in rows),
            both_stay_worlds=sum(1 for r in rows if r['both_stay']),
            both_stay_reps=sum(r['both_stay_reps'] for r in rows),
            both_stay_by_batch=batches_stay,
            center_stay_worlds=sum(1 for r in rows if r['center_stay']),
            center_stay_reps=sum(r['center_stay_reps'] for r in rows),
            warn_90_all_reps=sum(r['warn_90_all_reps'] for r in rows),
            warn_90_win_reps=sum(r['warn_90_win_reps'] for r in rows),
            unavail_win_reps=sum(r['unavail_win_reps'] for r in rows),
            warn_90_term_reps=sum(r['warn_90_term_reps'] for r in rows),
            unavail_term_reps=sum(r['unavail_term_reps'] for r in rows),
            lower_detach_reps=sum(r['lower_detach_reps'] for r in rows),
            upper_viol_reps=sum(r['upper_viol_reps'] for r in rows),
            mse_21_40=_mean('mse_21_40'),
            mean_err_21_40=_mean('mean_err_21_40'),
            wall_gap_21_40=_mean('wall_gap_21_40'),
            int_gap_21_40=_mean('int_gap_21_40'),
            c_gap_21_40=_mean('c_gap_21_40'),
            wall_mean_t17=_mean('wall_mean_t17'),
            wall_mean_36_40=_mean('wall_mean_36_40'),
            wall_mean_t40=_mean('wall_mean_t40'),
            wall_gap_36_40=_mean('wall_gap_36_40'),
            int_gap_36_40=_mean('int_gap_36_40'),
            c_gap_36_40=_mean('c_gap_36_40'),
            min_wall_36_40=_mean('min_wall_36_40'),
            mean_write_total=float(np.mean([r['write_total'] for r in rows])),
            mean_even_fuel=float(np.mean([r['even_fuel'] for r in rows])),
            mean_phase2_even_fuel=float(np.mean([r['phase2_even_fuel'] for r in rows])),
            mean_odd_fuel=float(np.mean([r['odd_fuel'] for r in rows])),
            mean_even_distance=float(np.mean([r['even_distance'] for r in rows])),
            mean_phase2_even_distance=float(np.mean([r['phase2_even_distance'] for r in rows])),
            mean_odd_distance=float(np.mean([r['odd_distance'] for r in rows])),
            mean_euclidean_distance=float(np.mean([r['euclidean_distance'] for r in rows])),
            max_peak_lag_all=float(max(r['peak_lag_all'] for r in rows)),
            max_peak_lag_win=float(max(r['peak_lag_win'] for r in rows)),
            mean_rate_work=float(np.mean([r['rate_work'] for r in rows])),
            mean_dissipation=float(np.mean([r['dissipation'] for r in rows])),
            mean_partner_loss=float(np.mean([r['partner_loss'] for r in rows])),
            mean_switch_work=float(np.mean([r['switch_work'] for r in rows])),
            mean_shock_source_delta=float(np.mean([r['shock_source_delta'] for r in rows])),
            mean_motion_transfer=float(np.mean([r['motion_transfer'] for r in rows])),
        )

    # 9-test Holm-Bonferroni confirmatory family.
    tests = {
        'trickle_vs_coast_mse': paired_test(records, 'trickle', 'coast', 'mse_21_40', 'lower'),
        'trickle_vs_maint_sparse_mse': paired_test(records, 'trickle', 'maint_sparse', 'mse_21_40', 'lower'),
        'trickle_shock_vs_coast_shock_mse': paired_test(records, 'trickle_shock', 'coast_shock', 'mse_21_40', 'lower'),
        'trickle_shock_attenuation': attenuation_test(records),
        'grad_plus_vs_grad_minus_wall': paired_test(records, 'grad_plus', 'grad_minus', 'wall_gap_21_40', 'higher'),
        'grad_plus_vs_grad_sparse_wall': paired_test(records, 'grad_plus', 'grad_sparse', 'wall_gap_21_40', 'higher'),
        'maint_sparse_vs_trickle_distance_mse': paired_test(records, 'maint_sparse', 'trickle_distance', 'mse_21_40', 'lower'),
        'grad_sparse_vs_grad_distance_wall': paired_test(records, 'grad_sparse', 'grad_distance', 'wall_gap_21_40', 'higher'),
        'grad_plus_vs_grad_minus_gauge': paired_test(records, 'grad_plus', 'grad_minus', 'c_gap_21_40', 'higher'),
    }
    raw_ps = [tests[k]['p_raw'] for k in TEST_ORDER]
    adj_ps = holm_adjust(raw_ps)
    for k, pa in zip(TEST_ORDER, adj_ps, strict=True):
        t = tests[k]
        t['p_adj'] = pa
        t['passed'] = bool((pa < ALPHA) and (t['wins'] > t['losses']) and t['favorable_mean'])

    # Descriptive shock restoration & differential residual comparison (reported regardless of direction).
    shock_summary = {}
    for pname in ('trickle', 'coast', 'full_support'):
        vals = [r['shock_residuals'][pname] for r in records if r['shock_residuals'][pname]['intact_pair']]
        shock_summary[pname] = dict(
            complete_pairs=len(vals),
            mean_term_rms=float(np.mean([v['term_rms'] for v in vals])) if vals else None,
            mean_term_residual=float(np.mean([v['term_mean'] for v in vals])) if vals else None,
        )
    # Absolute rebound of trickle_shock (late 36..40 minus immediate post-kick t=17).
    rebounds = [
        r['arms']['trickle_shock']['wall_mean_36_40'] - r['arms']['trickle_shock']['wall_mean_t17']
        for r in records if r['arms']['trickle_shock']['intact_40']
    ]
    trickle_abs_rebound = float(np.mean(rebounds)) if rebounds else None
    trickle_rebound_wins = sum(1 for v in rebounds if v > 0.0)
    fs_rebounds = [
        r['arms']['full_support_shock']['wall_mean_36_40'] - r['arms']['full_support_shock']['wall_mean_t17']
        for r in records if r['arms']['full_support_shock']['intact_40']
    ]
    shock_summary['trickle_abs_rebound'] = trickle_abs_rebound
    shock_summary['trickle_abs_rebound_wins'] = trickle_rebound_wins
    shock_summary['full_support_abs_rebound'] = float(np.mean(fs_rebounds)) if fs_rebounds else None

    # Prespecified terminal-window (t=36..40) CB-004 probe readiness metrics.
    both_grad_intact = (arms_out['grad_plus']['intact_worlds'] == n and
                        arms_out['grad_minus']['intact_worlds'] == n and
                        arms_out['trickle']['intact_worlds'] == n)
    if both_grad_intact:
        def _arr(arm, fld):
            return np.array([r['arms'][arm][fld] for r in records], dtype=float)

        d_wall_36_40 = 0.5 * (_arr('grad_plus', 'wall_gap_36_40') - _arr('grad_minus', 'wall_gap_36_40'))
        d_int_36_40 = 0.5 * (_arr('grad_plus', 'int_gap_36_40') - _arr('grad_minus', 'int_gap_36_40'))
        d_c_36_40 = 0.5 * (_arr('grad_plus', 'c_gap_36_40') - _arr('grad_minus', 'c_gap_36_40'))

        d_wall_early = 0.5 * (_arr('grad_plus', 'wall_gap_36_37') - _arr('grad_minus', 'wall_gap_36_37'))
        d_wall_late = 0.5 * (_arr('grad_plus', 'wall_gap_39_40') - _arr('grad_minus', 'wall_gap_39_40'))
        d_int_early = 0.5 * (_arr('grad_plus', 'int_gap_36_37') - _arr('grad_minus', 'int_gap_36_37'))
        d_int_late = 0.5 * (_arr('grad_plus', 'int_gap_39_40') - _arr('grad_minus', 'int_gap_39_40'))
        d_c_early = 0.5 * (_arr('grad_plus', 'c_gap_36_37') - _arr('grad_minus', 'c_gap_36_37'))
        d_c_late = 0.5 * (_arr('grad_plus', 'c_gap_39_40') - _arr('grad_minus', 'c_gap_39_40'))

        sym_leak = 0.5 * (_arr('grad_plus', 'wall_mean_36_40') - _arr('grad_minus', 'wall_mean_36_40'))
        common_shift = 0.5 * (_arr('grad_plus', 'wall_mean_36_40') + _arr('grad_minus', 'wall_mean_36_40')) - _arr('trickle', 'wall_mean_36_40')
        odd_asym = 0.5 * (_arr('grad_plus', 'wall_gap_36_40') + _arr('grad_minus', 'wall_gap_36_40')) - _arr('trickle', 'wall_gap_36_40')
        min_wall_term = np.minimum(_arr('grad_plus', 'min_wall_36_40'), _arr('grad_minus', 'min_wall_36_40'))

        mw = float(d_wall_36_40.mean())
        mi = float(d_int_36_40.mean())
        mc = float(d_c_36_40.mean())
        rw = abs(float((d_wall_late - d_wall_early).mean())) / max(abs(mw), 1e-12)
        ri = abs(float((d_int_late - d_int_early).mean())) / max(abs(mi), 1e-12)
        rc = abs(float((d_c_late - d_c_early).mean())) / max(abs(mc), 1e-12)
        sl = float(sym_leak.mean())
        cs = float(common_shift.mean())
        oa = float(odd_asym.mean())
        minw = float(min_wall_term.mean())

        probe_readiness = dict(
            complete_worlds=n,
            d_wall_gap_36_40=mw,
            d_wall_gap_36_40_se=float(d_wall_36_40.std(ddof=1) / np.sqrt(n)),
            d_int_gap_36_40=mi,
            d_int_gap_36_40_se=float(d_int_36_40.std(ddof=1) / np.sqrt(n)),
            d_c_gap_36_40=mc,
            d_c_gap_36_40_se=float(d_c_36_40.std(ddof=1) / np.sqrt(n)),
            wall_rel_drift_36_40=rw,
            int_rel_drift_36_40=ri,
            c_rel_drift_36_40=rc,
            symmetry_leakage_36_40=sl,
            symmetry_leakage_36_40_se=float(sym_leak.std(ddof=1) / np.sqrt(n)),
            common_shift_36_40=cs,
            common_shift_36_40_se=float(common_shift.std(ddof=1) / np.sqrt(n)),
            odd_asymmetry_36_40=oa,
            odd_asymmetry_36_40_se=float(odd_asym.std(ddof=1) / np.sqrt(n)),
            mean_min_wall_36_40=minw,
            amp_ok=bool(mw >= READY_WALL_GAP_MIN and mi >= READY_INT_GAP_MIN and mc >= READY_C_GAP_MIN),
            symmetry_ok=bool(abs(sl) <= READY_LEAK_MAX and abs(cs) <= READY_LEAK_MAX and abs(oa) <= READY_LEAK_MAX),
            stationarity_ok=bool(rw <= READY_DRIFT_REL_MAX and ri <= READY_DRIFT_REL_MAX and rc <= READY_DRIFT_REL_MAX),
            safety_ok=bool(minw >= READY_MIN_WALL_MEAN),
        )
        probe_readiness['passed'] = bool(
            probe_readiness['amp_ok'] and probe_readiness['symmetry_ok'] and
            probe_readiness['stationarity_ok'] and probe_readiness['safety_ok']
        )
    else:
        probe_readiness = dict(complete_worlds=min(arms_out['grad_plus']['intact_worlds'],
                                                   arms_out['grad_minus']['intact_worlds'],
                                                   arms_out['trickle']['intact_worlds']),
                               passed=False)

    # Opposite-sign checks relative to trickle for wall gap and intrinsic gauge gap.
    if both_grad_intact:
        gp_rel_w = float(np.mean([r['arms']['grad_plus']['wall_gap_21_40'] - r['arms']['trickle']['wall_gap_21_40'] for r in records]))
        gm_rel_w = float(np.mean([r['arms']['grad_minus']['wall_gap_21_40'] - r['arms']['trickle']['wall_gap_21_40'] for r in records]))
        gp_rel_c = float(np.mean([r['arms']['grad_plus']['c_gap_21_40'] - r['arms']['trickle']['c_gap_21_40'] for r in records]))
        gm_rel_c = float(np.mean([r['arms']['grad_minus']['c_gap_21_40'] - r['arms']['trickle']['c_gap_21_40'] for r in records]))
    else:
        gp_rel_w = gm_rel_w = gp_rel_c = gm_rel_c = None

    gates_ok = all(gates.values())
    if gates_ok:
        tr = arms_out['trickle']
        gp = arms_out['grad_plus']
        gm = arms_out['grad_minus']
        persistence_passed = bool(
            tr['intact_worlds'] == n
            and tr['both_stay_worlds'] >= MIN_STAYS
            and min(tr['both_stay_by_batch']) >= MIN_BATCH_STAYS
            and tests['trickle_vs_coast_mse']['passed']
            and gates['zero_tail']
        )
        maint_pacing_passed = bool(
            tests['trickle_vs_maint_sparse_mse']['passed']
            and tests['maint_sparse_vs_trickle_distance_mse']['passed']
        )
        shock_recovery_passed = bool(
            arms_out['trickle_shock']['intact_worlds'] == n
            and tr['intact_worlds'] == n
            and tests['trickle_shock_vs_coast_shock_mse']['passed']
            and tests['trickle_shock_attenuation']['passed']
            and (trickle_abs_rebound is not None and trickle_abs_rebound > 0.0)
        )
        grad_reversal_passed = bool(
            both_grad_intact
            and tests['grad_plus_vs_grad_minus_wall']['passed']
            and (gp_rel_w is not None and gp_rel_w > 0.0)
            and (gm_rel_w is not None and gm_rel_w < 0.0)
            and gp['center_stay_worlds'] >= MIN_STAYS
            and gm['center_stay_worlds'] >= MIN_STAYS
        )
        grad_pacing_passed = bool(
            tests['grad_plus_vs_grad_sparse_wall']['passed']
            and tests['grad_sparse_vs_grad_distance_wall']['passed']
        )
        gauge_reversal_passed = bool(
            both_grad_intact
            and tests['grad_plus_vs_grad_minus_gauge']['passed']
            and (gp_rel_c is not None and gp_rel_c > 0.0)
            and (gm_rel_c is not None and gm_rel_c < 0.0)
        )
        probe_readiness_passed = bool(probe_readiness['passed'])
        core_physics_passed = bool(
            persistence_passed and maint_pacing_passed and shock_recovery_passed
            and grad_reversal_passed and grad_pacing_passed and gauge_reversal_passed
        )
        all_passed = bool(core_physics_passed and probe_readiness_passed)
        result = dict(
            persistence_passed=persistence_passed,
            maint_pacing_passed=maint_pacing_passed,
            shock_recovery_passed=shock_recovery_passed,
            grad_reversal_passed=grad_reversal_passed,
            grad_pacing_passed=grad_pacing_passed,
            gauge_reversal_passed=gauge_reversal_passed,
            core_physics_passed=core_physics_passed,
            probe_readiness_passed=probe_readiness_passed,
            all_passed=all_passed,
            grad_plus_rel_trickle_wall_gap=gp_rel_w,
            grad_minus_rel_trickle_wall_gap=gm_rel_w,
            grad_plus_rel_trickle_c_gap=gp_rel_c,
            grad_minus_rel_trickle_c_gap=gm_rel_c,
            all_nine_holm_passed=all(tests[k]['passed'] for k in TEST_ORDER),
        )
    else:
        result = None

    return dict(
        n_worlds=n,
        target_grad=TARGET_GRAD,
        gates=gates,
        arms=arms_out,
        tests=tests,
        shock_summary=shock_summary,
        probe_readiness=probe_readiness,
        result=result,
    )
