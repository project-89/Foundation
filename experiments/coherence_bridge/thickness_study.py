"""CB-003F. Locked thickness scan, fresh controls and approach to first wall exit."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import mpmath
import numpy as np
import scipy

import interacting_engine as engine
from interacting_clr import alignment, update
from extract_slab import PIN
from thickness import (PRIMARY, BOXES, REPS, BURN, BLOCK, LIMIT, STEP, WARM, RECORD,
                       weights, start, active, beta, living, landmarks, response, decision)
from thickness_turn import calibration

HERE = Path(__file__).resolve().parent
DATA = 'inputs/slab-003b.json'
BUNDLE = (DATA, 'extract_slab.py', 'slab_spectrum.py', 'slab_clr.py', 'interacting_clr.py',
          'interacting_engine.py', 'thickness.py', 'thickness_turn.py', 'thickness_study.py',
          'WallTurn.lean', 'cb-003f.md', 'review-003f.md')
ARMS = ('live', 'control', 'path0', 'path1', 'path2', 'path3')


def encode(x):
    return (json.dumps(x, allow_nan=False, sort_keys=True, indent=2)+'\n').encode()


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def clean(root, head):
    def git(*args):
        return subprocess.check_output(['git', '-C', root, *args], text=True).strip()
    if git('rev-parse', 'HEAD') != head or git('status', '--porcelain', '--untracked-files=all'):
        raise RuntimeError('Expected clean checkout at '+head)


def reference():
    raw = (HERE/DATA).read_bytes()
    assert sha256(raw).hexdigest() == 'eb42c993d5b2a298e60580f3c829d0a245abd0fb5ccc573ffa8f0044a135ff12'
    archive = json.loads(raw)
    assert archive['foundation'] == PIN
    row, = [r for r in archive['profiles'] if r['N5'] == 12 and r['xi_geom'] == 10.
            and r['init_mode'] == 'cold']
    return np.array(row['Kh_final_by_s']+row['Kv_final_by_s'])


def seed(box, arm, i):
    return 89060000+1000*BOXES.index(box)+100*ARMS.index(arm)+i


def name(box, arm, i):
    return 'N%d-L%d-T%d-%s-%d.npz' % (*box, arm, i)


def manifest(out):
    files = ['lock.json', 'checks.json', 'summary.json']+sorted(p.name for p in out.glob('*.npz'))
    return ''.join(sha256((out/f).read_bytes()).hexdigest()+'  '+f+'\n' for f in files)


def sample(lib, out, box, arm, i, initial):
    n, l, t = box
    key = seed(box, arm, i)
    chain = engine.Chain(lib, l, n, key, hot=bool(i%2), T=t)
    k = start(initial, n, i) if arm == 'live' else initial
    p, ks, betas = [], [k], []

    def sweeps(count, state):
        b = beta(state)
        betas.append(b)
        for _ in range(count):
            h, v, *_ = chain.step(b[:n], b[n:])
            p.append(np.r_[h.mean(axis=0), v.mean(axis=0)])

    if arm == 'live':
        sweeps(BURN, k)
        for _ in range(LIMIT):
            sweeps(BLOCK, k)
            k = update(k, np.mean(p[-BLOCK:], axis=0), STEP)
            ks.append(k)
            if not active(k):
                break
    else:
        sweeps(WARM+RECORD, k)
    path = out/name(box, arm, i)
    np.savez_compressed(path, case=[*box, ARMS.index(arm), i, key], plaq=p, K=ks, beta=betas)
    return path.name, len(p)


def read(out, box, arm, initial):
    n = box[0]
    rows = []
    a = alignment(np.ones(2*n-1))[0]
    counts = np.r_[np.full(n, 10.), np.full(n-1, 5.)]
    for i in range(REPS):
        with np.load(out/name(box, arm, i), allow_pickle=False) as f:
            case, p, ks, coeff = (f[k] for k in ('case', 'plaq', 'K', 'beta'))
        assert list(case) == [*box, ARMS.index(arm), i, seed(box, arm, i)]
        assert all(np.isfinite(x).all() for x in (p, ks, coeff))
        if arm == 'live':
            np.testing.assert_array_equal(ks[0], start(initial, n, i))
            source = np.vstack((ks[0], ks[:-1]))
            rows.append((p, ks))
        else:
            source = initial[None, :]
            np.testing.assert_array_equal(ks, source)
            assert p.shape == (WARM+RECORD, 2*n-1)
            rows.append(p[WARM:])
        np.testing.assert_allclose(coeff, (source*weights(n)) @ a / counts, atol=1e-10, rtol=0)
    return rows if arm == 'live' else np.stack(rows)


def plan(out, table):
    # Choose every control before examining any control data.
    ref = reference()
    paths = {box:read(out, box, 'live', ref) for box in BOXES}
    live = {box:living(box, x, table) for box, x in paths.items()}
    jobs = [(box, 'control', np.array(live[box]['candidate']))
            for box in reversed(BOXES) if 'candidate' in live[box]]
    failed = [b for b in PRIMARY if live[b]['status'] == 'ALL_WALL_EXIT']
    if failed:
        b = failed[-1]
        jobs.extend((b, label, k) for label, k in landmarks(b[0], paths[b]).items())
    return live, jobs


def summarize(out):
    meta = json.loads((out/'lock.json').read_bytes())
    assert meta['pre_run_bundle_sha256'] == bundle()
    checks = json.loads((out/'checks.json').read_bytes())
    table = checks['turn']
    rows, jobs = plan(out, table)
    groups = [(box, 'live') for box in BOXES]+[(box, arm) for box, arm, _ in jobs]
    keys = [(box, arm, i) for box, arm in groups for i in range(REPS)]
    assert len({seed(*key) for key in keys}) == len(keys)
    assert set(p.name for p in out.glob('*.npz')) == {name(*key) for key in keys}
    probes, fixed = [], []
    for box, arm, k in jobs:
        data = response(box, k, read(out, box, arm, k), table)
        fixed.append(data)
        if arm == 'control':
            rows[box]['fixed'] = data
        else:
            probes.append(dict(N=box[0], L=box[1], T=box[2], arm=arm, fixed=data))
    for r in rows.values():
        r['verdict'] = decision(r, r.get('fixed'))
    stable = [b[0] for b in PRIMARY if rows[b]['verdict'] in ('BELOW_SCREEN', 'NEAR_THRESHOLD')]
    exits = [b[0] for b in PRIMARY if rows[b]['verdict'] == 'ALL_WALL_EXIT']
    bracket = None
    if stable and exits and max(exits)+1 == min(stable) and len(stable)+len(exits) == len(PRIMARY):
        bracket = [max(exits), min(stable)]
    phases = sorted({rows[b]['verdict'] for b in PRIMARY})
    histories = [path for r in rows.values() for path in r['histories']]
    gates = dict(engine=all(max(x['direct_error'], x['gauge_error'], x['column_vertical_error'])
                            < 1e-11 and x['column_action_error'] < 1e-8 for x in checks['boxes']),
                 turn=all(table['checks'].values()),
                 updates=all(x['max_error'] < 1e-11 for x in histories),
                 normalization=all(x['source_error'] < 1e-9 and x.get('eigen_error', 0.) < 1e-9
                                   for x in fixed))
    updates = sum(x['updates'] for x in histories)
    sweeps = BURN*len(histories)+BLOCK*updates+REPS*len(jobs)*(WARM+RECORD)
    return dict(checks=gates, primary_bracket=bracket if all(gates.values()) else None,
                labels=phases, chains=len(keys), sweeps=sweeps, updates=updates,
                boxes=list(rows.values()), transient=probes)


def run(head, foundation, out):
    clean(HERE, head)
    clean(foundation, PIN)
    meta = dict(head=head, pre_run_bundle_sha256=bundle(), foundation=PIN,
                source_sha256=engine.SHA256, python=sys.version.split()[0],
                clang=subprocess.check_output(['clang', '--version'], text=True).splitlines()[0],
                numpy=np.__version__, scipy=scipy.__version__, mpmath=mpmath.__version__)
    out.mkdir(parents=True, exist_ok=False)
    (out/'lock.json').write_bytes(encode(meta))
    print(meta, flush=True)
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=8) as pool:
        lib = engine.compile_engine(foundation, tmp)
        checks = dict(boxes=engine.validate(lib)+[engine._check_box(lib, 2, t) for t in (8, 16)], turn=calibration())
        (out/'checks.json').write_bytes(encode(checks))

        def batch(inputs):
            tasks = [pool.submit(sample, lib, out, box, arm, i, k)
                     for box, arm, k in inputs for i in range(REPS)]
            for task in as_completed(tasks):
                print('Recorded', *task.result(), flush=True)

        ref = reference()
        batch([(b, 'live', ref) for b in BOXES])
        rows, jobs = plan(out, checks['turn'])
        print('Completed living paths', [(b, x['losses']) for b, x in rows.items()], flush=True)
        batch(jobs)
    summary = summarize(out)
    (out/'summary.json').write_bytes(encode(summary))
    clean(HERE, head)
    clean(foundation, PIN)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(summary['checks'], summary['primary_bracket'], summary['labels'])


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        out = Path(sys.argv[2])
        assert manifest(out) == (out/'SHA256SUMS').read_text()
        assert encode(summarize(out)) == (out/'summary.json').read_bytes()
        print('Raw hashes, seeds, all update paths, source weights and summary reproduced.')
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
