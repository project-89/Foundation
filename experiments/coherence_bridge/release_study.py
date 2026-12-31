"""CB-003H. Independent local equilibrium fits and fully living perturbations."""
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
from branch_balance import A, B, BOX, REPS, BURN, KEEP, train, compare
from extract_slab import PIN
import release_paths as live
from release_verdict import classify
from wall_load import diagnose
from thickness_turn import calibration
from thickness import beta, gaps
from thickness_study import clean, encode, manifest

HERE = Path(__file__).resolve().parent
DATA = 'inputs/anchor-003h.json'
BUNDLE = (DATA, 'extract_slab.py', 'slab_spectrum.py', 'slab_clr.py', 'interacting_clr.py',
          'interacting_engine.py', 'thickness.py', 'thickness_turn.py', 'thickness_study.py',
          'load_paths.py', 'wall_load.py', 'branch_balance.py', 'release_paths.py',
          'release_verdict.py', 'release_study.py', 'ReleaseBalance.lean',
          'cb-003h.md', 'review-003h.md')


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def anchor():
    raw = (HERE/DATA).read_bytes()
    assert sha256(raw).hexdigest() == '27f91302f1c6ef0416f73c4e3b4231d440523746e59efe08597ff7f9822a7459'
    return np.array(json.loads(raw)['K'])


def key(group, i):
    return 89080000+100*group+i


def control(lib, group, i, k):
    n, l, t = BOX
    seed = key(group,i)
    chain = engine.Chain(lib, l, n, seed, hot=bool(i%2), T=t)
    b = beta(k)
    p = []
    for _ in range(BURN+KEEP if group < 2 else 384):
        h, v, *_ = chain.step(b[:n], b[n:])
        p.append(np.r_[h.mean(axis=0),v.mean(axis=0)])
    return dict(case=[*BOX,group,i,seed], K=k, beta=b, plaq=p)


def read(path):
    with np.load(path, allow_pickle=False) as f:
        data = dict(f)
    assert all(np.isfinite(x).all() for x in data.values())
    return data


def bank(out, group, profile=None):
    p = []
    k = anchor() if profile is None else np.array(profile)
    count, warm, measured = (REPS,BURN,KEEP) if group < 2 else (8,128,256)
    for i in range(count):
        d = read(out/f'bank-{group}-{i}.npz')
        assert d['case'].tolist() == [*BOX,group,i,key(group,i)]
        np.testing.assert_array_equal(d['K'], k)
        np.testing.assert_allclose(d['beta'], (k*B) @ A / live.COUNTS, atol=1e-10, rtol=0)
        assert d['plaq'].shape == (warm+measured,len(k))
        p.append(d['plaq'][warm:])
    return np.stack(p)


def summarize(out):
    assert json.loads((out/'lock.json').read_bytes())['pre_run_bundle_sha256'] == bundle()
    checks = json.loads((out/'checks.json').read_bytes())
    banks = [bank(out, g) for g in range(2)]
    split = np.array([gaps(p,BOX[0]) for p in banks])
    fit = train(anchor(), banks[0])
    plan = fit['plan']
    test = compare(anchor(), banks[1], fit)
    keys = [key(g,i) for g in range(2) for i in range(REPS)]
    expected = {f'bank-{g}-{i}.npz' for g in range(2) for i in range(REPS)}
    groups, direct = {}, []
    if plan:
        for g, index in [(2,1),(3,4)]:
            node = dict(plan[index], ok=True)
            keys.extend(key(g,i) for i in range(8))
            expected.update(f'bank-{g}-{i}.npz' for i in range(8))
            d = diagnose(node, bank(out,g,node['K']),checks['turn'])
            d.pop('trace_ok')
            direct.append(d)
    for a,r in enumerate(plan):
        keys.extend(live.SEEDS[a])
        names = [f'{r["arm"]}-{i}.npz' for i in range(live.REPS)]
        expected.update(names)
        data = [read(out/name) for name in names]
        groups[r['arm']] = live.inspect_group(a,data,plan)
    assert len(keys) == len(set(keys))
    assert expected == {p.name for p in out.glob('*.npz')}
    c = checks['box']
    gates = dict(engine=max(c['direct_error'],c['gauge_error'],c['column_vertical_error']) < 1e-11
                 and c['column_action_error'] < 1e-8,
                 direct=all(d['source_error'] < 1e-9 and d.get('eigen_error',0.) < 1e-9 for d in direct),
                 turn=all(checks['turn']['checks'].values()),
                 splits=bool(np.all(split < [.015,.0006]) and all(p.mean((0,1)).min()>0 for p in banks)),
                 living=all(g['max_error'] < 1e-11 and g['source_error'] < 1e-10
                            and not g['clipped_blocks'] and all(h['min_motion'] > 1e-9
                            for h in g['histories']) for g in groups.values()))
    return dict(checks=gates, split=split.tolist(), chains=len(keys),
                sweeps=2*REPS*(BURN+KEEP)+len(direct)*8*384+sum(g['sweeps'] for g in groups.values()),
                updates=sum(g['updates'] for g in groups.values()), training=fit,
                check=test, direct=direct, groups=groups, result=classify(fit,test,groups,gates,direct))


def run(head, foundation, out):
    clean(HERE, head)
    clean(foundation, PIN)
    meta = dict(head=head, pre_run_bundle_sha256=bundle(), foundation=PIN,
                source_sha256=engine.SHA256, python=sys.version.split()[0],
                clang=subprocess.check_output(['clang','--version'], text=True).splitlines()[0],
                numpy=np.__version__, scipy=scipy.__version__, mpmath=mpmath.__version__)
    out.mkdir(parents=True, exist_ok=False)
    (out/'lock.json').write_bytes(encode(meta))
    print(meta, flush=True)
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=8) as pool:
        lib = engine.compile_engine(foundation, tmp)
        (out/'checks.json').write_bytes(encode(dict(box=engine._check_box(lib,2,8),turn=calibration())))

        def batch(fn, jobs, count):
            tasks = {pool.submit(fn,lib,j,i,data):out/f'{name}-{i}.npz'
                     for name,j,data in jobs for i in range(count)}
            for future in as_completed(tasks):
                data = future.result()
                np.savez_compressed(tasks[future], **data)
                print('Recorded',tasks[future].name,len(data['plaq']),flush=True)

        batch(control,[('bank-0',0,anchor())],REPS)
        design = train(anchor(),bank(out,0))
        plan = design['plan']
        print('Design before check samples', [(p['arm'],p['x'],p['j']) for p in plan],
              design.get('failure'),flush=True)
        batch(control,[('bank-1',1,anchor())],REPS)
        if plan:
            batch(control,[('bank-2',2,np.array(plan[1]['K'])),
                           ('bank-3',3,np.array(plan[4]['K']))],8)
        # Live runs remain descriptive if independent balance gates later fail.
        batch(live.sample,[(p['arm'],a,plan) for a,p in enumerate(plan)],live.REPS)
    summary = summarize(out)
    assert summary['training']['plan'] == plan
    (out/'summary.json').write_bytes(encode(summary))
    clean(HERE,head)
    clean(foundation,PIN)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(summary['checks'], {k:summary['result'][k] for k in ('bracket','near','static_pair','living_pair')})


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        out = Path(sys.argv[2])
        assert (out/'SHA256SUMS').read_text() == manifest(out)
        assert encode(summarize(out)) == (out/'summary.json').read_bytes()
        print('Raw hashes, branch fits, release plan, update paths and all decisions reproduced.')
    else:
        run(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
