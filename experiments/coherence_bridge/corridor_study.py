"""CB-003N. Two matched support settings at each periodic extent."""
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

import corridor_paths as paths
from corridor_metrics import STARTS, evaluate
import interacting_engine as engine
from extract_slab import PIN
from matched_balance import DATA as CENTER, anchors
from repeat_design import DATA, drive
from thickness_study import clean, encode, manifest
from thickness_turn import calibration

HERE = Path(__file__).resolve().parent
BUNDLE = (CENTER,DATA,'extract_slab.py','slab_spectrum.py','slab_clr.py','interacting_clr.py',
          'interacting_engine.py','thickness.py','thickness_turn.py','thickness_study.py',
          'load_paths.py','wall_load.py','branch_balance.py','matched_balance.py',
          'matched_paths.py','reliable_paths.py','reliable_verdict.py','repeat_design.py',
          'corridor_paths.py','corridor_metrics.py','corridor_study.py',
          'CorridorBalance.lean','CorridorOccupancy.lean','SupportSecant.lean',
          'cb-003n.md','review-003n.md')


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def design():
    raw = (HERE/DATA).read_bytes()
    assert sha256(raw).hexdigest()=='6aa698ffba72e259f76c8ba35be4ae7dbdb144798a8ffaf21d3a0724555bce4d'
    starts = json.loads(raw)['starts']
    assert [(w['batch'],w['rep']) for w in starts]==STARTS
    assert len({w['launch_sha256'] for w in starts})==32
    assert (paths.PERIODS,paths.REPEATS,paths.BLOCK,paths.LIMIT)==((8,16),4,16,8)
    warm, fresh = [], []
    for t in paths.PERIODS:
        for b,i in STARTS:
            key, streams = paths.seeds(t,b,i)
            (warm if t==8 else fresh).append(key)
            fresh.extend(v for g in streams for v in g)
    assert len(fresh)==1312 and min(fresh)>=89150000 and len(set(warm+fresh))==1344
    return starts


def rebuild(out,starts):
    assert len(list(out.glob('*.npz')))==2*len(starts)
    k = anchors()[1]
    worlds = []
    for t in paths.PERIODS:
        for s in starts:
            b,i = s['batch'],s['rep']
            with np.load(out/f'world-{t}-{b}-{i}.npz',allow_pickle=False) as f:
                row = dict(f)
            w = paths.inspect_world(row,t,b,i,k,s['j'],s['launch_sha256'] if t==8 else None)
            if t==8:
                assert w['alignment']==s['alignment']
                assert drive(float(k[0]),w['alignment'],s['j'])==s['drive']
            worlds.append(w)
    assert len({w['launch_sha256'] for w in worlds})==64
    arms = [a for w in worlds for g in w['schedules'] for a in g['arms']]
    assert len(arms)==2560
    checks = json.loads((out/'checks.json').read_bytes())
    gates = dict(engine=all(max(c['direct_error'],c['gauge_error'],c['column_vertical_error'])<1e-11
                            and c['column_action_error']<1e-8 for c in checks['boxes']),
                 response=all(checks['turn']['checks'].values()),
                 paths=all(a['min_motion']>1e-9 and a['source_error']<1e-10 and a['max_error']<1e-11
                           and not a['clipped_blocks'] for a in arms),
                 matched=all(w['max_rate_error']<1e-12 for w in worlds),
                 complete=all(a['updates']==paths.LIMIT and not a['lost'] for a in arms))
    result = evaluate(worlds,float(k[0]),gates)
    return dict(checks=gates, worlds=worlds, paths=len(arms), lost=sum(a['lost'] for a in arms),
                sweeps=sum(w['sweeps'] for w in worlds), updates=sum(a['updates'] for a in arms),
                result=result)


def run(head,foundation,out):
    clean(HERE,head)
    clean(foundation,PIN)
    starts = design()
    k = anchors()[1]
    meta = dict(head=head,pre_run_bundle_sha256=bundle(),foundation=PIN,
                source_sha256=engine.SHA256,python=sys.version.split()[0],
                clang=subprocess.check_output(['clang','--version'],text=True).splitlines()[0],
                numpy=np.__version__,scipy=scipy.__version__,mpmath=mpmath.__version__)
    out.mkdir(parents=True,exist_ok=False)
    (out/'lock.json').write_bytes(encode(meta))
    print(meta,flush=True)
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=8) as pool:
        lib = engine.compile_engine(foundation,tmp)
        boxes = [engine._check_box(lib,2,t) for t in paths.PERIODS]
        (out/'checks.json').write_bytes(encode(dict(boxes=boxes,turn=calibration())))
        tasks = {}
        for t in reversed(paths.PERIODS):
            for s in starts:
                b,i = s['batch'],s['rep']
                digest = s['launch_sha256'] if t==8 else None
                future = pool.submit(paths.sample,lib,t,b,i,k,s['j'],digest)
                tasks[future] = out/f'world-{t}-{b}-{i}.npz'
        for f in as_completed(tasks):
            np.savez_compressed(tasks[f],**f.result())
            print('Recorded',tasks[f].name,flush=True)
    summary = rebuild(out,starts)
    (out/'summary.json').write_bytes(encode(summary))
    clean(HERE,head)
    clean(foundation,PIN)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(summary['checks'],summary['paths'],summary['sweeps'],summary['lost'])


if __name__=='__main__':
    if sys.argv[1]=='verify':
        out = Path(sys.argv[2])
        meta = json.loads((out/'lock.json').read_bytes())
        assert meta['pre_run_bundle_sha256']==bundle() and meta['foundation']==PIN
        assert manifest(out)==(out/'SHA256SUMS').read_text()
        assert encode(rebuild(out,design()))==(out/'summary.json').read_bytes()
        print('Rebuilt releases, support contrasts, moments, interval estimates and joint stays.')
    else:
        run(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
