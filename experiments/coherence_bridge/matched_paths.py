"""CB-003I. A sudden wall kick, its opposite and an unpushed copy.

One independent triplet per archive. The warm chain supplies links only.
Each copy starts a fresh generator at the same seed. Heatbath rejection can
change the number of draws, so later streams need not stay synchronized.
"""
from hashlib import sha256
from itertools import combinations

import numpy as np

import interacting_engine as engine
from interacting_clr import R
from load_paths import A, BLOCK, BOX, COUNTS, DEG, L, N, SIZE, STEP, T, WALL, _advance
from thickness import active, beta, weights

REPS, BURN, LIMIT, PUSH = 16, 128, 64, .02
ARMS = ('minus', 'center', 'plus')


def seeds(side, i):
    assert side in (0, 1) and 0 <= i < REPS
    return 89092000+100*side+i, 89093000+100*side+i


def _loops(measurement):
    h, v = measurement[:2]
    return np.r_[h.mean(axis=0), v.mean(axis=0)]


def _digest(chain):
    digest = sha256()
    for links in chain._links:
        digest.update(links)
    return np.frombuffer(digest.digest(), dtype=np.uint8)


def _fork(lib, warm, seed):
    # Keep the existing C pointers valid by copying into the allocated arrays.
    paths = [engine.Chain(lib, L, N, seed, hot=False, T=T) for _ in ARMS]
    for path in paths:
        for src, dst in zip(warm._links, path._links, strict=True):
            np.copyto(dst, src)
    for a, b in combinations([warm, *paths], 2):
        assert not any(np.shares_memory(x, y) for x in a._links for y in b._links)
    hashes = np.stack([_digest(c) for c in [warm, *paths]])
    assert (hashes == hashes[0]).all()
    return paths, hashes


def _launch(k, shift):
    state = np.array(k, dtype=float)
    assert state.shape == (SIZE,) and state[0] == state[N-1]
    state[WALL] += shift
    assert active(state)
    return state


def _path(chain, state, j):
    # Record coefficients once per block and all measured loops per sweep.
    betas, loops, before, proposals, after = [], [], [], [], []
    for _ in range(LIMIT):
        b = beta(state)
        before.append(state)
        betas.append(b)
        block = [_loops(chain.step(b[:N], b[N:])) for _ in range(BLOCK)]
        loops.extend(block)
        raw, state = _advance(state, np.mean(block, axis=0), None, j)
        proposals.append(raw)
        after.append(state)
        if not active(state):
            break
    return dict(beta=np.array(betas), plaq=np.array(loops), pre=np.array(before),
                proposal=np.array(proposals), post=np.array(after))


def sample(lib, side, i, k, j):
    """Warm the fixed center as a baseline, then let all couplings evolve."""
    warm_seed, release_seed = seeds(side, i)
    center = _launch(k, 0.)
    warm = engine.Chain(lib, L, N, warm_seed, hot=bool(i%2), T=T)
    b = beta(center)
    p = np.array([_loops(warm.step(b[:N], b[N:])) for _ in range(BURN)])
    paths, hashes = _fork(lib, warm, release_seed)
    launch = np.stack([_loops(c.measure()) for c in paths])
    assert (launch == p[-1]).all()
    row = dict(case=np.array([*BOX, side, i, warm_seed, release_seed]), j=np.array(j),
               warm_K=center, warm_beta=b, warm_plaq=p, launch_plaq=launch,
               launch_sha256=hashes)
    for arm, path, shift in zip(ARMS, paths, (-PUSH, 0., PUSH), strict=True):
        values = _path(path, _launch(center, shift), j)
        row.update({arm+'_'+key: value for key, value in values.items()})
    return row


def _inspect(row, arm, initial, j):
    """Independently reconstruct the source map, raw Euler steps and first exit."""
    pre, source, p, raw, post = (row[arm+'_'+key] for key in
                                  ('pre', 'beta', 'plaq', 'proposal', 'post'))
    t = len(pre)
    assert 0 < t <= LIMIT and pre.shape == raw.shape == post.shape == source.shape == (t, SIZE)
    assert p.shape == (BLOCK*t, SIZE) and active(pre)
    np.testing.assert_array_equal(pre, np.vstack((initial, post[:-1])))
    source_error = float(abs(source-(pre*weights(N)) @ A/COUNTS).max())
    assert source_error < 1e-10
    blocks = p.reshape(t, BLOCK, SIZE).mean(axis=1)
    c = np.maximum(blocks, 0.) @ A.T
    c[:, WALL] += j
    proposed = pre.copy()
    for _ in range(32):
        rate = c*R(proposed)-2*proposed/DEG
        proposed = np.maximum(proposed+STEP/32*rate, 0.)
        assert proposed.max() < 6.
    expected = np.where(proposed < .08, 0., proposed)
    dead = expected[:, :N] <= .08
    expected[:, N:][dead[:, :-1] | dead[:, 1:]] = 0.
    error = float(max(abs(proposed-raw).max(), abs(expected-post).max()))
    assert error < 1e-11
    failed = np.flatnonzero(raw[-1] <= .08)
    lost = not active(post[-1])
    assert lost == bool(len(failed)) and (lost or t == LIMIT)
    # The failed proposal stays in the archive but never enters a mean.
    alive = pre if lost else np.vstack((pre, post[-1]))
    return dict(arm=arm, updates=t, lost=lost, initial_crossings=failed.tolist(),
                wall_first=bool(lost and set(failed) <= set(WALL)),
                wall_mean=alive[:, WALL].mean(axis=1).tolist(),
                clipped_blocks=int(np.any(blocks <= 0, axis=1).sum()),
                min_motion=float(abs(raw-pre).max(axis=0).min()),
                max_error=error, source_error=source_error)


def inspect_triplet(row, side, i, k, j):
    """Use only the stored measurements, planned launch and prescribed load."""
    warm_seed, release_seed = seeds(side, i)
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'], [*BOX, side, i, warm_seed, release_seed])
    np.testing.assert_array_equal(row['j'], j)
    np.testing.assert_array_equal(row['warm_K'], k)
    np.testing.assert_allclose(row['warm_beta'], (k*weights(N)) @ A/COUNTS, atol=1e-10, rtol=0)
    hashes, p = row['launch_sha256'], row['warm_plaq']
    assert hashes.shape == (4, 32) and (hashes == hashes[0]).all()
    assert p.shape == (BURN, SIZE) and row['launch_plaq'].shape == (3, SIZE)
    assert (row['launch_plaq'] == p[-1]).all()
    alignment = float((A @ np.maximum(p[-1], 0.))[WALL].mean())
    arms = [_inspect(row, arm, _launch(k, shift), j)
            for arm, shift in zip(ARMS, (-PUSH, 0., PUSH), strict=True)]
    return dict(side=side, rep=i, hot=bool(i%2), warm_seed=warm_seed, release_seed=release_seed,
                alignment=alignment, launch_sha256=hashes[0].tobytes().hex(), arms=arms,
                sweeps=BURN+BLOCK*sum(a['updates'] for a in arms))
