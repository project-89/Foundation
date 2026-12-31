"""CB-003C. Locked living SU(5) two-channel pilot and deterministic reconstruction."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
import scipy
import mpmath
from extract_slab import PIN
import interacting_engine as engine
from interacting_clr import check_table, update
from interacting_stats import (BOXES, REPLICAS, BURN, SETTLE, SAMPLES, BATCH, ETA, N, RHO,
                               PARITY, case_seed, controls, summarize_box)


HERE = Path(__file__).resolve().parent
DATA = 'inputs/slab-003b.json'
BUNDLE = (DATA, 'extract_slab.py', 'slab_clr.py', 'slab_spectrum.py', 'TwoChannel.lean',
          'interacting_engine.py', 'interacting_free.py', 'interacting_clr.py',
          'interacting_stats.py', 'interacting_study.py', 'cb-003c.md', 'review-003c.md')


def encode(data):
    return (json.dumps(data, sort_keys=True, indent=2, allow_nan=False)+'\n').encode()


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def clean(root, lock):
    def git(*args):
        return subprocess.check_output(['git', '-C', root, *args], text=True).strip()
    if git('rev-parse', 'HEAD') != lock or git('status', '--porcelain', '--untracked-files=all'):
        raise RuntimeError('Need clean checkout at '+lock)


def background():
    data = json.loads((HERE/DATA).read_bytes())
    assert data['foundation'] == PIN
    p, = [r for r in data['profiles'] if r['N5'] == N and r['xi_geom'] == 10.
          and r['init_mode'] == 'cold']
    return np.array(p['Kh_final_by_s']+p['Kv_final_by_s'])


def jobs():
    return [(L, T, live, r) for L, T in reversed(BOXES)
            for live in (True, False) for r in range(REPLICAS)]


def filename(L, T, live, r):
    name = 'living' if live else 'control'
    return f'L{L}-T{T}-{name}-{r}.npz'


def sample(library, out, k0, L, T, live, r):
    seed = case_seed((L, T), live, r)
    chain = engine.Chain(library, L, N, seed, hot=bool(r%2), T=T)
    k = k0.copy()
    p = np.empty((BURN+SETTLE+SAMPLES, len(k)))
    history = [k.copy()]
    planes = np.empty((SAMPLES, 3, T, len(k)))
    for s in range(len(p)):
        h, v, a, b, x, y = chain.step(k[:N], RHO*k[N:])
        hv = np.column_stack((h, v))
        p[s] = hv.mean(axis=0)
        if s >= BURN+SETTLE:
            planes[s-BURN-SETTLE] = [hv, np.column_stack((a, b)), np.column_stack((x, y))]
        if s >= BURN and (s+1-BURN) % BATCH == 0:
            if live:
                k = update(k, p[s+1-BATCH:s+1].mean(axis=0), ETA)
            history.append(k.copy())
    file = out/filename(L, T, live, r)
    np.savez_compressed(file, plaq=p, couplings=np.stack(history), planes=planes,
                        case=np.array([L, T, live, r, seed]))
    return file.name


def manifest(out):
    files = ['lock.json', 'checks.json', 'summary.json'] + [filename(*j) for j in jobs()]
    return ''.join(sha256((out/f).read_bytes()).hexdigest()+'  '+f+'\n' for f in files)


def summarize(out):
    meta = json.loads((out/'lock.json').read_bytes())
    assert meta['pre_run_bundle_sha256'] == bundle()
    checks = json.loads((out/'checks.json').read_bytes())
    k = background()
    seeds = {case_seed((L, T), live, r) for L, T, live, r in jobs()}
    assert len(seeds) == len(jobs())
    boxes = []
    for L, T in BOXES:
        files = [[out/filename(L, T, live, r) for r in range(REPLICAS)] for live in (False, True)]
        boxes.append(summarize_box(files, k, L, T))
    diag = controls()
    knots = checks['table']
    gates = dict(
        engine=all(max(x['direct_error'], x['gauge_error'], x['column_vertical_error']) < 1e-11
                   and x['column_action_error'] < 1e-8 for x in checks['boxes']),
        spline=all(abs(x['direct'][0]-x['spline']) < 1e-7 and
                   abs(x['direct'][1]-x['derivative']) < 2e-6 for x in knots),
        controls=diag['witness'] < 0 < diag['unmixed'] and
                 all(a['recovered'] == (a['fraction'] > 0) for a in diag['cases']),
        updates=all(max(b[arm]['replay_error'] for arm in ('living', 'frozen')) < 1e-12 and
                    min(b['living']['max_step']) > 1e-8 and max(b['frozen']['max_step']) == 0
                    for b in boxes),
        normalization=all(b['frozen']['static_error'] < 1e-10 for b in boxes),
        reciprocal_control=all(b['frozen']['response'][name]['unmixed'] >= -1e-12
                               for name in PARITY for b in boxes))
    quality = all(b[arm]['diagnostics']['pass'] and b[arm]['min_k'] > .08
                  for arm in ('living','frozen') for b in boxes)
    patterns = {b[arm]['screen'] for b in boxes for arm in ('living','frozen')}
    screen = next(iter(patterns)) if len(patterns) == 1 else 'mixed'
    if not all(gates.values()):
        verdict = 'UNRESOLVED_NUMERICS'
    elif not quality:
        verdict = 'UNRESOLVED_DRIFT_OR_SUPPORT'
    elif screen == 'below':
        verdict = 'BELOW_SLOW_WEIGHT_SCREEN'
    elif screen == 'above':
        verdict = 'FOLLOW_UP_SLOW_CORRELATION'
    else:
        verdict = 'MIXED_SENSITIVITY'
    return dict(verdict=verdict, checks=gates, split_and_support=quality,
                odd_screen=screen, controls=diag, boxes=boxes)


def run(lock, foundation, out):
    clean(HERE, lock)
    clean(foundation, PIN)
    out.mkdir(parents=True, exist_ok=False)
    meta = dict(head=lock, pre_run_bundle_sha256=bundle(), foundation=PIN,
                source_sha256=engine.SHA256, python=sys.version.split()[0],
                clang=subprocess.check_output(['clang','--version'], text=True).splitlines()[0],
                numpy=np.__version__, scipy=scipy.__version__, mpmath=mpmath.__version__)
    (out/'lock.json').write_bytes(encode(meta))
    with TemporaryDirectory() as tmp:
        library = engine.compile_engine(foundation, tmp)
        checks = dict(boxes=engine.validate(library), table=check_table())
        (out/'checks.json').write_bytes(encode(checks))
        k = background()
        with ThreadPoolExecutor(max_workers=8) as pool:
            tasks = [pool.submit(sample, library, out, k, *j) for j in jobs()]
            for task in as_completed(tasks):
                print('Recorded', task.result(), flush=True)
    summary = summarize(out)
    (out/'summary.json').write_bytes(encode(summary))
    clean(HERE, lock)
    clean(foundation, PIN)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(summary['verdict'], summary['checks'])


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        out = Path(sys.argv[2])
        assert manifest(out) == (out/'SHA256SUMS').read_text()
        assert encode(summarize(out)) == (out/'summary.json').read_bytes()
        print('All chain hashes, K updates, statistics and verdict reproduced.')
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
