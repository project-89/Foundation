"""CB-003E. Matched living run, independent fixed-K controls and source challenge."""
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
from interacting_clr import check_table, update
from extract_slab import PIN
from stiffness import (BOXES, N, D, REPS, BURN, BLOCK, STEP, UPDATES, EQUIL, RECORD, THRESHOLD,
                       start, beta, direct_beta, active, live, evaluate, direction, shift_check)

HERE = Path(__file__).resolve().parent
DATA = 'inputs/slab-003b.json'
BUNDLE = (DATA, 'extract_slab.py', 'slab_spectrum.py', 'slab_clr.py', 'interacting_engine.py',
          'interacting_clr.py', 'stiffness.py', 'stiffness_study.py', 'Stiffness.lean',
          'ReciprocalGap.lean', 'cb-003e.md', 'review-003e.md')
ARMS = ('live', 'control', 'plus', 'minus')
PROBE_BURN, PROBE_SAMPLES = 96, 128


def encode(x):
    return (json.dumps(x, allow_nan=False, sort_keys=True, indent=2)+'\n').encode()


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def clean(root, head):
    def git(*args):
        return subprocess.check_output(['git', '-C', root, *args], text=True).strip()
    if git('rev-parse', 'HEAD') != head or git('status', '--porcelain', '--untracked-files=all'):
        raise RuntimeError('Expected clean checkout at '+head)


def background():
    raw = (HERE/DATA).read_bytes()
    assert sha256(raw).hexdigest() == 'eb42c993d5b2a298e60580f3c829d0a245abd0fb5ccc573ffa8f0044a135ff12'
    archive = json.loads(raw)
    assert archive['foundation'] == PIN
    row, = [r for r in archive['profiles'] if r['N5'] == N and r['xi_geom'] == 10.
            and r['init_mode'] == 'cold']
    return np.array(row['Kh_final_by_s']+row['Kv_final_by_s'])


def seed(box, arm, i):
    return 89050000 + 1000*BOXES.index(box) + 100*ARMS.index(arm) + i


def name(box, arm, i):
    return f'L{box[0]}-T{box[1]}-{arm}-{i}.npz'


def cases():
    return [(box, arm, i) for box in BOXES for arm in (ARMS if box == BOXES[0] else ARMS[:2])
            for i in range(REPS)]


def manifest(out):
    files = ['lock.json', 'checks.json', 'summary.json']+[name(*c) for c in cases()]
    return ''.join(sha256((out/f).read_bytes()).hexdigest()+'  '+f+'\n' for f in files)


def sample(lib, out, box, arm, i, initial):
    L, T = box
    key = seed(box, arm, i)
    chain = engine.Chain(lib, L, N, key, hot=bool(i%2), T=T)
    k = start(initial, i) if arm == 'live' else initial
    p, states, weights = [], [k], []

    def sweeps(count, x):
        b = beta(x)
        weights.append(b)
        for _ in range(count):
            h, v, *_ = chain.step(b[:N], b[N:])
            p.append(np.r_[h.mean(axis=0), v.mean(axis=0)])

    if arm == 'live':
        sweeps(BURN, k)
        for _ in range(UPDATES):
            sweeps(BLOCK, k)
            k = update(k, np.mean(p[-BLOCK:], axis=0), STEP)
            states.append(k)
            if not active(k):
                break
    else:
        sweeps(EQUIL+RECORD if arm == 'control' else PROBE_BURN+PROBE_SAMPLES, k)
    path = out/name(box, arm, i)
    np.savez_compressed(path, case=[L, T, ARMS.index(arm), i, key], plaq=p, K=states, beta=weights)
    return path.name


def read(out, box, arm, expected=None):
    rows = []
    for i in range(REPS):
        with np.load(out/name(box, arm, i), allow_pickle=False) as f:
            case, p, ks, weights = (f[k] for k in ('case', 'plaq', 'K', 'beta'))
        assert list(case) == [*box, ARMS.index(arm), i, seed(box, arm, i)]
        assert p.ndim == 2 and p.shape[1] == D and ks.shape[1] == D
        assert all(np.isfinite(x).all() for x in (p, ks, weights))
        if arm == 'live':
            src = np.vstack((ks[0], ks[:-1]))
            rows.append((p, ks))
        else:
            src = expected[None, :]
            np.testing.assert_array_equal(ks, src)
            warm, count = (EQUIL, RECORD) if arm == 'control' else (PROBE_BURN, PROBE_SAMPLES)
            assert len(p) == warm+count
            rows.append(p[warm:])
        np.testing.assert_allclose(weights, np.stack([direct_beta(k) for k in src]),
                                   atol=1e-10, rtol=0)
    return rows if arm == 'live' else np.stack(rows)


def volume(box):
    return box[1]*box[0]**3//2


def probe_settings(k, box, p):
    amp, dk = direction(k, volume(box), p)
    return {'plus': k+amp*dk, 'minus': k-amp*dk}


def describe(out, box):
    k, living = live(read(out, box, 'live'), background())
    p = read(out, box, 'control', k)
    result = evaluate(k, volume(box), p)
    test = None
    if box == BOXES[0]:
        probes = {arm:read(out, box, arm, x) for arm, x in probe_settings(k, box, p).items()}
        test = shift_check(k, volume(box), p, **probes)
    if living['status'] != 'SETTLED':
        status = living['status']
    elif not result['steady']:
        status = 'UNRESOLVED_EQUILIBRIUM'
    elif test and not test['consistent']:
        status = 'SOURCE_DISAGREEMENT'
    elif result['sensitivity_max'] < THRESHOLD:
        status = 'BELOW_SCREEN'
    elif result['min_estimate'] > 1:
        status = 'NEGATIVE_STATIC_DIRECTION'
    elif result['min_estimate'] >= THRESHOLD and result['sensitivity_max'] < 1:
        status = 'NEAR_THRESHOLD'
    else:
        status = 'UNRESOLVED_MARGIN'
    return dict(L=box[0], T=box[1], living=living, fixed=result, probe=test, status=status)


def summarize(out):
    meta = json.loads((out/'lock.json').read_bytes())
    assert meta['pre_run_bundle_sha256'] == bundle()
    assert len({seed(*c) for c in cases()}) == len(cases())
    checks = json.loads((out/'checks.json').read_bytes())
    boxes = [describe(out, box) for box in BOXES]
    gates = dict(engine=all(max(x['direct_error'], x['gauge_error'], x['column_vertical_error'])
                            < 1e-11 and x['column_action_error'] < 1e-8 for x in checks['boxes']),
                 spline=all(abs(x['direct'][0]-x['spline']) < 1e-7 and
                            abs(x['direct'][1]-x['derivative']) < 2e-6 for x in checks['table']),
                 living=all(b['living']['max_update_error'] < 1e-12 and
                            b['living']['max_change'] > 1e-8 for b in boxes),
                 normalization=all(b['fixed']['passed'] for b in boxes))
    labels = {b['status'] for b in boxes}
    verdict = next(iter(labels)) if len(labels) == 1 else 'BOX_DEPENDENT'
    return dict(checks=gates, boxes=boxes, verdict=verdict if all(gates.values())
                else 'UNRESOLVED_NUMERICS')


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
        checks = dict(boxes=engine.validate(lib), table=check_table())
        (out/'checks.json').write_bytes(encode(checks))

        def batch(inputs):
            tasks = [pool.submit(sample, lib, out, box, arm, i, k)
                     for box, arm, k in inputs for i in range(REPS)]
            for task in as_completed(tasks):
                print('Recorded', task.result(), flush=True)

        k0 = background()
        batch([(b, 'live', k0) for b in reversed(BOXES)])
        centers = {b:live(read(out, b, 'live'), k0)[0] for b in BOXES}
        batch([(b, 'control', centers[b]) for b in reversed(BOXES)])
        box = BOXES[0]
        p = read(out, box, 'control', centers[box])
        batch([(box, arm, x) for arm, x in probe_settings(centers[box], box, p).items()])
    summary = summarize(out)
    (out/'summary.json').write_bytes(encode(summary))
    clean(HERE, head)
    clean(foundation, PIN)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(summary['verdict'], summary['checks'])


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        out = Path(sys.argv[2])
        assert manifest(out) == (out/'SHA256SUMS').read_text()
        assert encode(summarize(out)) == (out/'summary.json').read_bytes()
        print('All seeds, hashes, update histories, weights and summary values reproduced.')
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
