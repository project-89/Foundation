"""CB-003J. Fresh recalibration batches and matched schedule comparisons."""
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
from branch_balance import A, B, BOX, N
from extract_slab import PIN
from interacting_clr import R
from load_paths import COUNTS, STEP
from matched_balance import anchors, control, DATA
import reliable_paths as paths
from reliable_verdict import evaluate
from thickness import beta
from thickness_turn import calibration
from thickness_study import clean, encode, manifest
from wall_load import diagnose

HERE = Path(__file__).resolve().parent
BUNDLE = (DATA, 'extract_slab.py', 'slab_spectrum.py', 'slab_clr.py', 'interacting_clr.py',
          'interacting_engine.py', 'thickness.py', 'thickness_turn.py', 'thickness_study.py',
          'load_paths.py', 'wall_load.py', 'branch_balance.py', 'matched_balance.py',
          'matched_paths.py', 'reliable_paths.py', 'reliable_verdict.py', 'reliable_study.py',
          'IndividualReturn.lean', 'cb-003j.md', 'review-003j.md')
WARM, KEEP, CHAINS = 128, 256, 8


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def seed(g, b, i):
    return 89100000+1000*g+100*b+i


def baseline(lib,b,i,k,g):
    key = seed(g,b,i)
    chain = engine.Chain(lib,BOX[1],N,key,hot=bool(i%2),T=BOX[2])
    src = beta(k)
    loops = []
    for _ in range(WARM+KEEP):
        h,v,*_ = chain.step(src[:N],src[N:])
        loops.append(np.r_[h.mean(axis=0),v.mean(axis=0)])
    return dict(case=[*BOX,g,b,i,key], K=k, beta=src, plaq=loops)


def read(file):
    with np.load(file,allow_pickle=False) as raw:
        row = dict(raw)
    assert all(np.isfinite(a).all() for a in row.values())
    return row


def bank(out,g,b,k):
    data = []
    for i in range(CHAINS):
        row=read(out/f'bank-{g}-{b}-{i}.npz')
        assert row['case'].tolist()==[*BOX,g,b,i,seed(g,b,i)]
        np.testing.assert_array_equal(row['K'],k)
        np.testing.assert_allclose(row['beta'],(k*B) @ A/COUNTS,atol=1e-10,rtol=0)
        assert row['plaq'].shape==(WARM+KEEP,len(k))
        data.append(row['plaq'][WARM:])
    return np.stack(data)


def choose(out,k):
    return [control(k,bank(out,0,b,k)) for b in range(paths.BATCHES)]


def validate(k, p, j, turn):
    d = diagnose(dict(x=float(k[0]),K=k.tolist(),j=j,ok=True),p,turn)
    mismatch = float(abs(d['control_j']-j)*R(k[0])*STEP*paths.LIMIT)
    d.update(initial_bias_budget=mismatch, passed=bool(d['ok'] and d['sign']=='positive'
                                                      and mismatch < paths.PUSH))
    return d


def summarize(out):
    assert json.loads((out/'lock.json').read_bytes())['pre_run_bundle_sha256']==bundle()
    engine_checks=json.loads((out/'checks.json').read_bytes())
    k=anchors()[1]
    train=choose(out,k)
    assert encode(train)==(out/'calibration.json').read_bytes()
    controls, worlds, keys = [], [], []
    for b,plan in enumerate(train):
        keys.extend(seed(g,b,i) for i in range(CHAINS) for g in (0,1))
        j = plan['j']
        controls.append(validate(k,bank(out,1,b,k),j,engine_checks['turn']))
        for i in range(paths.REPS):
            raw = read(out/f'world-{b}-{i}.npz')
            w = paths.inspect_world(raw,b,i,k,j)
            warm, streams = paths.seeds(b,i)
            assert (w['hot'],w['shared'],w['warmup'])==(bool(i%2),i<4,128 if i%4<2 else 384)
            keys.append(warm)
            for stream in streams:
                assert len(stream)==3 and len(set(stream))==(1 if i<4 else 3)
                keys.extend(set(stream))
            worlds.append(w)
    assert len(keys)==len(set(keys))
    assert len({w['launch_sha256'] for w in worlds})==len(worlds)
    count = paths.BATCHES*2*CHAINS
    assert len(list(out.glob('*.npz')))==count+len(worlds)
    arms=[a for w in worlds for s in w['schedules'] for a in s['arms']]
    c=engine_checks['box']
    checks=dict(engine=max(c['direct_error'],c['gauge_error'],c['column_vertical_error']) < 1e-11
                and c['column_action_error'] < 1e-8,
                response=all(engine_checks['turn']['checks'].values()),
                calibration=all(d['mixed'] and 0 < d['j'] < .03 for d in train),
                direct=all(d['source_error'] < 1e-9 and d.get('eigen_error',0.) < 1e-9 for d in controls),
                paths=all(a['min_motion']>1e-9 and a['source_error']<1e-10 and a['max_error']<1e-11
                          and not a['clipped_blocks'] for a in arms))
    return dict(controls=controls, calibration=train, checks=checks, worlds=worlds,
                result=evaluate(worlds,float(k[0]),checks,controls), baseline_chains=count,
                sweeps=count*(WARM+KEEP)+sum(w['sweeps'] for w in worlds),
                updates=sum(a['updates'] for a in arms), distinct_seeds=len(keys))


def hashes(out):
    return manifest(out)+sha256((out/'calibration.json').read_bytes()).hexdigest()+'  calibration.json\n'


def run(head,foundation,out):
    clean(HERE,head)
    clean(foundation,PIN)
    k=anchors()[1]
    meta=dict(head=head,pre_run_bundle_sha256=bundle(),foundation=PIN,
              source_sha256=engine.SHA256,python=sys.version.split()[0],
              clang=subprocess.check_output(['clang','--version'],text=True).splitlines()[0],
              numpy=np.__version__,scipy=scipy.__version__,mpmath=mpmath.__version__)
    out.mkdir(parents=True,exist_ok=False)
    (out/'lock.json').write_bytes(encode(meta))
    print(meta,flush=True)
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=8) as pool:
        lib=engine.compile_engine(foundation,tmp)
        (out/'checks.json').write_bytes(encode(dict(box=engine._check_box(lib,2,8),turn=calibration())))

        def stage(fn,label,n,args):
            tasks={pool.submit(fn,lib,b,i,k,arg):out/f'{label}-{b}-{i}.npz'
                   for b,arg in enumerate(args) for i in range(n)}
            for future in as_completed(tasks):
                np.savez_compressed(tasks[future], **future.result())
                print('Recorded',tasks[future].name,flush=True)

        stage(baseline,'bank-0',CHAINS,[0]*paths.BATCHES)
        train=choose(out,k)
        (out/'calibration.json').write_bytes(encode(train))
        print('Locked loads before validation', [d['j'] for d in train],flush=True)
        stage(baseline,'bank-1',CHAINS,[1]*paths.BATCHES)
        stage(paths.sample,'world',paths.REPS,[d['j'] for d in train])
    s=summarize(out)
    (out/'summary.json').write_bytes(encode(s))
    clean(HERE,head)
    clean(foundation,PIN)
    (out/'SHA256SUMS').write_text(hashes(out))
    print(s['checks'],{k:v for k,v in s['result'].items() if k!='schedules'})


if __name__=='__main__':
    if sys.argv[1]=='verify':
        out=Path(sys.argv[2])
        assert hashes(out)==(out/'SHA256SUMS').read_text()
        assert encode(summarize(out))==(out/'summary.json').read_bytes()
        print('Raw hashes, independent support tests, paths and all decisions reproduced.')
    else:
        run(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
