"""CB-003X. Reconstruct every exchange substep, storage jump, and actuator distance."""
from itertools import product

import numpy as np

from average_paths import A, BLOCK, COUNTS, DEG, N, R, WALL, weights
from cadence_control import ARMS, SPARSE_NOMINAL_DISTANCE
from cadence_model import DENSE_TIMES
from filter_ledger import DT
from interior_design import I
from interior_paths import KICKS, REPEATS, stem
from observer_control import BUDGET
from surprise_ledger import segments, storage
from surprise_paths import shock

FLOW = ('rate_work', 'dissipation', 'partner_loss', 'correction', 'weighted',
        'align_work', 'cost', 'source_in', 'source_out', 'source_net')


def arm_account(row, rep, kick, arm, settle_acct, k_sh, s_sh):
    """Exact 32-substep work, dissipation, storage-jump, and distance ledger for one arm."""
    name = stem(rep, kick, arm)
    pre, post = row[name + '_pre'], row[name + '_post']
    slow_in, slow_out = row[name + '_slow_in'], row[name + '_slow_out']
    blocks = row[name + '_plaq'].reshape(len(pre), BLOCK, len(DEG)).mean(axis=1)
    j = float(row['j'])
    weight = weights(N)

    source_error = float(abs(row[name + '_beta'] - (pre * weight) @ A / COUNTS).max())
    alignment = np.maximum(blocks, 0.0) @ A.T
    driver = alignment.copy()
    driver[:, WALL] += j

    k, s = pre.copy(), slow_in.copy()
    weighted = align_work = cost = rate = dissipation = loss = correction = 0.0
    flow_in = flow_out = 0.0
    impulse = np.zeros_like(k)
    peak_lag = float(np.linalg.norm((s - k)[:, I], axis=1).max())

    for _ in range(32):
        mob = R(k)
        f = driver * mob - 2.0 * k / DEG
        lag = k - s
        peak_lag = max(peak_lag, float(np.linalg.norm(lag[:, I], axis=1).max()))
        u = f - lag
        change = DT * u
        k, s = k + change, s + DT * lag
        peak_lag = max(peak_lag, float(np.linalg.norm((k - s)[:, I], axis=1).max()))
        assert k.min() > 0.0 and k.max() < 6.0
        impulse += DT * f
        rate += float(np.sum(change * f))
        dissipation += float(DT * np.sum(u * u))
        loss += float(DT * np.sum(lag * lag))
        correction -= float(0.5 * (DT ** 2) * np.sum((u - lag) ** 2))
        weighted += float(np.sum(weight * change * f / mob))
        align_work += float(np.sum(weight * change * alignment))
        cost += float(np.sum(weight * change * 2.0 * (k - change) / (DEG * mob)))
        signed = 10.0 * j * change[:, WALL].sum(axis=1)
        flow_in += float(np.sum(np.maximum(signed, 0.0)))
        flow_out += float(np.sum(np.maximum(-signed, 0.0)))

    state_error = float(max(abs(k - post).max(),
                            abs(k - row[name + '_proposal']).max(),
                            abs(s - slow_out).max()))

    # Exact per-update exchange identity and jump accounting across all 20 updates.
    s_prev = np.vstack((s_sh, slow_out[:-1]))
    e_before_write = storage(pre, s_prev)
    e_after_write = storage(pre, slow_in)
    e_after_step = storage(post, slow_out)
    step_jumps = e_after_write - e_before_write
    step_dists = np.linalg.norm((slow_in - s_prev)[:, I], axis=1)

    amounts = row[name + '_amounts']
    jump_error = float(abs(step_jumps[:len(DENSE_TIMES)] - amounts).max())
    if len(pre) > len(DENSE_TIMES):
        jump_error = max(jump_error, float(abs(step_jumps[len(DENSE_TIMES):]).max()))
        jump_error = max(jump_error, float(abs(step_dists[len(DENSE_TIMES):]).max()))
    total_jump = float(step_jumps.sum())
    total_dist = float(step_dists.sum())

    if arm == 'sham':
        jump_error = max(jump_error, abs(total_jump), abs(total_dist))
    elif arm == 'dense_half':
        jump_error = max(jump_error, abs(total_jump - BUDGET / 2.0))
    elif arm == 'dense_distance':
        # Verify cross-term identity b_d = L_d . a_d + 0.5 ||a_d||^2 and locked total distance.
        lags_pre = (s_prev - pre)[:len(DENSE_TIMES), I]
        jumps_vec = (slow_in - s_prev)[:len(DENSE_TIMES), I]
        cross = np.sum(lags_pre * jumps_vec, axis=1) + 0.5 * np.sum(jumps_vec ** 2, axis=1)
        jump_error = max(jump_error, float(abs(step_jumps[:len(DENSE_TIMES)] - cross).max()),
                         abs(total_dist - SPARSE_NOMINAL_DISTANCE))
    else:
        jump_error = max(jump_error, abs(total_jump - BUDGET))

    # Shock preserves lag because both walls and their slow partners shift identically.
    shock_jump_err = abs(float(e_before_write[0]) - float(settle_acct['final_storage']))
    jump_error = max(jump_error, shock_jump_err)

    # Check per-step lag-impulse identity 2*(post-pre) == impulse + (lag_out - lag_in)
    lag_change = (post - slow_out) - (pre - slow_in)
    net = float(10.0 * j * (post[:, WALL] - pre[:, WALL]).sum())
    seg_storage_change = float(np.sum(e_after_step - e_after_write))
    seg_dev = max(abs(rate - dissipation - loss - correction - seg_storage_change),
                  abs(weighted - align_work - net + cost),
                  abs(net - flow_in + flow_out),
                  float(abs(2.0 * (post - pre) - impulse - lag_change).max()))

    # Telescoped total balance across settle + all 20 post-shock updates (CadencePulse.exchange_with_resets).
    shock_delta = k_sh - row[rep + '_settle_post'][-1]
    shock_transfer = float(10.0 * j * shock_delta[WALL].sum())
    arm_flow = dict(rate_work=rate, dissipation=dissipation, partner_loss=loss,
                    correction=correction, weighted=weighted, align_work=align_work,
                    cost=cost, source_in=flow_in, source_out=flow_out, source_net=net)
    total = {f: float(settle_acct[f] + arm_flow[f]) for f in FLOW}
    final_storage = float(e_after_step[-1])
    total_balance = (total['rate_work'] + total_jump - total['dissipation']
                     - total['partner_loss'] - total['correction'] - final_storage)
    source_full = float(10.0 * j * (post[-1, WALL] - row['warm_K'][WALL]).sum())
    residual = max(seg_dev, abs(total_balance), abs(total['source_net'] + shock_transfer - source_full))

    min_motion = float(abs(post - pre).max(axis=0).min())
    min_block = float(blocks.min())
    acct = dict(**total, shock_transfer=shock_transfer, write=total_jump,
                reset_distance=total_dist, terminal=final_storage, peak_lag=peak_lag,
                post_rate_work=rate, post_dissipation=dissipation, post_partner_loss=loss,
                post_weighted=weighted)
    assert np.isfinite(list(acct.values())).all()
    return acct, dict(residual=residual, jump_error=jump_error, source_error=source_error,
                      state_error=state_error, min_motion=min_motion, min_block=min_block)


def ledger(row):
    """Aggregate substep accounts and integrity errors for all 36 trajectories in one world."""
    settle_names = [r + '_settle' for r in REPEATS]
    settle_group = segments(row, settle_names)
    residual = settle_group['residual']
    source_error = settle_group['source_error']
    state_error = settle_group['state_error']
    min_motion = settle_group['min_motion']
    min_block = settle_group['min_block']
    jump_error = 0.0
    totals = {}
    for r in REPEATS:
        settle_acct = settle_group['accounts'][r + '_settle']
        k0 = row[r + '_settle_post'][-1]
        s0 = row[r + '_settle_slow'][-1]
        for kick in KICKS:
            k_sh, s_sh = shock(k0, s0, kick)
            for arm in ARMS:
                acct, errs = arm_account(row, r, kick, arm, settle_acct, k_sh, s_sh)
                totals[stem(r, kick, arm)] = acct
                residual = max(residual, errs['residual'])
                jump_error = max(jump_error, errs['jump_error'])
                source_error = max(source_error, errs['source_error'])
                state_error = max(state_error, errs['state_error'])
                min_motion = min(min_motion, errs['min_motion'])
                min_block = min(min_block, errs['min_block'])
    return dict(paths=totals, jump_error=jump_error, residual=residual, min_motion=min_motion,
                min_block=min_block, source_error=source_error, state_error=state_error)
