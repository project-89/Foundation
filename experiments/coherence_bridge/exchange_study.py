"""CB-003P. Matched large-lattice trial of the original unit elastic exchange."""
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

import exchange_paths as paths
from size_design import DATA, INDEX
from exchange_verdict import evaluate
from filter_ledger import DT, account
import interacting_engine as engine
from extract_slab import PIN
from matched_balance import DATA as CENTER, anchors
from repeat_design import DATA as SMALL
from thickness_study import clean, encode, manifest
from thickness_turn import calibration

HERE = Path(__file__).resolve().parent
BUNDLE = (CENTER,SMALL,DATA,'extract_slab.py','slab_spectrum.py','slab_clr.py','interacting_clr.py',
          'interacting_engine.py','thickness.py','thickness_turn.py','thickness_study.py',
          'load_paths.py','wall_load.py','branch_balance.py','matched_balance.py',
          'matched_paths.py','reliable_paths.py','reliable_verdict.py','repeat_design.py',
          'average_paths.py','average_verdict.py','filter_paths.py','filter_ledger.py',
          'corridor_paths.py','size_design.py','size_paths.py','size_verdict.py',
          'exchange_paths.py','exchange_verdict.py','exchange_study.py',
          'ExchangeWork.lean','ExchangeReturn.lean','cb-003p.md','review-003p.md')


def bundle():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


PANEL = [(b,i) for t,b,i in INDEX if t==paths.PERIOD]


def design():
    raw = (HERE/DATA).read_bytes()
    assert sha256(raw).hexdigest()=='600749ef45b63e6d5b640ce84c9890c09d8a9d8109b168f5f5f051ddcbfb82f2'
    starts = json.loads(raw)['starts']
    assert [(s['period'],s['batch'],s['rep']) for s in starts]==INDEX
    assert len({s['launch_sha256'] for s in starts})==64
    assert (paths.PERIOD,paths.MODES,paths.REPEATS)==(16,('full','elastic'),('A','B'))
    assert (paths.BLOCK,paths.LIMIT,paths.STEP,paths.PUSH)==(16,32,1.5,.02)
    assert paths.ARMS==('minus','center','plus')
    selected = [s for s in starts if s['period']==paths.PERIOD]
    warm, fresh = [], []
    for (b,i),s in zip(PANEL,selected,strict=True):
        key, streams = paths.seeds(b,i)
        assert key==s['warm_seed'] and s['j']==starts[b*8+i]['j']
        warm.append(key)
        fresh.extend(v for g in streams for v in g)
    assert len(fresh)==192 and min(fresh)>=89200000 and len(set(warm+fresh))==224
    return selected


def ledger(row,g,a):
    if a['lost'] or a['clipped_blocks']:
        return None
    mode,rep,arm = g['name'],g['repeat'],a['arm']
    result = account(row,mode,rep,arm)
    lag = 0.
    if mode=='elastic':
        prefix = f'{mode}_{rep}_{arm}_'
        lag = (row[prefix+'post'][-1]-row[prefix+'slow'][-1])[paths.WALL].mean()
        motion = result['dissipation']+result['loss']
        assert motion+result['correction'] >= (1-DT)*motion-1e-12
        assert result['rate_work'] >= result['storage']+DT*result['norm_in']/2-1e-12
    result['lag_wall'] = float(lag)
    return result


def rebuild(out,starts):
    assert len(list(out.glob('*.npz')))==len(starts)==32
    k = anchors()[1]
    worlds = []
    for (b,i),s in zip(PANEL,starts,strict=True):
        with np.load(out/f'world-{b}-{i}.npz',allow_pickle=False) as f:
            row = dict(f)
        w = paths.inspect_world(row,b,i,k,s['j'],s['launch_sha256'])
        assert w['alignment']==s['alignment']
        for g in w['schedules']:
            for a in g['arms']:
                a['ledger'] = ledger(row,g,a)
        worlds.append(w)
    assert len({w['launch_sha256'] for w in worlds})==32
    arms = [a for w in worlds for g in w['schedules'] for a in g['arms']]
    assert len(arms)==384
    checks = json.loads((out/'checks.json').read_bytes())
    gates = dict(engine=all(max(c['direct_error'],c['gauge_error'],c['column_vertical_error'])<1e-11
                            and c['column_action_error']<1e-8 for c in checks['boxes']),
                 response=all(checks['turn']['checks'].values()),
                 paths=all(a['min_motion']>1e-9 and a['source_error']<1e-10 and a['max_error']<1e-11
                           and not a['clipped_blocks'] for a in arms),
                 ledger=all(a['ledger'] is not None and a['ledger']['max_residual']<1e-9 for a in arms),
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
        boxes = [engine._check_box(lib,2,paths.PERIOD)]
        (out/'checks.json').write_bytes(encode(dict(boxes=boxes,turn=calibration())))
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
    print(summary['checks'],summary['paths'],summary['sweeps'],summary['lost'])


if __name__=='__main__':
    if sys.argv[1]=='verify':
        out = Path(sys.argv[2])
        meta = json.loads((out/'lock.json').read_bytes())
        assert meta['pre_run_bundle_sha256']==bundle() and meta['foundation']==PIN
        assert manifest(out)==(out/'SHA256SUMS').read_text()
        assert encode(rebuild(out,design()))==(out/'summary.json').read_bytes()
        print('Rebuilt matched releases, living trajectories, elastic work, response, joint stays and Holm decisions.')
    else:
        run(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
