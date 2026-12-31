"""CB-003M. Fixed-load potential and unweighted discrete rate work are separate ledgers."""
import numpy as np

from filter_paths import A, BLOCK, DEG, LIMIT, N, R, SIZE, STEP, WALL, weights

DT = STEP/32


def account(row, mode, repeat, arm):
    """All coordinates, all substeps. Call only for intact, unclipped paths."""
    field = f'{mode}_{repeat}_{arm}_'
    k = row[field+'pre'].copy()
    initial = k[0].copy()
    final = row[field+'post'][-1]
    p = row[field+'plaq'].reshape(LIMIT,BLOCK,SIZE)
    if mode=='thin_filter':
        p = p[np.arange(LIMIT)[:,None],row[field+'mask']-1]
    alignment = np.maximum(p.mean(axis=1),0.) @ A.T
    j = float(row['j'])
    load = np.zeros(SIZE)
    load[WALL] = j
    filtered = mode.endswith('_filter')
    elastic = mode=='elastic'
    if filtered:
        v = row[field+'velocity'][:-1].copy()
    if elastic:
        slow = row[field+'slow'][:-1].copy()
    work = drive = support_rate = gain = loss = correction = 0.
    source_in = source_out = weighted = align_work = cost_work = 0.
    norm_in = norm_out = norm_change = 0.
    total = np.zeros(SIZE)
    for _ in range(32):
        response = R(k)
        f = (alignment+load)*response-2*k/DEG
        if filtered:
            step = (127*v+f)/128
            change = np.sum((step-v)**2)
            loss += 127*DT/2*change
            norm_change += 127*128*change
            v = step
        elif elastic:
            lag = k-slow
            step = f-lag
            slow = slow+DT*lag
            loss += DT*np.sum(lag**2)
            correction -= np.sum((DT*(step-lag))**2)/2
        else:
            step = f
        nxt = k+DT*step
        assert np.all(nxt>0.)
        dk = nxt-k
        total += DT*f.sum(axis=0)
        norm_in += np.sum(f**2)
        norm_out += np.sum(step**2)
        work += np.sum(f*dk)
        drive += np.sum(alignment*response*dk)
        support_rate += np.sum(load*response*dk)
        gain += np.sum(dk**2/DEG)
        # Per-cell work at fixed support. Use the mobility B/R for the weighted identity.
        signed = 10*j*dk[:,WALL].sum(axis=1)
        source_in += np.maximum(signed,0.).sum()
        source_out += np.maximum(-signed,0.).sum()
        z = weights(N)/response
        weighted += np.sum(z*f*dk)
        align_work += np.sum(weights(N)*alignment*dk)
        cost_work += np.sum(z*(2*k/DEG)*dk)
        k = nxt
    support = 10*j*(final[WALL]-initial[WALL]).sum()
    launch_transfer = 10*j*(initial[WALL]-row['warm_K'][WALL]).sum()
    local_change = np.sum((final**2-initial**2)/DEG)
    storage = norm_end = 0.
    carry = np.zeros(SIZE)
    displacement = final-initial
    closure = np.max(abs(k-row[field+'post']))
    if filtered:
        last = row[field+'velocity'][-1]
        norm_end = 127*np.sum(last**2)
        storage = DT/2*norm_end
        carry = 127*DT*last
        closure = max(closure,np.max(abs(v-row[field+'velocity'][1:])),
                      abs(norm_in-norm_out-norm_end-norm_change))
    if elastic:
        carry = row[field+'slow'][-1]-initial
        storage = np.sum((displacement-carry)**2)/2
        closure = max(closure,np.max(abs(slow-row[field+'slow'][1:])))
    dissipation = DT*norm_out
    residual = max(closure,np.max(abs(total-displacement-carry)),
                   abs(support-source_in+source_out),abs(weighted-align_work-support+cost_work),
                   abs(work-drive-support_rate+local_change-gain),
                   abs(work-dissipation-storage-loss-correction))
    values = dict(switch_work=0., launch_transfer=launch_transfer, support=support,
                  source_in=source_in, source_out=source_out, potential_change=-support,
                  weighted=weighted, align_work=align_work, cost_work=cost_work,
                  rate_work=work, drive=drive, support_rate=support_rate,
                  local_change=local_change, euler=gain, dissipation=dissipation,
                  storage=storage, loss=loss, correction=correction,
                  norm_in=norm_in, norm_out=norm_out, norm_end=norm_end, norm_change=norm_change,
                  integrated_wall=total[WALL].mean(), pending_wall=carry[WALL].mean(),
                  max_residual=residual)
    assert np.isfinite(list(values.values())).all()
    return {k:float(v) for k,v in values.items()}
