"""CB-003I. Locked direct calibration, held-out checks and sudden matched kicks."""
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
from branch_balance import A, B, BalanceError, BOX, N
from extract_slab import PIN
from load_paths import COUNTS as LOOPS
from matched_balance import anchors, COUNTS, DATA, design, validate, WARM
import matched_paths as live
from matched_verdict import initial, summarize_side, decide
from thickness import beta
from thickness_turn import calibration
from thickness_study import clean, encode, manifest

HERE = Path(__file__).resolve().parent
BUNDLE = (DATA, 'extract_slab.py', 'slab_spectrum.py', 'slab_clr.py', 'interacting_clr.py',
          'interacting_engine.py', 'thickness.py', 'thickness_turn.py', 'thickness_study.py',
          'load_paths.py', 'wall_load.py', 'branch_balance.py', 'MatchedKick.lean',
          'matched_balance.py', 'matched_paths.py', 'matched_verdict.py', 'matched_study.py',
          'cb-003i.md', 'review-003i.md')


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def seed(group, side, i):
    return 89090000 + 1000*group + 100*side + i


def control(lib, side, i, k, group):
    key = seed(group,side,i)
    chain = engine.Chain(lib, BOX[1], N, key, hot=bool(i%2), T=BOX[2])
    b = beta(k)
    p = []
    for _ in range(WARM+COUNTS[group][1]):
        h,v,*_ = chain.step(b[:N], b[N:])
        p.append(np.r_[h.mean(axis=0),v.mean(axis=0)])
    return dict(case=[*BOX,group,side,i,key], K=k, beta=b, plaq=p)


def read(file):
    with np.load(file, allow_pickle=False) as data:
        row = dict(data)
    assert all(np.isfinite(a).all() for a in row.values())
    return row


def bank(out, group, side, k):
    count, steps = COUNTS[group]
    p = []
    for i in range(count):
        row = read(out/f'bank-{group}-{side}-{i}.npz')
        assert row['case'].tolist() == [*BOX,group,side,i,seed(group,side,i)]
        np.testing.assert_array_equal(row['K'], k)
        np.testing.assert_allclose(row['beta'], (k*B) @ A/LOOPS, atol=1e-10, rtol=0)
        assert row['plaq'].shape == (WARM+steps,len(B))
        p.append(row['plaq'][WARM:])
    return np.stack(p)


def calibrate(out, ks):
    return design(ks, [bank(out,0,s,k) for s,k in enumerate(ks)])


def summarize(out):
    assert json.loads((out/'lock.json').read_bytes())['pre_run_bundle_sha256'] == bundle()
    diagnostics = json.loads((out/'checks.json').read_bytes())
    ks = anchors()
    train = calibrate(out,ks)
    assert encode(train) == (out/'calibration.json').read_bytes()
    load = train['load']
    tests, sides, keys = [],[],[]
    for s,k in enumerate(ks):
        keys.extend(seed(g,s,i) for g,(n,_) in enumerate(COUNTS) for i in range(n))
        p = bank(out,1,s,k)
        try:
            tests.append(validate(s,k,p,load,live.PUSH))
        except BalanceError as exc:
            tests.append(dict(passed=False, failure=str(exc)))
        history = []
        for i in range(live.REPS):
            keys.extend(live.seeds(s,i))
            raw = read(out/f'triplet-{s}-{i}.npz')
            row = live.inspect_triplet(raw,s,i,k,load)
            row['initial'] = initial(raw,row,k[0],load)
            history.append(row)
        sides.append(summarize_side(history,float(k[0])))
    assert len(set(keys)) == len(keys)
    base = 2*sum(n for n,_ in COUNTS)
    triplets = [t for side in sides for t in side['triplets']]
    assert len(list(out.glob('*.npz'))) == base+len(triplets)
    assert len({t['launch_sha256'] for t in triplets}) == len(triplets)
    sweeps = 2*sum(n*(WARM+steps) for n,steps in COUNTS) + sum(t['sweeps'] for t in triplets)
    updates = sum(a['updates'] for t in triplets for a in t['arms'])
    c = diagnostics['box']
    checks = dict(engine=max(c['direct_error'],c['gauge_error'],c['column_vertical_error']) < 1e-11
                  and c['column_action_error'] < 1e-8,
                  response=all(diagnostics['turn']['checks'].values()),
                  calibration=all(d['mixed'] for d in train['centers']) and 0 < load < .03,
                  paths=all(side['checks'] for side in sides))
    return dict(calibration=train, tests=tests, sides=sides, checks=checks,
                result=decide(checks,tests,sides), controls=base, triplets=len(triplets),
                sweeps=sweeps, updates=updates, distinct_seeds=len(keys))


def hashes(out):
    return manifest(out)+sha256((out/'calibration.json').read_bytes()).hexdigest()+'  calibration.json\n'


def run(head, foundation, out):
    clean(HERE,head)
    clean(foundation,PIN)
    ks = anchors()
    meta = dict(head=head, pre_run_bundle_sha256=bundle(), foundation=PIN,
                source_sha256=engine.SHA256, python=sys.version.split()[0],
                clang=subprocess.check_output(['clang','--version'], text=True).splitlines()[0],
                numpy=np.__version__, scipy=scipy.__version__, mpmath=mpmath.__version__)
    out.mkdir(parents=True, exist_ok=False)
    (out/'lock.json').write_bytes(encode(meta))
    print(meta,flush=True)
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=8) as pool:
        lib = engine.compile_engine(foundation,tmp)
        (out/'checks.json').write_bytes(encode(dict(box=engine._check_box(lib,2,8),turn=calibration())))

        def batch(fn, label, count, arg):
            tasks = {pool.submit(fn,lib,s,i,k,arg):out/f'{label}-{s}-{i}.npz'
                     for s,k in enumerate(ks) for i in range(count)}
            for future in as_completed(tasks):
                np.savez_compressed(tasks[future], **future.result())
                print('Recorded', tasks[future].name, flush=True)

        batch(control,'bank-0',COUNTS[0][0],0)
        train = calibrate(out,ks)
        (out/'calibration.json').write_bytes(encode(train))
        print('Fixed common load before validation',train['load'],flush=True)
        batch(control,'bank-1',COUNTS[1][0],1)
        # Always retain releases. A failed baseline limits their interpretation.
        batch(live.sample,'triplet',live.REPS,train['load'])
    result = summarize(out)
    (out/'summary.json').write_bytes(encode(result))
    clean(HERE,head)
    clean(foundation,PIN)
    (out/'SHA256SUMS').write_text(hashes(out))
    print(result['checks'],result['result'])


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        out = Path(sys.argv[2])
        assert hashes(out) == (out/'SHA256SUMS').read_text()
        assert encode(summarize(out)) == (out/'summary.json').read_bytes()
        print('Hashes, calibration, validation, paths and verdict reproduced from raw samples.')
    else:
        run(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
