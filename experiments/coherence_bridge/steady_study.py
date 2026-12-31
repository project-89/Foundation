"""CB-003Z. Zero-support steady trickle persistence, shock stability, and reversible skew gradient."""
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

import handoff_study
import interacting_engine as engine
from extract_slab import PIN
from interior_design import reference
from matched_balance import anchors
from steady_ledger import ledger
from steady_paths import L, PERIOD, design, inspect_world, sample
from steady_score import summarize, world_record
from thickness_study import clean, encode, manifest
from thickness_turn import calibration

HERE = Path(__file__).resolve().parent
BUNDLE = handoff_study.BUNDLE + (
    'SteadyGradient.lean', 'inputs/steady-003z.json', 'steady_model.py',
    'steady_control.py', 'steady_paths.py', 'steady_ledger.py',
    'steady_score.py', 'steady_audit.py', 'steady_rehearse.py',
    'steady_study.py', 'cb-003z.md', 'review-003z.md',
)


def bundle():
    return sha256(b''.join(f.encode() + b'\0' + (HERE / f).read_bytes() + b'\0' for f in BUNDLE)).hexdigest()


def rebuild(out):
    assert len(list(out.glob('*.npz'))) == 32
    worlds, rows = [], []
    for start in design():
        with np.load(out / 'world-{batch}-{rep}.npz'.format(**start), allow_pickle=False) as f:
            raw = dict(f)
        w = inspect_world(raw, start, anchors()[1])
        if w['settle_complete']:
            w['ledger'] = ledger(raw)
            rows.append(world_record(raw, w['ledger']['paths']))
        worlds.append(w)
    launches = {w['launch_sha256'] for w in worlds}
    from moving_score import calibration as reference_data
    assert len(launches) == 32 and launches.isdisjoint(reference_data()['launch_hashes'])
    checks = json.loads((out / 'checks.json').read_bytes())
    records = [w['ledger'] for w in worlds if w['settle_complete']]
    zero_tail = bool(records and all(r['zero_tail_ok'] for r in records))
    gates = dict(
        engine=all(max(c['direct_error'], c['gauge_error'], c['column_vertical_error']) < 1e-11
                   and c['column_action_error'] < 1e-8 for c in checks['boxes']),
        response=all(checks['turn']['checks'].values()),
        settle=len(records) == 32,
        reference=all(w['full_support_complete'] for w in worlds),
        domain=all(w['upper_ok'] for w in worlds),
        living=bool(records and all(r['min_block'] > 0 and r['min_motion'] > 1e-9
                                    and r['min_motion_win'] > 1e-9 for r in records)),
        reconstruction=bool(records and all(r['state_error'] < 1e-11 and r['source_error'] < 1e-10
                                            for r in records)),
        work=bool(records and all(r['residual'] < 1e-9 and r['jump_error'] < 1e-13 for r in records)),
        zero_tail=zero_tail,
    )
    if len(rows) == 32:
        summary = summarize(rows, gates)
    else:
        summary = dict(n_worlds=len(rows), gates=gates, arms=None, tests=None,
                       shock_summary=None, probe_readiness=None, result=None)
    summary.update(
        worlds=worlds,
        checks=gates,
        sweeps=sum(w['sweeps'] for w in worlds),
        updates=sum(w['updates'] for w in worlds),
        detachments=sum(len(w['lower_detachments']) for w in worlds),
    )
    return summary


def run(head, foundation, out):
    clean(HERE, head)
    clean(foundation, PIN)
    reference()
    starts = design()
    k = anchors()[1]
    meta = dict(head=head, pre_run_bundle_sha256=bundle(), foundation=PIN,
                source_sha256=engine.SHA256, python=sys.version.split()[0],
                clang=subprocess.check_output(['clang', '--version'], text=True).splitlines()[0],
                numpy=np.__version__, scipy=scipy.__version__, mpmath=mpmath.__version__)
    out.mkdir(parents=True, exist_ok=False)
    (out / 'lock.json').write_bytes(encode(meta))
    print(meta, flush=True)
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=8) as pool:
        lib = engine.compile_engine(foundation, tmp)
        checks = dict(boxes=[engine._check_box(lib, L, PERIOD)], turn=calibration())
        (out / 'checks.json').write_bytes(encode(checks))
        tasks = {pool.submit(sample, lib, start, k): out / 'world-{batch}-{rep}.npz'.format(**start)
                 for start in starts}
        for future in as_completed(tasks):
            np.savez_compressed(tasks[future], **future.result())
            print('Recorded', tasks[future].name, flush=True)
    summary = rebuild(out)
    (out / 'summary.json').write_bytes(encode(summary))
    clean(HERE, head)
    clean(foundation, PIN)
    (out / 'SHA256SUMS').write_text(manifest(out))
    print(summary['checks'], summary['updates'], summary['sweeps'], 'detachments:', summary['detachments'])


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        out = Path(sys.argv[2])
        meta = json.loads((out / 'lock.json').read_bytes())
        assert meta['pre_run_bundle_sha256'] == bundle() and meta['foundation'] == PIN
        assert manifest(out) == (out / 'SHA256SUMS').read_text()
        assert encode(rebuild(out)) == (out / 'summary.json').read_bytes()
        print('Rebuilt all 13 branches, parity resets, shock ledgers, zero-support tail, 9 Holm tests, and 7 verdicts.')
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
