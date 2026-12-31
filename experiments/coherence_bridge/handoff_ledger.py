"""CB-003Y. Variable-load, detachment-safe 32-substep Euler work and source ledger."""
import numpy as np

from average_paths import A, BLOCK, COUNTS, DEG, N, R, WALL, weights
from filter_ledger import DT
from handoff_control import (BRANCH_KEYS, BRANCH_SPEC, expected_budget,
                             expected_distance)
from handoff_model import DENSE_TIMES, HORIZON
from interior_design import I
from interior_paths import REPEATS
from surprise_ledger import segments, storage


def branch_account(row, rep, branch_key, batch, settle_acct, k0, s0):
    """Reconstruct exact 32-substep work, source switching/motion, and projection deltas."""
    name = f'{rep}_{branch_key}'
    spec = BRANCH_SPEC[branch_key]
    loads = row[name + '_load']
    pre, post, raw = row[name + '_pre'], row[name + '_post'], row[name + '_proposal']
    slow_in, slow_out = row[name + '_slow_in'], row[name + '_slow_out']
    t = len(pre)
    blocks = row[name + '_plaq'].reshape(t, BLOCK, len(DEG)).mean(axis=1)
    j0 = float(row['j'])
    weight = weights(N)

    source_error = float(abs(row[name + '_beta'] - (pre * weight) @ A / COUNTS).max())
    alignment = np.maximum(blocks, 0.0) @ A.T
    driver = alignment.copy()
    driver[:, WALL] += loads[:, None]

    # Per-update substep accumulation so both 20-update apples-to-apples and full-horizon accounts are exact.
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
    peak_lag_20 = float(np.linalg.norm((s[:min(t, HORIZON)] - k[:min(t, HORIZON)])[:, I], axis=1).max())
    substep_clipped = False

    for _ in range(32):
        mob = R(k)
        f = driver * mob - 2.0 * k / DEG
        lag = k - s
        peak_lag_all = max(peak_lag_all, float(np.linalg.norm(lag[:, I], axis=1).max()))
        peak_lag_20 = max(peak_lag_20, float(np.linalg.norm(lag[:min(t, HORIZON), I], axis=1).max()))
        u = f - lag
        change = DT * u
        if float((k + change).min()) < 0.0:
            substep_clipped = True
        k = np.maximum(k + change, 0.0)
        s = s + DT * lag
        peak_lag_all = max(peak_lag_all, float(np.linalg.norm((k - s)[:, I], axis=1).max()))
        peak_lag_20 = max(peak_lag_20, float(np.linalg.norm((k[:min(t, HORIZON)] - s[:min(t, HORIZON)])[:, I], axis=1).max()))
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

    # Storage jumps before each update (using exact pre-update slow partner).
    s_prev = np.vstack((s0, slow_out[:-1]))
    e_before_write = storage(pre, s_prev)
    e_after_write = storage(pre, slow_in)
    e_after_raw = storage(raw, slow_out)
    e_after_post = storage(post, slow_out)
    step_jumps = e_after_write - e_before_write
    step_dists = np.linalg.norm((slow_in - s_prev)[:, I], axis=1)

    n_wr = min(t, len(DENSE_TIMES))
    amounts = row[name + '_amounts']
    jump_error = float(abs(step_jumps[:n_wr] - amounts).max())
    if t > len(DENSE_TIMES):
        jump_error = max(jump_error, float(abs(step_jumps[len(DENSE_TIMES):]).max()),
                         float(abs(step_dists[len(DENSE_TIMES):]).max()))
    jump_error = max(jump_error, abs(float(e_before_write[0]) - float(settle_acct['final_storage'])))

    total_jump = float(step_jumps.sum())
    total_dist = float(step_dists.sum())

    if spec['arm'] == 'dense_distance':
        lags_pre = (s_prev - pre)[:n_wr, I]
        jumps_vec = (slow_in - s_prev)[:n_wr, I]
        cross = np.sum(lags_pre * jumps_vec, axis=1) + 0.5 * np.sum(jumps_vec ** 2, axis=1)
        jump_error = max(jump_error, float(abs(step_jumps[:n_wr] - cross).max()))
    if t >= len(DENSE_TIMES):
        b_exp = expected_budget(branch_key, batch)
        d_exp = expected_distance(branch_key, batch)
        if b_exp is not None:
            jump_error = max(jump_error, abs(total_jump - b_exp))
        if d_exp is not None:
            jump_error = max(jump_error, abs(total_dist - d_exp))

    # Exact variable-load source switching and motion transfer (SupportHandoff.lean).
    j_prev = np.r_[j0, loads[:-1]]
    x_pre = pre[:, WALL].sum(axis=1)
    x_raw = raw[:, WALL].sum(axis=1)
    switch_u = -10.0 * x_pre * (loads - j_prev)
    motion_u = 10.0 * loads * (x_raw - x_pre)

    # Verify exact zero-support tail on full_off (SupportHandoff.full_ramp_zero_tail).
    zero_tail_ok = True
    if spec['regime'] == 'full_off':
        if t > 7:
            zero_tail_ok = zero_tail_ok and bool((loads[7:] == 0.0).all() and (motion_u[7:] == 0.0).all())
        if t > 8:
            zero_tail_ok = zero_tail_ok and bool((switch_u[8:] == 0.0).all())

    # Exact raw-proposal work & source telescoping checks (when no mid-substep zero-clip occurred).
    # Note: for d < t - 1, post[d] == raw[d]; projection only occurs on the final update d = t - 1 if detached.
    u_start = -10.0 * j0 * float(x_pre[0])
    u_end_raw = -10.0 * float(loads[-1]) * float(x_raw[-1])
    u_end_post = -10.0 * float(loads[-1]) * float(post[-1, WALL].sum())
    proj_source_delta = u_end_post - u_end_raw
    proj_storage_delta = float(e_after_post[-1] - e_after_raw[-1])

    lag_change = (raw - slow_out) - (pre - slow_in)
    seg_storage_change = e_after_raw - e_after_write
    assert not substep_clipped, f'Unexpected mid-substep zero clip on {name}'
    per_step_dev = max(
        float(abs(rate_u - diss_u - loss_u - corr_u - seg_storage_change).max()),
        float(abs(weighted_u - align_u - motion_u + cost_u).max()),
        float(abs(motion_u - flow_in_u + flow_out_u).max()),
        float(abs(2.0 * (raw - pre) - impulse - lag_change).max()),
    )
    telescoped_source_dev = abs((u_end_raw - u_start) - float(switch_u.sum() - motion_u.sum()))
    telescoped_work_dev = abs(
        float(settle_acct['final_storage']) + total_jump + float(rate_u.sum())
        - float(diss_u.sum()) - float(loss_u.sum()) - float(corr_u.sum())
        - float(e_after_raw[-1])
    )
    residual = max(per_step_dev, telescoped_source_dev, telescoped_work_dev)

    m20 = min(t, HORIZON)
    min_motion = float(abs(raw - pre).max(axis=0).min())
    min_block = float(blocks.min())

    acct = dict(
        updates=t,
        write=total_jump,
        reset_distance=total_dist,
        peak_lag_20=peak_lag_20,
        peak_lag_all=peak_lag_all,
        # Apples-to-apples updates 0..min(t,20)-1 post-handoff totals
        post20_rate_work=float(rate_u[:m20].sum()),
        post20_dissipation=float(diss_u[:m20].sum()),
        post20_partner_loss=float(loss_u[:m20].sum()),
        post20_correction=float(corr_u[:m20].sum()),
        post20_weighted=float(weighted_u[:m20].sum()),
        post20_align_work=float(align_u[:m20].sum()),
        post20_cost=float(cost_u[:m20].sum()),
        post20_switch_work=float(switch_u[:m20].sum()),
        post20_motion_transfer=float(motion_u[:m20].sum()),
        post20_source_in=float(flow_in_u[:m20].sum()),
        post20_source_out=float(flow_out_u[:m20].sum()),
        post20_support_rate_work=float(support_rate_u[:m20].sum()),
        # Full-horizon totals (differs from post20 only for 32-update coasting branches)
        post_rate_work=float(rate_u.sum()),
        post_dissipation=float(diss_u.sum()),
        post_partner_loss=float(loss_u.sum()),
        post_switch_work=float(switch_u.sum()),
        post_motion_transfer=float(motion_u.sum()),
        terminal_raw_storage=float(e_after_raw[-1]),
        terminal_post_storage=float(e_after_post[-1]),
        storage_at_16=float(e_after_post[15]) if t >= 16 else None,
        storage_at_20=float(e_after_post[19]) if t >= 20 else None,
        proj_storage_delta=proj_storage_delta,
        proj_source_delta=proj_source_delta,
        substep_clipped=substep_clipped,
        zero_tail_ok=zero_tail_ok,
    )
    return acct, dict(residual=residual, jump_error=jump_error, source_error=source_error,
                      state_error=state_error, min_motion=min_motion, min_block=min_block,
                      zero_tail_ok=zero_tail_ok)


def ledger(row):
    """Aggregate substep accounts across settles and all 24 branches of one preparation."""
    batch = int(row['case'][3])
    settle_names = [r + '_settle' for r in REPEATS]
    settle_group = segments(row, settle_names)
    residual = settle_group['residual']
    source_error = settle_group['source_error']
    state_error = settle_group['state_error']
    min_motion = settle_group['min_motion']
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
            min_block = min(min_block, errs['min_block'])
            zero_tail_ok = zero_tail_ok and errs['zero_tail_ok']
    return dict(paths=totals, jump_error=jump_error, residual=residual, min_motion=min_motion,
                min_block=min_block, source_error=source_error, state_error=state_error,
                zero_tail_ok=zero_tail_ok)
