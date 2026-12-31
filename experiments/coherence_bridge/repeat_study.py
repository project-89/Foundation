"""CB-003K. Repeated departures from verified CB-003J gauge links."""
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
from extract_slab import PIN
from matched_balance import DATA as CENTER, anchors
from repeat_design import DATA, drive
import repeat_paths as paths
from repeat_verdict import confirm, screen, preference
from thickness_study import clean, encode, manifest
from thickness_turn import calibration

HERE = Path(__file__).resolve().parent
BUNDLE = (CENTER,DATA,'extract_slab.py','slab_spectrum.py','slab_clr.py','interacting_clr.py',
          'interacting_engine.py','thickness.py','thickness_turn.py','thickness_study.py',
          'load_paths.py','wall_load.py','branch_balance.py','matched_balance.py',
          'matched_paths.py','reliable_paths.py','reliable_verdict.py','repeat_design.py',
          'repeat_paths.py','repeat_verdict.py','repeat_study.py','RepeatDrift.lean',
          'cb-003k.md','review-003k.md')


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def design():
    raw=(HERE/DATA).read_bytes()
    assert sha256(raw).hexdigest()=='6aa698ffba72e259f76c8ba35be4ae7dbdb144798a8ffaf21d3a0724555bce4d'
    starts=json.loads(raw)['starts']
    assert [(w['batch'],w['rep']) for w in starts]==[(b,i) for b in range(4) for i in range(8)]
    assert len({w['launch_sha256'] for w in starts})==32
    assert all(len({r['j'] for r in starts if r['batch']==b})==1 for b in range(4))
    warm, fresh=[],[]
    for r in starts:
        b,i=r['batch'],r['rep']
        warm.append(paths.seeds(b,i)[0])
        for stage in (False,True):
            fresh.extend(z for group in paths.seeds(b,i,stage)[1] for z in group)
    assert len(set(warm+fresh))==416 and min(fresh)>=89120000
    return starts


def inspect(out,starts,extra=False):
    k=anchors()[1]
    label='confirm' if extra else 'main'
    histories=[]
    for s in starts:
        b,i=s['batch'],s['rep']
        with np.load(out/f'{label}-{b}-{i}.npz',allow_pickle=False) as f:
            w=paths.inspect_world(dict(f),b,i,k,s['j'],s['launch_sha256'],extra)
        assert w['alignment']==s['alignment'] and drive(float(k[0]),w['alignment'],s['j'])==s['drive']
        histories.append(w)
    arms=[a for w in histories for group in w['schedules'] for a in group['arms']]
    checks=json.loads((out/'checks.json').read_bytes())
    c=checks['box']
    gates=dict(engine=max(c['direct_error'],c['gauge_error'],c['column_vertical_error']) < 1e-11
               and c['column_action_error'] < 1e-8, response=all(checks['turn']['checks'].values()),
               paths=all(a['min_motion']>1e-9 and a['source_error']<1e-10 and a['max_error']<1e-11
                         and not a['clipped_blocks'] for a in arms))
    return dict(checks=gates,worlds=histories,paths=len(arms),lost=sum(a['lost'] for a in arms),
                sweeps=sum(w['sweeps'] for w in histories),updates=sum(a['updates'] for a in arms))


def primary(out,starts):
    main=inspect(out,starts)
    result=screen(main['worlds'],float(anchors()[1][0]),starts,main['checks'])
    return dict(main=main,result=result)


def finish(out,starts,s):
    assert encode(s['result'])==(out/'screen.json').read_bytes()
    stage=s['result']['triggered']
    assert len(list(out.glob('*.npz')))==32*(1+stage)
    if stage:
        fresh=inspect(out,starts,True)
        fresh['result']=confirm(fresh['worlds'],float(anchors()[1][0]),starts,
                                all(fresh['checks'].values()))
        s['confirmation']=fresh
    else:
        s['confirmation']=None
    return s


def hashes(out):
    return manifest(out)+sha256((out/'screen.json').read_bytes()).hexdigest()+'  screen.json\n'


def run(head,foundation,out):
    clean(HERE,head)
    clean(foundation,PIN)
    k=anchors()[1]
    starts=design()
    meta=dict(head=head,pre_run_bundle_sha256=bundle(),foundation=PIN,preference=preference(starts),
              source_sha256=engine.SHA256,python=sys.version.split()[0],
              clang=subprocess.check_output(['clang','--version'],text=True).splitlines()[0],
              numpy=np.__version__,scipy=scipy.__version__,mpmath=mpmath.__version__)
    out.mkdir(parents=True,exist_ok=False)
    (out/'lock.json').write_bytes(encode(meta))
    print(meta,flush=True)
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=8) as pool:
        lib=engine.compile_engine(foundation,tmp)
        (out/'checks.json').write_bytes(encode(dict(box=engine._check_box(lib,2,8),turn=calibration())))

        def sample(extra):
            tasks={}
            label='confirm' if extra else 'main'
            for r in starts:
                b,i=r['batch'],r['rep']
                f=pool.submit(paths.sample,lib,b,i,k,r['j'],r['launch_sha256'],extra)
                tasks[f]=out/f'{label}-{b}-{i}.npz'
            for f in as_completed(tasks):
                np.savez_compressed(tasks[f],**f.result())
                print('Recorded',tasks[f].name,flush=True)

        sample(False)
        s=primary(out,starts)
        (out/'screen.json').write_bytes(encode(s['result']))
        print(s['main']['checks'],s['result'].get('holm_p'),s['result']['triggered'],flush=True)
        if s['result']['triggered']:
            sample(True)
    s=finish(out,starts,s)
    (out/'summary.json').write_bytes(encode(s))
    clean(HERE,head)
    clean(foundation,PIN)
    (out/'SHA256SUMS').write_text(hashes(out))
    print('Confirmation',None if not s['confirmation'] else s['confirmation']['result']['passed'])


if __name__=='__main__':
    if sys.argv[1]=='verify':
        out=Path(sys.argv[2])
        starts=design()
        meta=json.loads((out/'lock.json').read_bytes())
        assert meta['pre_run_bundle_sha256']==bundle() and meta['preference']==preference(starts)
        assert hashes(out)==(out/'SHA256SUMS').read_text()
        assert encode(finish(out,starts,primary(out,starts)))==(out/'summary.json').read_bytes()
        print('Rebuilt launch checks, raw paths, matched tests, selection gate and decision.')
    else:
        run(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
