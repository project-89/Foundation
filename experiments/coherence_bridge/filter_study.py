"""CB-003M. Equal gauge work and equal integration horizons for every release."""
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

import filter_paths as paths
from filter_ledger import account
from filter_verdict import MODES, REPEATS, evaluate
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
          'average_paths.py','average_verdict.py','filter_paths.py','filter_ledger.py',
          'filter_verdict.py','filter_study.py','RateFilter.lean','FilterWork.lean',
          'cb-003m.md','review-003m.md')


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def design():
    raw = (HERE/DATA).read_bytes()
    assert sha256(raw).hexdigest()=='6aa698ffba72e259f76c8ba35be4ae7dbdb144798a8ffaf21d3a0724555bce4d'
    starts = json.loads(raw)['starts']
    assert [(w['batch'],w['rep']) for w in starts]==[(b,i) for b in range(4) for i in range(8)]
    assert len({w['launch_sha256'] for w in starts})==32
    assert (paths.MODES,paths.REPEATS,paths.BLOCK,paths.LIMIT)==(MODES,REPEATS,16,32)
    warm, fresh = [], []
    for s in starts:
        key, streams, masks = paths.seeds(s['batch'],s['rep'])
        warm.append(key)
        fresh.extend(v for g in [*streams,*masks] for v in g)
    assert len(fresh)==960 and min(fresh)>=89140000 and len(set(warm+fresh))==992
    return starts


def rebuild(out,starts):
    assert len(list(out.glob('*.npz')))==len(starts)
    k = anchors()[1]
    worlds = []
    for s in starts:
        b,i = s['batch'],s['rep']
        with np.load(out/f'world-{b}-{i}.npz',allow_pickle=False) as f:
            row = dict(f)
        w = paths.inspect_world(row,b,i,k,s['j'],s['launch_sha256'])
        for g in w['schedules']:
            for a in g['arms']:
                a['ledger'] = None if a['lost'] or a['positivity_corrections'] else account(
                    row,g['name'],g['repeat'],a['arm'])
        assert w['alignment']==s['alignment'] and drive(float(k[0]),w['alignment'],s['j'])==s['drive']
        assert [(g['name'],g['repeat']) for g in w['schedules']]==[(m,r) for m in MODES for r in REPEATS]
        worlds.append(w)
    arms = [a for w in worlds for g in w['schedules'] for a in g['arms']]
    assert len(arms)==768
    checks = json.loads((out/'checks.json').read_bytes())
    c = checks['box']
    gates = dict(engine=max(c['direct_error'],c['gauge_error'],c['column_vertical_error'])<1e-11
                 and c['column_action_error']<1e-8, response=all(checks['turn']['checks'].values()),
                 paths=all(a['min_motion']>1e-9 and a['source_error']<1e-10 and a['max_error']<1e-11
                           and not a['clipped_blocks'] and not a['positivity_corrections'] for a in arms),
                 ledger=all(a['ledger'] is not None and a['ledger']['max_residual']<1e-9 for a in arms),
                 equal_work=all(a['updates']==32 and not a['lost'] for a in arms))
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
        (out/'checks.json').write_bytes(encode(dict(box=engine._check_box(lib,2,8),turn=calibration())))
        tasks = {}
        for s in starts:
            b,i = s['batch'],s['rep']
            future = pool.submit(paths.sample,lib,b,i,k,s['j'],s['launch_sha256'])
            tasks[future] = out/f'world-{b}-{i}.npz'
        for f in as_completed(tasks):
            np.savez_compressed(tasks[f],**f.result())
            print('Recorded',tasks[f].name,flush=True)
    summary = rebuild(out,starts)
    (out/'summary.json').write_bytes(encode(summary))
    clean(HERE,head)
    clean(foundation,PIN)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(summary['checks'],summary['result']['comparisons'])


if __name__=='__main__':
    if sys.argv[1]=='verify':
        out = Path(sys.argv[2])
        meta = json.loads((out/'lock.json').read_bytes())
        assert meta['pre_run_bundle_sha256']==bundle() and meta['foundation']==PIN
        assert manifest(out)==(out/'SHA256SUMS').read_text()
        assert encode(rebuild(out,design()))==(out/'summary.json').read_bytes()
        print('Rebuilt starts, matched work, ledgers, living paths, late recovery and adjusted tests.')
    else:
        run(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
