"""CB-003D. Locked deterministic reduction, controlled paths and Gaussian reference."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import mpmath
import numpy as np
import scipy

from extract_slab import PIN
from slab_spectrum import V_SCALE
import temporal_gauge as gauge
import temporal_memory as memory
import temporal_work as work

HERE = Path(__file__).resolve().parent
PROFILE = 'inputs/slab-003b.json'
PILOT = 'receipts/cb-003c/summary.json'
INPUTS = {PROFILE: 'eb42c993d5b2a298e60580f3c829d0a245abd0fb5ccc573ffa8f0044a135ff12',
          PILOT: 'ecf2bfd3a1f1c30f7d6bfbfc912c2fa54e8061ee57d7ce604c875db4774a7274'}
BUNDLE = (*INPUTS, 'extract_slab.py', 'slab_clr.py', 'slab_spectrum.py', 'interacting_free.py',
          'interacting_clr.py', 'temporal_gauge.py', 'temporal_memory.py', 'temporal_work.py',
          'temporal_study.py', 'Storage.lean', 'TransferClock.lean', 'cb-003d.md', 'review-003d.md')
BOXES = ((2, 8), (2, 16), (4, 8))
FILES = ('lock', 'memory', 'work', 'gauge', 'summary')


def encode(x):
    return (json.dumps(x, allow_nan=False, sort_keys=True, indent=2)+'\n').encode()


def load(file):
    return json.loads(file.read_bytes())


def bundle():
    for f, digest in INPUTS.items():
        assert sha256((HERE/f).read_bytes()).hexdigest() == digest
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE)).hexdigest()


def clean(root, head):
    def git(*args):
        return subprocess.check_output(['git', '-C', root, *args], text=True).strip()
    if git('rev-parse', 'HEAD') != head or git('status', '--porcelain', '--untracked-files=all'):
        raise RuntimeError('Expected clean checkout at '+head)


def inputs():
    archive = load(HERE/PROFILE)
    assert archive['foundation'] == PIN
    p, = [r for r in archive['profiles'] if r['N5'] == 12 and r['xi_geom'] == 10.
          and r['init_mode'] == 'cold']
    k = np.array(p['Kh_final_by_s']+p['Kv_final_by_s'])
    boxes = load(HERE/PILOT)['boxes']
    assert [(b['L'], b['T']) for b in boxes] == list(BOXES)
    return k, float(100*V_SCALE), boxes


def manifest(out):
    return ''.join(sha256((out/f'{f}.json').read_bytes()).hexdigest()+f'  {f}.json\n'
                   for f in FILES)


def summarize(out):
    assert load(out/'lock.json')['pre_run_bundle_sha256'] == bundle()
    rows = load(out/'memory.json')
    assert [(r['L'], r['T'], r['parity']) for r in rows] == [
        (l, t, p) for l, t in BOXES for p in (1, -1)]
    m = [dict(L=r['L'], T=r['T'], parity=r['parity'], **memory.summarize(r)) for r in rows]
    w = work.summarize(load(out/'work.json'))
    spectra = load(out/'gauge.json')
    assert [r['L'] for r in spectra] == [2, 4]
    g = [dict(L=r['L'], **gauge.summarize(r)) for r in spectra]
    checks = dict(memory=all(r['checks_pass'] for r in m),
                  work=all(w['checks'][key] for key in ('interior', 'living', 'quadrature')),
                  gauge=all(all(r['checks'].values()) for r in g))
    outcomes = dict(memory_resolved=all(r['memory_resolved'] for r in m),
                    decaying_real_generators=all(r['stable'] and r['complex_pairs']['block'] == 0
                                                 for r in m),
                    work_pattern=all(w['checks'].values()))
    return dict(checks=checks, outcomes=outcomes, memory=m, work=w, gauge=g)


def run(lock, foundation, out):
    clean(HERE, lock)
    clean(foundation, PIN)
    meta = dict(head=lock, pre_run_bundle_sha256=bundle(), foundation=PIN,
                python=sys.version.split()[0], numpy=np.__version__,
                scipy=scipy.__version__, mpmath=mpmath.__version__)
    out.mkdir(parents=True, exist_ok=False)
    (out/'lock.json').write_bytes(encode(meta))
    k, rho, boxes = inputs()
    rows = [dict(L=b['L'], T=b['T'], **memory.measure(b['frozen']['response']['tangent'], p))
            for b in boxes for p in (1, -1)]
    (out/'memory.json').write_bytes(encode(rows))
    (out/'work.json').write_bytes(encode(work.measure(k, rho)))
    spectra = [gauge.measure(k[:12], rho*k[12:], l) for l in (2, 4)]
    (out/'gauge.json').write_bytes(encode(spectra))
    summary = summarize(out)
    (out/'summary.json').write_bytes(encode(summary))
    clean(HERE, lock)
    clean(foundation, PIN)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(meta)
    print(summary['checks'], summary['outcomes'])


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        out = Path(sys.argv[2])
        assert (out/'SHA256SUMS').read_text() == manifest(out)
        assert encode(summarize(out)) == (out/'summary.json').read_bytes()
        print('Bundle and hashes verified. All summaries recomputed exactly from raw files.')
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
