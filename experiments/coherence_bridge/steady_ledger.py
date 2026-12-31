"""CB-003Z. Variable-load, parity-reset, and shock-boundary 32-substep Euler work & source ledger."""
import numpy as np

from average_paths import A, BLOCK, COUNTS, DEG, N, R, SIZE, WALL, weights
from filter_ledger import DT
from interior_design import I
from interior_paths import REPEATS
from steady_control import BRANCH_KEYS, BRANCH_SPEC, expected_constraints
from steady_model import HORIZON, PHASE1_LEN, SHOCK_DELTA, SHOCK_STEP, WALL_ARR, WIN_START
from surprise_ledger import segments, storage


def _shock_vec():
    v = np.zeros(SIZE, dtype=np.float64)
    v[WALL_ARR] = SHOCK_DELTA
    return v


def branch_account(row, rep, branch_key, batch, settle_acct, k0, s0):
    """Reconstruct exact 32-substep work, source switching/motion, shock jump, and projection deltas."""
    name = f'{rep}_{branch_key}'
    spec = BRANCH_SPEC[branch_key]
    svec = _shock_vec()

    loads = row[name + '_load']
    pre, post, raw = row[name + '_pre'], row[name + '_post'], row[name + '_proposal']
    slow_in, slow_out = row[name + '_slow_in'], row[name + '_slow_out']
    even_fuels, odd_fuels = row[name + '_even_fuels'], row[name + '_odd_fuels']
    even_dists, odd_dists = row[name + '_even_dists'], row[name + '_odd_dists']
    t = len(pre)
    blocks = row[name + '_plaq'].reshape(t, BLOCK, len(DEG)).mean(axis=1)
    j0 = float(row['j'])
    weight = weights(N)

    source_error = float(abs(row[name + '_beta'] - (pre * weight) @ A / COUNTS).max())
    alignment = np.maximum(blocks, 0.0) @ A.T
    driver = alignment.copy()
    driver[:, WALL] += loads[:, None]

    k, s = pre.copy(), slow_in.copy()
    rate_u = np.zeros(t)
    diss_u = np.zeros(t)
    loss_u = np.zeros(t)
    corr_u = np.zeros(t)
    weighted_u = np.zeros(t)
    align_u = np.zeros(t)
    cost_u = np.zeros(t)
    flow_in_u = np.zeros(t)
    flow_out_u = np.zeros(t)
    support_rate_u = np.zeros(t)
    impulse = np.zeros_like(k)

    peak_lag_all = float(np.linalg.norm((s - k)[:, I], axis=1).max())
    peak_lag_win = (float(np.linalg.norm((s[WIN_START - 1:] - k[WIN_START - 1:])[:, I], axis=1).max())
                    if t >= WIN_START else 0.0)
    substep_clipped = False

    for _ in range(32):
        mob = R(k)
        f = driver * mob - 2.0 * k / DEG
        lag = k - s
        peak_lag_all = max(peak_lag_all, float(np.linalg.norm(lag[:, I], axis=1).max()))
        if t >= WIN_START:
            peak_lag_win = max(peak_lag_win, float(np.linalg.norm(lag[WIN_START - 1:, I], axis=1).max()))
        u = f - lag
        change = DT * u
        if float((k + change).min()) < 0.0:
            substep_clipped = True
        k = np.maximum(k + change, 0.0)
        s = s + DT * lag
        peak_lag_all = max(peak_lag_all, float(np.linalg.norm((k - s)[:, I], axis=1).max()))
        if t >= WIN_START:
            peak_lag_win = max(peak_lag_win,
                               float(np.linalg.norm((k[WIN_START - 1:] - s[WIN_START - 1:])[:, I], axis=1).max()))
        assert float(k.max()) < 6.0
        impulse += DT * f
        rate_u += np.sum(change * f, axis=1)
        diss_u += DT * np.sum(u * u, axis=1)
        loss_u += DT * np.sum(lag * lag, axis=1)
        corr_u -= 0.5 * (DT ** 2) * np.sum((u - lag) ** 2, axis=1)
        weighted_u += np.sum(weight * change * f / mob, axis=1)
        align_u += np.sum(weight * change * alignment, axis=1)
        cost_u += np.sum(weight * change * 2.0 * (k - change) / (DEG * mob), axis=1)
        signed = 10.0 * loads * change[:, WALL].sum(axis=1)
        flow_in_u += np.maximum(signed, 0.0)
        flow_out_u += np.maximum(-signed, 0.0)
        support_rate_u += loads * np.sum(mob[:, WALL] * change[:, WALL], axis=1)

    state_error = float(max(abs(k - raw).max(), abs(s - slow_out).max()))

    # Reconstruct pre-write slow partner s_enter[d], explicitly shifting across the d=16 shock boundary,
    # including terminal shock-triggered exits (`shock_applied == 1` and `t == SHOCK_STEP`).
    shock_applied = int(round(float(row[name + '_shock_info'][0])))
    shock_exit = int(row[name + '_exit_info'][3])
    s_enter = np.vstack((s0, slow_out[:-1]))
    shock_lag_err = 0.0
    shock_source_delta = 0.0
    k_end_raw = raw[-1]
    k_end_post = post[-1]
    s_end = slow_out[-1]
    if spec['shock'] and shock_applied == 1:
        assert t >= SHOCK_STEP
        shock_source_delta = -10.0 * float(loads[SHOCK_STEP - 1]) * (2.0 * SHOCK_DELTA)
        if t > SHOCK_STEP:
            assert shock_exit == 0
            s_enter[SHOCK_STEP] = slow_out[SHOCK_STEP - 1] + svec
            e_pre_sh = float(storage(post[SHOCK_STEP - 1:SHOCK_STEP], slow_out[SHOCK_STEP - 1:SHOCK_STEP])[0])
            e_post_sh = float(storage(pre[SHOCK_STEP:SHOCK_STEP + 1], s_enter[SHOCK_STEP:SHOCK_STEP + 1])[0])
            shock_lag_err = abs(e_post_sh - e_pre_sh)
        else:
            assert shock_exit == 1 and t == SHOCK_STEP
            k_end_raw = raw[-1] + svec
            k_end_post = post[-1] + svec
            s_end = slow_out[-1] + svec
            e_pre_sh = float(storage(raw[-1:], slow_out[-1:])[0])
            e_post_sh = float(storage(k_end_raw[None, :], s_end[None, :])[0])
            shock_lag_err = abs(e_post_sh - e_pre_sh)

    e_before_write = storage(pre, s_enter)
    e_after_write = storage(pre, slow_in)
    e_after_raw = storage(raw, slow_out)
    e_after_post = storage(post, slow_out)
    step_jumps = e_after_write - e_before_write
    step_dists = np.linalg.norm((slow_in - s_enter)[:, I], axis=1)
    hypot_dists = np.hypot(even_dists, odd_dists)

    jump_error = max(
        shock_lag_err,
        float(abs(step_jumps - (even_fuels + odd_fuels)).max()),
        float(abs(step_dists - hypot_dists).max()),
        abs(float(e_before_write[0]) - float(settle_acct['final_storage'])),
    )

    total_jump = float(step_jumps.sum())
    total_even_fuel = float(even_fuels.sum())
    total_odd_fuel = float(odd_fuels.sum())
    p2_even_fuel = float(even_fuels[PHASE1_LEN:].sum()) if t > PHASE1_LEN else 0.0
    total_even_dist = float(even_dists.sum())
    p2_even_dist = float(even_dists[PHASE1_LEN:].sum()) if t > PHASE1_LEN else 0.0
    total_odd_dist = float(odd_dists.sum())
    total_euclid_dist = float(step_dists.sum())

    # Verify exact cross-term storage identity for additive distance arms.
    if spec['even_kind'] == 'trickle_dist' and t > PHASE1_LEN:
        lag_pre = (s_enter - pre)[PHASE1_LEN:, I]
        lag_e = 0.5 * (lag_pre + lag_pre[:, ::-1])
        j_vec = (slow_in - s_enter)[PHASE1_LEN:, I]
        j_e = 0.5 * (j_vec + j_vec[:, ::-1])
        cross_e = np.sum(lag_e * j_e, axis=1) + 0.5 * np.sum(j_e ** 2, axis=1)
        jump_error = max(jump_error, float(abs(even_fuels[PHASE1_LEN:] - cross_e).max()))
    if spec['odd_kind'] == 'distance':
        lag_pre = (s_enter - pre)[:, I]
        lag_o = 0.5 * (lag_pre - lag_pre[:, ::-1])
        j_vec = (slow_in - s_enter)[:, I]
        j_o = 0.5 * (j_vec - j_vec[:, ::-1])
        cross_o = np.sum(lag_o * j_o, axis=1) + 0.5 * np.sum(j_o ** 2, axis=1)
        jump_error = max(jump_error, float(abs(odd_fuels - cross_o).max()))

    if t == HORIZON:
        c = expected_constraints(branch_key, batch)
        if c['even_budget'] is not None:
            jump_error = max(jump_error, abs(total_even_fuel - c['even_budget']))
        if c['p1_budget'] is not None:
            jump_error = max(jump_error, abs(float(even_fuels[:PHASE1_LEN].sum()) - c['p1_budget']))
        if c['p2_dist'] is not None:
            jump_error = max(jump_error, abs(p2_even_dist - c['p2_dist']))
        if c['odd_budget'] is not None:
            jump_error = max(jump_error, abs(total_odd_fuel - c['odd_budget']))
        if c['odd_dist'] is not None:
            jump_error = max(jump_error, abs(total_odd_dist - c['odd_dist']))

    # Exact variable-load source switching and motion transfer with shock term.
    j_prev = np.r_[j0, loads[:-1]]
    x_pre = pre[:, WALL].sum(axis=1)
    x_raw = raw[:, WALL].sum(axis=1)
    switch_u = -10.0 * x_pre * (loads - j_prev)
    motion_u = 10.0 * loads * (x_raw - x_pre)

    zero_tail_ok = True
    if spec['load_mode'] == 'off':
        if t > 7:
            zero_tail_ok = zero_tail_ok and bool((loads[7:] == 0.0).all() and (motion_u[7:] == 0.0).all())
        if t > 8:
            zero_tail_ok = zero_tail_ok and bool((switch_u[8:] == 0.0).all())
        if spec['shock'] and shock_applied == 1:
            zero_tail_ok = zero_tail_ok and (shock_source_delta == 0.0)

    u_start = -10.0 * j0 * float(x_pre[0])
    u_end_raw = -10.0 * float(loads[-1]) * float(k_end_raw[WALL].sum())
    u_end_post = -10.0 * float(loads[-1]) * float(k_end_post[WALL].sum())
    e_end_raw = float(storage(k_end_raw[None, :], s_end[None, :])[0])
    e_end_post = float(storage(k_end_post[None, :], s_end[None, :])[0])
    proj_source_delta = u_end_post - u_end_raw
    proj_storage_delta = e_end_post - e_end_raw

    lag_change = (raw - slow_out) - (pre - slow_in)
    seg_storage_change = e_after_raw - e_after_write
    assert not substep_clipped, f'Unexpected mid-substep zero clip on {name}'
    per_step_dev = max(
        float(abs(rate_u - diss_u - loss_u - corr_u - seg_storage_change).max()),
        float(abs(weighted_u - align_u - motion_u + cost_u).max()),
        float(abs(motion_u - flow_in_u + flow_out_u).max()),
        float(abs(2.0 * (raw - pre) - impulse - lag_change).max()),
    )
    telescoped_source_dev = abs(
        (u_end_raw - u_start) - (float(switch_u.sum()) + shock_source_delta - float(motion_u.sum()))
    )
    telescoped_work_dev = abs(
        float(settle_acct['final_storage']) + total_jump + float(rate_u.sum())
        - float(diss_u.sum()) - float(loss_u.sum()) - float(corr_u.sum())
        - e_end_raw
    )
    residual = max(per_step_dev, telescoped_source_dev, telescoped_work_dev)

    min_motion = float(abs(raw - pre).max(axis=0).min())
    min_motion_win = (float(abs(raw[WIN_START - 1:] - pre[WIN_START - 1:]).max(axis=0).min())
                      if t >= WIN_START else None)
    min_block = float(blocks.min())

    acct = dict(
        updates=t,
        write_total=total_jump,
        even_fuel=total_even_fuel,
        phase2_even_fuel=p2_even_fuel,
        odd_fuel=total_odd_fuel,
        even_distance=total_even_dist,
        phase2_even_distance=p2_even_dist,
        odd_distance=total_odd_dist,
        euclidean_distance=total_euclid_dist,
        peak_lag_all=peak_lag_all,
        peak_lag_win=peak_lag_win,
        rate_work=float(rate_u.sum()),
        dissipation=float(diss_u.sum()),
        partner_loss=float(loss_u.sum()),
        correction=float(corr_u.sum()),
        weighted=float(weighted_u.sum()),
        align_work=float(align_u.sum()),
        cost=float(cost_u.sum()),
        switch_work=float(switch_u.sum()),
        shock_source_delta=shock_source_delta,
        motion_transfer=float(motion_u.sum()),
        source_in=float(flow_in_u.sum()),
        source_out=float(flow_out_u.sum()),
        support_rate_work=float(support_rate_u.sum()),
        terminal_raw_storage=e_end_raw,
        terminal_post_storage=e_end_post,
        proj_storage_delta=proj_storage_delta,
        proj_source_delta=proj_source_delta,
        substep_clipped=substep_clipped,
        zero_tail_ok=zero_tail_ok,
    )
    return acct, dict(residual=residual, jump_error=jump_error, source_error=source_error,
                      state_error=state_error, min_motion=min_motion,
                      min_motion_win=min_motion_win, min_block=min_block,
                      zero_tail_ok=zero_tail_ok)


def ledger(row):
    """Aggregate substep accounts across settles and all 26 branches of one preparation."""
    batch = int(row['case'][3])
    settle_names = [r + '_settle' for r in REPEATS]
    settle_group = segments(row, settle_names)
    residual = settle_group['residual']
    source_error = settle_group['source_error']
    state_error = settle_group['state_error']
    min_motion = settle_group['min_motion']
    win_motions = []
    min_block = settle_group['min_block']
    jump_error = 0.0
    zero_tail_ok = True
    totals = {}
    for rep in REPEATS:
        settle_acct = settle_group['accounts'][rep + '_settle']
        k0 = row[rep + '_settle_post'][-1]
        s0 = row[rep + '_settle_slow'][-1]
        for branch_key in BRANCH_KEYS:
            acct, errs = branch_account(row, rep, branch_key, batch, settle_acct, k0, s0)
            totals[f'{rep}_{branch_key}'] = acct
            residual = max(residual, errs['residual'])
            jump_error = max(jump_error, errs['jump_error'])
            source_error = max(source_error, errs['source_error'])
            state_error = max(state_error, errs['state_error'])
            min_motion = min(min_motion, errs['min_motion'])
            if errs['min_motion_win'] is not None:
                win_motions.append(errs['min_motion_win'])
            min_block = min(min_block, errs['min_block'])
            zero_tail_ok = zero_tail_ok and errs['zero_tail_ok']
    min_motion_win = min(win_motions) if win_motions else 0.0
    return dict(paths=totals, jump_error=jump_error, residual=residual,
                min_motion=min_motion, min_motion_win=min_motion_win,
                min_block=min_block, source_error=source_error,
                state_error=state_error, zero_tail_ok=zero_tail_ok)
