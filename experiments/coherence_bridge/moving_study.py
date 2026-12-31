"""CB-003Q. Fresh large-box starts, unchanged CB-003P dynamics, offline forecasts."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import mpmath
import numpy as np
import scipy

import exchange_study as previous
import interacting_engine as engine
from corridor_paths import _pair
from exchange_paths import (A, ARMS, BLOCK, COUNTS, L, LIMIT, MODES, N, PERIOD, PUSH,
                            REPEATS, SIZE, WALL, _inspect, _launch, _loops, _path,
                            beta, warmup, weights)
from exchange_verdict import evaluate
from extract_slab import PIN
from matched_balance import anchors
from matched_paths import _digest
from thickness_study import clean, encode, manifest
from thickness_turn import calibration

HERE = Path(__file__).resolve().parent
BUNDLE = previous.BUNDLE + ('moving_study.py', 'moving_score.py', 'moving_calibration.py',
                            'inputs/response-003q.json', 'MovingWall.lean', 'moving_audit.py',
                            'cb-003q.md', 'review-003q.md')


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def design():
    """Keep the paired loads and preparation strata. Replace all microscopic seeds."""
    starts, keys, old = [], [], []
    for s in previous.design():
        b, i = s['batch'], s['rep']
        key, groups = previous.paths.seeds(b, i)
        old.extend([key, *groups[0], *groups[1]])
        base = 89300000 + 1000*b + 10*i
        releases = [[base+1+3*r+a for a in range(3)] for r in range(2)]
        keys.extend([base, *releases[0], *releases[1]])
        starts.append(dict(batch=b, rep=i, j=s['j'], warm_seed=base, release_seeds=releases))
    assert len(keys) == len(set(keys)) == 224 and set(keys).isdisjoint(old)
    return starts


def sample(lib, start, k):
    b, i, key = start['batch'], start['rep'], start['warm_seed']
    j, releases = start['j'], start['release_seeds']
    warm = engine.Chain(lib, L, N, key, hot=bool(i%2), T=PERIOD)
    source = beta(k)
    p = np.array([_loops(warm.step(source[:N], source[N:])) for _ in range(warmup(i))])
    row = dict(case=np.array([N,L,PERIOD,b,i,key]), j=np.array(j), warm_K=k,
               warm_beta=source, warm_plaq=p, release_seeds=np.array(releases))
    hashes, launches = [_digest(warm)], []
    for rep, group in zip(REPEATS, releases, strict=True):
        for a, (arm, seed) in enumerate(zip(ARMS, group, strict=True)):
            copies = _pair(lib, warm, PERIOD, seed)
            for mode, chain in zip(MODES, copies, strict=True):
                hashes.append(_digest(chain))
                launches.append(_loops(chain.measure()))
                assert (hashes[-1] == hashes[0]).all() and (launches[-1] == p[-1]).all()
                path = _path(chain, _launch(k, (a-1)*PUSH), j, mode, None)
                row.update({f'{mode}_{rep}_{arm}_{field}':v for field,v in path.items()})
    row.update(launch_sha256=np.stack(hashes), launch_plaq=np.stack(launches))
    return row


def inspect_world(row, start, k):
    b, i, key = start['batch'], start['rep'], start['warm_seed']
    j, releases = start['j'], start['release_seeds']
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'], [N,L,PERIOD,b,i,key])
    np.testing.assert_array_equal(row['release_seeds'], releases)
    np.testing.assert_array_equal(row['j'], j)
    np.testing.assert_array_equal(row['warm_K'], k)
    np.testing.assert_allclose(row['warm_beta'], (k*weights(N)) @ A/COUNTS, atol=1e-10, rtol=0)
    count = len(MODES)*len(ARMS)*len(REPEATS)
    hashes, p = row['launch_sha256'], row['warm_plaq']
    assert hashes.shape == (count+1,32) and (hashes == hashes[0]).all()
    assert p.shape == (warmup(i),SIZE) and row['launch_plaq'].shape == (count,SIZE)
    assert (row['launch_plaq'] == p[-1]).all()
    alignment = float((A @ np.maximum(p[-1],0.))[WALL].mean())
    for rep, arm in product(REPEATS, ARMS):
        np.testing.assert_array_equal(row[f'full_{rep}_{arm}_plaq'][:BLOCK],
                                      row[f'elastic_{rep}_{arm}_plaq'][:BLOCK])
    schedules, sweeps = [], warmup(i)
    for mode, rep in product(MODES, REPEATS):
        arms = [_inspect(row,mode,rep,arm,_launch(k,(a-1)*PUSH),j,None)
                for a,arm in enumerate(ARMS)]
        group = dict(name=mode, repeat=rep, j=j, block=BLOCK, arms=arms)
        for arm in arms:
            arm['ledger'] = previous.ledger(row, group, arm)
        schedules.append(group)
        sweeps += BLOCK*sum(a['updates'] for a in arms)
    return dict(period=PERIOD, batch=b, rep=i, hot=bool(i%2), warmup=warmup(i),
                warm_seed=key, release_seeds=releases, launch_sha256=hashes[0].tobytes().hex(),
                alignment=alignment, sweeps=sweeps, schedules=schedules)


def rebuild(out, starts):
    from moving_score import tracking

    assert len(list(out.glob('*.npz'))) == len(starts) == 32
    k = anchors()[1]
    worlds = []
    for s in starts:
        b, i = s['batch'], s['rep']
        with np.load(out/f'world-{b}-{i}.npz', allow_pickle=False) as f:
            worlds.append(inspect_world(dict(f), s, k))
    hashes = {w['launch_sha256'] for w in worlds}
    assert len(hashes) == 32 and hashes.isdisjoint(s['launch_sha256'] for s in previous.design())
    arms = [a for w in worlds for g in w['schedules'] for a in g['arms']]
    assert len(arms) == 384
    checks = json.loads((out/'checks.json').read_bytes())
    gates = dict(engine=all(max(c['direct_error'],c['gauge_error'],c['column_vertical_error'])<1e-11
                            and c['column_action_error']<1e-8 for c in checks['boxes']),
                 response=all(checks['turn']['checks'].values()),
                 paths=all(a['min_motion']>1e-9 and a['source_error']<1e-10 and a['max_error']<1e-11
                           and not a['clipped_blocks'] for a in arms),
                 ledger=all(a['ledger'] is not None and a['ledger']['max_residual']<1e-9 for a in arms),
                 complete=all(a['updates']==LIMIT and not a['lost'] for a in arms))
    result = evaluate(worlds, float(k[0]), gates)
    return dict(checks=gates, worlds=worlds, paths=len(arms), lost=sum(a['lost'] for a in arms),
                sweeps=sum(w['sweeps'] for w in worlds), updates=sum(a['updates'] for a in arms),
                result=result, tracking=tracking(out, worlds) if result['eligible'] else None)


def run(head, foundation, out):
    clean(HERE, head)
    clean(foundation, PIN)
    starts = design()
    k = anchors()[1]
    meta = dict(head=head, pre_run_bundle_sha256=bundle(), foundation=PIN,
                source_sha256=engine.SHA256, python=sys.version.split()[0],
                clang=subprocess.check_output(['clang','--version'],text=True).splitlines()[0],
                numpy=np.__version__, scipy=scipy.__version__, mpmath=mpmath.__version__)
    out.mkdir(parents=True, exist_ok=False)
    (out/'lock.json').write_bytes(encode(meta))
    print(meta, flush=True)
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=8) as pool:
        lib = engine.compile_engine(foundation, tmp)
        boxes = [engine._check_box(lib, L, PERIOD)]
        (out/'checks.json').write_bytes(encode(dict(boxes=boxes, turn=calibration())))
        tasks = {}
        for s in starts:
            b, i = s['batch'], s['rep']
            tasks[pool.submit(sample, lib, s, k)] = out/f'world-{b}-{i}.npz'
        for f in as_completed(tasks):
            np.savez_compressed(tasks[f], **f.result())
            print('Recorded', tasks[f].name, flush=True)
    summary = rebuild(out, starts)
    (out/'summary.json').write_bytes(encode(summary))
    clean(HERE, head)
    clean(foundation, PIN)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(summary['checks'], summary['paths'], summary['sweeps'], summary['lost'])


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        out = Path(sys.argv[2])
        meta = json.loads((out/'lock.json').read_bytes())
        assert meta['pre_run_bundle_sha256'] == bundle() and meta['foundation'] == PIN
        assert manifest(out) == (out/'SHA256SUMS').read_text()
        assert encode(rebuild(out, design())) == (out/'summary.json').read_bytes()
        print('Rebuilt fresh-start releases, living paths, work, paired recovery and tracking scores.')
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
