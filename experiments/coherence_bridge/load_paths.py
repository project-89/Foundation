"""CB-003G. Wall-position controls and fully living wall-load paths at N=11."""
import numpy as np

import interacting_engine as engine
from interacting_clr import R, alignment
from thickness import active, beta, mirror, weights

BOX = N, L, T = 11, 2, 8
REPS, BURN, BLOCK, STEP, TAIL = 8, 64, 4, 1.5, 24
TRACE_STEPS = 48
ARMS = ('trace', 'cycle', 'zero')
SEEDS = {arm: tuple(89070000+100*a+i for i in range(REPS)) for a, arm in enumerate(ARMS)}
X = np.array([.84, .86, .88, .90, .92, .94, .97, 1.02])
CYCLE = (.022, .017, .015, .017, .022, .011, 0.)
WALL = [0, N-1]
SIZE = 2*N-1
# Every source and block uses the connected graph. Paths stop at first loss.
A, DEG = alignment(np.ones(SIZE))
COUNTS = np.r_[np.full(N, 10.), np.full(N-1, 5.)]


def _schedule(arm, i):
    """(External wall position or None, applied alignment load, update budget)."""
    if arm == 'trace':
        return [(float(x), 0., TRACE_STEPS) for x in (X if i < 4 else X[::-1])]
    return [(None, j, 64 if j else 160) for j in (CYCLE if arm == 'cycle' else (0.,))]


def _advance(k, p, x, j):
    c = A @ np.maximum(p, 0.)
    c[WALL] += j
    raw = k.copy()
    for _ in range(32):
        raw = np.maximum(raw+STEP/32*(c*R(raw)-2*raw/DEG), 0.)
        if x is not None:
            raw[WALL] = x
    post = raw.copy()
    post[raw < .08] = 0.
    post[N:][(post[:N-1] <= .08) | (post[1:N] <= .08)] = 0.
    return raw, post


def sample(lib, arm, i, initial):
    """One persistent chain. K, beta and plaq index sweeps. Other paths index updates."""
    key = SEEDS[arm][i]
    chain = engine.Chain(lib, L, N, key, hot=bool(i%2), T=T)
    k = np.array(initial, dtype=float)
    assert k.shape == (SIZE,) and active(k)
    k[WALL] = X[-1]
    p, ks, betas, stages, before, proposals, after = [], [], [], [], [], [], []
    for s, (x, j, budget) in enumerate(_schedule(arm, i)):
        if x is not None:
            k = k.copy()
            k[WALL] = x
        for u in range(budget):
            b = beta(k)
            for _ in range(BLOCK+(BURN if s == u == 0 else 0)):
                h, v, *_ = chain.step(b[:N], b[N:])
                p.append(np.r_[h.mean(axis=0), v.mean(axis=0)])
                ks.append(k)
                betas.append(b)
            stages.append(s)
            before.append(k)
            raw, k = _advance(k, np.mean(p[-BLOCK:], axis=0), x, j)
            proposals.append(raw)
            after.append(k)
            if not active(k):
                break
        if not active(k):
            break
    return dict(case=np.array([*BOX, ARMS.index(arm), i, key]), plaq=np.array(p),
                K=np.array(ks), beta=np.array(betas), stage=np.array(stages),
                pre=np.array(before), proposal=np.array(proposals), post=np.array(after))


def _blocks(row):
    return row['plaq'][BURN:].reshape(-1, BLOCK, SIZE).mean(axis=1)


def _replay(arm, i, row, initial):
    """Reconstruct proposals in parallel from the recorded blocks and forced boundaries."""
    np.testing.assert_array_equal(row['case'], [*BOX, ARMS.index(arm), i, SEEDS[arm][i]])
    assert all(np.isfinite(x).all() for x in row.values())
    schedule = _schedule(arm, i)
    path = np.repeat(np.arange(len(schedule)), [u for _, _, u in schedule])
    pre, raw, post = (row[key] for key in ('pre', 'proposal', 'post'))
    t = len(post)
    assert 0 < t <= len(path) and pre.shape == raw.shape == post.shape == (t, SIZE)
    np.testing.assert_array_equal(row['stage'], path[:t])
    assert row['plaq'].shape == row['K'].shape == row['beta'].shape == (BURN+BLOCK*t, SIZE)
    source = np.vstack((initial, post[:-1]))
    source[0, WALL] = X[-1]
    if arm == 'trace':
        source[:, WALL] = np.array([x for x, _, _ in schedule])[path[:t], None]
    np.testing.assert_array_equal(pre, source)
    np.testing.assert_array_equal(row['K'], np.vstack((np.tile(pre[0], (BURN, 1)),
                                                      np.repeat(pre, BLOCK, axis=0))))
    source_error = float(abs(row['beta']-(row['K']*weights(N)) @ A/COUNTS).max())
    assert source_error < 1e-10 and pre.min() > .08 and pre.max() < 6.
    blocks = _blocks(row)
    c = np.maximum(blocks, 0.) @ A.T
    c[:, WALL] += np.array([j for _, j, _ in schedule])[path[:t], None]
    proposed = pre.copy()
    for _ in range(32):
        proposed = np.maximum(proposed+STEP/32*(c*R(proposed)-2*proposed/DEG), 0.)
        if arm == 'trace':
            proposed[:, WALL] = pre[:, WALL]
        assert proposed.max() < 6.
    expected = np.where(proposed < .08, 0., proposed)
    dead = expected[:, :N] <= .08
    expected[:, N:][dead[:, :-1] | dead[:, 1:]] = 0.
    error = float(max(abs(proposed-raw).max(), abs(expected-post).max()))
    assert error < 1e-11
    failed = np.flatnonzero(raw[-1] <= .08)
    lost = not active(post[-1])
    assert lost == bool(len(failed)) and (lost or t == len(path))

    clipped = np.any(blocks <= 0, axis=1)
    change = abs(post-pre)
    if arm == 'trace':
        change = np.delete(change, WALL, axis=1)
    stages = []
    for s, (x, j, _) in enumerate(schedule):
        ids = np.flatnonzero(path[:t] == s)
        if not len(ids):
            break
        last = ids[-1]
        died = lost and last == t-1
        tail = ids[-TAIL:]
        stages.append(dict(stage=s, x=x, j=j, updates=len(ids), lost=bool(died),
                           clipped_blocks=int(clipped[ids].sum()),
                           min_tail_motion=None if died else float(change[tail].max(axis=0).min()),
                           entry_mean=float(pre[ids[0], WALL].mean()),
                           end_mean=None if died else float(post[last, WALL].mean()),
                           tail_mean=None if died else float(post[tail][:, WALL].mean())))
    return dict(rep=i, seed=SEEDS[arm][i], updates=t, lost=lost, stages=stages,
                wall_first=bool(lost and set(failed) <= set(WALL)),
                initial_crossings=failed.tolist(), proposal=raw[-1].tolist() if lost else None,
                max_error=error, source_error=source_error, clipped_blocks=int(clipped.sum()))


def _node(q, rows, histories):
    """Pool the last 24 post states and corresponding raw loop blocks at one x."""
    stages = [q if i < 4 else len(X)-1-q for i in range(REPS)]
    data = [h['stages'][s] for h, s in zip(histories, stages)]
    tails = [slice(end-TAIL, end) for end in (TRACE_STEPS*(s+1) for s in stages)]
    k = np.stack([r['post'][t] for r, t in zip(rows, tails)])
    p = np.stack([_blocks(r)[t] for r, t in zip(rows, tails)])
    x = float(X[q])
    loads = 2*x/(6*R(x))-(p @ A[WALL].T).mean(axis=(1, 2))
    j_gap = float(abs(loads[:4].mean()-loads[4:].mean()))

    def mean(z):
        return z.mean(axis=(0, 1))

    avg = mean(k)
    candidate = (avg+avg[mirror(N)])/2
    candidate[WALL] = x
    delta = dict(direction=mean(k[:4])-mean(k[4:]), start=mean(k[::2])-mean(k[1::2]),
                 reflection=avg-candidate)
    for direction, subset in (('up', k[:4]), ('down', k[4:])):
        delta[direction] = mean(subset[:, :TAIL//2])-mean(subset[:, TAIL//2:])
    gaps = {name: [float(abs(v[:N]).max()), float(abs(v[N:]).max())]
            for name, v in delta.items()}
    largest = np.max(list(gaps.values()), axis=0)
    clipped = sum(s['clipped_blocks'] for s in data)
    motion = min(s['min_tail_motion'] for s in data)
    ok = not clipped and motion > 1e-9 and j_gap < .005 and np.all(largest < [.03, .003])
    return dict(x=x, K=candidate.tolist(), j=float(loads.mean()), ok=bool(ok),
                j_gap=j_gap, K_gaps=gaps, max_gaps=largest.tolist(),
                clipped_blocks=clipped, min_tail_motion=motion)


def inspect_group(arm, rows, initial):
    """Replay all eight chains. Free-stage means describe stage completers only."""
    assert len(rows) == REPS
    histories = [_replay(arm, i, r, initial) for i, r in enumerate(rows)]
    updates = sum(h['updates'] for h in histories)
    losses = sum(h['lost'] for h in histories)
    result = dict(updates=updates, sweeps=BURN*REPS+BLOCK*updates, histories=histories,
                  losses=losses, wall_first=sum(h['wall_first'] for h in histories),
                  max_error=max(h['max_error'] for h in histories),
                  source_error=max(h['source_error'] for h in histories))
    if arm == 'trace':
        nodes = [] if losses else [_node(q, rows, histories) for q in range(len(X))]
        return dict(result, nodes=nodes)

    stages, paired = [], []
    for s, (_, j, budget) in enumerate(_schedule(arm, 0)):
        entries = [h['stages'][s] for h in histories if len(h['stages']) > s]
        done = [r for r in entries if not r['lost']]
        stages.append(dict(stage=s, j=j, budget=budget, entered=len(entries), survived=len(done),
                           lost=len(entries)-len(done),
                           end_mean=float(np.mean([r['end_mean'] for r in done])) if done else None,
                           tail_mean=float(np.mean([r['tail_mean'] for r in done])) if done else None))
    for h in histories:
        visits = [s['tail_mean'] for s in h['stages'] if s['j'] == .017 and not s['lost']]
        if len(visits) == 2:
            down, up = visits
            paired.append(dict(rep=h['rep'], descending=down, ascending=up,
                               descending_minus_ascending=down-up))
    return dict(result, stages=stages, paired_017=paired)
