"""CB-003G. Continuous wall load, inverse continuation and free release tests."""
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
from interacting_clr import alignment
from extract_slab import PIN
from thickness import beta, weights
from thickness_study import clean, encode, manifest
from thickness_turn import calibration
from load_paths import ARMS, SEEDS, X, inspect_group, sample
from wall_load import BOX, IDS, diagnose, prediction, decision

HERE = Path(__file__).resolve().parent
DATA = 'inputs/anchor-003g.json'
BUNDLE = (DATA, 'extract_slab.py', 'slab_spectrum.py', 'slab_clr.py', 'interacting_clr.py',
          'interacting_engine.py', 'thickness.py', 'thickness_turn.py', 'thickness_study.py',
          'load_paths.py', 'wall_load.py', 'load_study.py', 'WallLoad.lean',
          'cb-003g.md', 'review-003g.md')


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def initial():
    raw = (HERE/DATA).read_bytes()
    assert sha256(raw).hexdigest() == '1f61645731338bdcdb3f70d0bf3bd8a757859ad37ea080c425465d3f6a98c527'
    return np.array(json.loads(raw)['K'])


def key(index, i):
    return 89071000+100*index+int(i)


def fixed(lib, index, i, k):
    n, l, t = BOX
    seed = key(index, i)
    chain = engine.Chain(lib, l, n, seed, hot=bool(i%2), T=t)
    b = beta(k)
    p = []
    for _ in range(384):
        h, v, *_ = chain.step(b[:n], b[n:])
        p.append(np.r_[h.mean(axis=0), v.mean(axis=0)])
    return dict(case=[*BOX, index, i, seed], K=k, beta=b, plaq=p)


def read(path):
    with np.load(path, allow_pickle=False) as f:
        row = dict(f)
    assert all(np.isfinite(a).all() for a in row.values())
    return row


def paths(out, arm):
    return inspect_group(arm, [read(out/f'{arm}-{i}.npz') for i in IDS], initial())


def measure(out, node, index, turn):
    p = []
    k = np.array(node['K'])
    n = BOX[0]
    count = np.r_[np.full(n, 10.), np.full(n-1, 5.)]
    b = (k*weights(n)) @ alignment(k)[0] / count
    for i in IDS:
        r = read(out/f'fixed-{index}-{i}.npz')
        assert r['case'].tolist() == [*BOX, index, i, key(index, i)]
        np.testing.assert_array_equal(k, r['K'])
        np.testing.assert_allclose(b, r['beta'], atol=1e-10, rtol=0)
        assert r['plaq'].shape == (384, len(k))
        p.append(r['plaq'][128:])
    return diagnose(node, np.stack(p), turn)


def summarize(out):
    lock = json.loads((out/'lock.json').read_bytes())
    assert lock['pre_run_bundle_sha256'] == bundle()
    test = json.loads((out/'checks.json').read_bytes())
    groups = {a:paths(out, a) for a in ARMS}
    nodes = groups['trace']['nodes']
    assert len(nodes) in (0, len(X))
    rows = [measure(out, node, i, test['turn']) for i, node in enumerate(nodes)]
    request = prediction(rows)
    probe = measure(out, request, len(X), test['turn']) if request else None
    total = len(rows)+int(probe is not None)
    all_fixed = rows+([probe] if probe else [])
    keys = [s for a in ARMS for s in SEEDS[a]]+[key(j, i) for j in range(total) for i in IDS]
    assert len(keys) == len(set(keys))
    names = {f'{a}-{i}.npz' for a in ARMS for i in IDS}
    names.update(f'fixed-{j}-{i}.npz' for j in range(total) for i in IDS)
    assert names == {f.name for f in out.glob('*.npz')}
    c = test['box']
    gates = dict(engine=max(c['direct_error'], c['gauge_error'], c['column_vertical_error']) < 1e-11
                 and c['column_action_error'] < 1e-8, turn=all(test['turn']['checks'].values()),
                 living=all(a['max_error'] < 1e-11 and a['source_error'] < 1e-10
                            for a in groups.values()),
                 normalization=all(r['source_error'] < 1e-9 and r.get('eigen_error', 0.) < 1e-9
                                   for r in all_fixed))
    result = decision(rows, probe) if all(gates.values()) else None
    return dict(checks=gates, chains=len(keys), sweeps=sum(g['sweeps'] for g in groups.values())
                +total*8*384, updates=sum(g['updates'] for g in groups.values()),
                groups=groups, fixed=rows, request=request, probe=probe, result=result)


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
        checks = dict(box=engine._check_box(lib, 2, 8), turn=calibration())
        (out/'checks.json').write_bytes(encode(checks))

        def batch(fn, jobs):
            tasks = {pool.submit(fn, lib, j, int(i), k):out/f'{label}-{i}.npz'
                     for label, j, k in jobs for i in IDS}
            for future in as_completed(tasks):
                data = future.result()
                np.savez_compressed(tasks[future], **data)
                print('Recorded', tasks[future].name, len(data['plaq']), flush=True)

        batch(sample, [(a, a, initial()) for a in ARMS])
        nodes = paths(out, 'trace')['nodes']
        batch(fixed, [(f'fixed-{i}', i, np.array(node['K'])) for i, node in enumerate(nodes)])
        rows = [measure(out, node, i, checks['turn']) for i, node in enumerate(nodes)]
        req = prediction(rows)
        print('Interpolation request', req, flush=True)
        if req:
            batch(fixed, [(f'fixed-{len(X)}', len(X), np.array(req['K']))])
    summary = summarize(out)
    (out/'summary.json').write_bytes(encode(summary))
    clean(HERE, head)
    clean(foundation, PIN)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(summary['checks'], summary['result'])


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        out = Path(sys.argv[2])
        assert manifest(out) == (out/'SHA256SUMS').read_text()
        assert encode(summarize(out)) == (out/'summary.json').read_bytes()
        print('Raw hashes, all update paths, fixed controls, probe selection and summary reproduced.')
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
