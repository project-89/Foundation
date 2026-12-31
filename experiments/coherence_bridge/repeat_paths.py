"""CB-003K. Recreate J's microscopic starts with fresh streams for every copy.

The main archive contains A, B and short. A separate confirmation call
rebuilds the same warm state from its seed and runs C alone.
"""
import numpy as np

import interacting_engine as engine
import reliable_paths as prior
from load_paths import A, BOX, COUNTS, L, N, SIZE, T, WALL
from matched_paths import ARMS, _launch, _loops
from reliable_paths import BATCHES, LIMIT, PUSH, REPS, warmup
from thickness import beta, weights

MAIN = (('A',16), ('B',16), ('short',4))
CONFIRM = (('C',16),)


def seeds(batch, i, confirm=False):
    """Reserve 12 distinct stream slots per state, including the held-out fork."""
    key = prior.seeds(batch,i)[0]
    base = 89120000+1000*batch+16*i
    stages = (3,) if confirm else (0,1,2)
    return key, [[base+3*s+a for a in range(3)] for s in stages]


def sample(lib, batch, i, k, j, expected_hash, confirm=False):
    """Warm a fixed baseline. After the fork all couplings evolve freely."""
    key, releases = seeds(batch,i,confirm)
    center = _launch(k,0.)
    warm = engine.Chain(lib,L,N,key,hot=bool(i%2),T=T)
    b = beta(center)
    p = np.array([_loops(warm.step(b[:N],b[N:])) for _ in range(warmup(i))])
    copies, hashes = prior._fork(lib,warm,releases)
    assert hashes[0].tobytes().hex() == expected_hash
    launch = np.stack([_loops(c.measure()) for c in copies])
    assert (launch == p[-1]).all()
    row = dict(case=np.array([*BOX,batch,i,key]), j=np.array(j), warm_K=center,
               warm_beta=b, warm_plaq=p, launch_sha256=hashes, launch_plaq=launch,
               release_seeds=np.array(releases))
    for s,(name,block) in enumerate(CONFIRM if confirm else MAIN):
        for a,arm in enumerate(ARMS):
            state = _launch(center,(a-1)*PUSH)
            path = prior._path(copies[3*s+a],state,j,block)
            row.update({f'{name}_{arm}_{field}':v for field,v in path.items()})
    return row


def inspect_world(row, batch, i, k, j, expected_hash, confirm=False):
    """Reconstruct launched profiles, update steps and first exits from raw loops."""
    key, releases = seeds(batch,i,confirm)
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'],[*BOX,batch,i,key])
    np.testing.assert_array_equal(row['release_seeds'],releases)
    np.testing.assert_array_equal(row['j'],j)
    np.testing.assert_array_equal(row['warm_K'],k)
    np.testing.assert_allclose(row['warm_beta'],(k*weights(N)) @ A/COUNTS,atol=1e-10,rtol=0)
    count = 3*len(releases)
    hashes, p = row['launch_sha256'], row['warm_plaq']
    assert hashes.shape == (count+1,32) and (hashes == hashes[0]).all()
    digest = hashes[0].tobytes().hex()
    assert digest == expected_hash
    assert p.shape == (warmup(i),SIZE) and row['launch_plaq'].shape == (count,SIZE)
    assert (row['launch_plaq'] == p[-1]).all()
    alignment = float((A @ np.maximum(p[-1],0.))[WALL].mean())
    schedules, sweeps = [],warmup(i)
    for name,block in (CONFIRM if confirm else MAIN):
        # J's replay keys use block length. A and B need separate views.
        view = {f'b{block}_{arm}_{field}':row[f'{name}_{arm}_{field}']
                for arm in ARMS for field in ('pre','beta','plaq','proposal','post')}
        arms = [prior._inspect(view,block,arm,_launch(k,shift),j)
                for arm,shift in zip(ARMS,(-PUSH,0.,PUSH),strict=True)]
        schedules.append(dict(name=name,block=block,arms=arms))
        sweeps += block*sum(a['updates'] for a in arms)
    return dict(batch=batch, rep=i, hot=bool(i%2), warmup=warmup(i), warm_seed=key,
                release_seeds=releases, launch_sha256=digest, alignment=alignment,
                sweeps=sweeps, schedules=schedules)
