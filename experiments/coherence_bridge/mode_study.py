"""CB-003. Locked full spectra, nonlinear winding waves and a bulk control."""
from hashlib import sha256
import math
from pathlib import Path
import json
import subprocess
import sys
import numpy as np
import scipy

import bulk_control
import mode_spectrum as modes
import wave_test

HERE = Path(__file__).resolve().parent
BUNDLE = ('Bias.lean','Dispersion.lean','diamond_dynamics.py','mode_spectrum.py',
          'bulk_control.py','wave_test.py','mode_study.py','cb-003.md')


def digest(data):
    return sha256(data).hexdigest()


def bundle_hash():
    return digest(b''.join(name.encode()+b'\0'+(HERE/name).read_bytes()+b'\0'
                           for name in BUNDLE))


def encode(data):
    return (json.dumps(data,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()


def clean(lock):
    def git(*args):
        return subprocess.check_output(['git','-C',HERE,*args],text=True).strip()
    if git('rev-parse','HEAD')!=lock or git('status','--porcelain','--untracked-files=all'):
        raise RuntimeError('Need a clean checkout at the requested study lock')


def summarize(raw):
    spectrum = modes.spectrum_summary(raw['finite'])
    bulk = bulk_control.summarize(raw['bulk'])
    waves = wave_test.wave_summary(raw['waves'])
    limit = modes.limit()
    last = limit['rows'][-1]
    traces = waves['traces']
    targets = {r['n']:r['speed'] for r in limit['rows']}
    peaks = waves['peaks']
    gates = dict(
        finite=all(v['passed'] for v in spectrum),
        positive_control=bulk['passed'],
        nulls=max(waves['aligned_null'],waves['frozen_null'])<1e-8,
        balance=waves['energy_error']<1e-4 and waves['min_k']>0 and waves['momentum_error']<1e-10,
        transfer=all(max(a['v_error'],a['k_error'])<.003 and a['peak']>.05
                     and max(a['reversal_error'],a['quadrature'])<2e-5 for a in traces),
        velocity=all(a[key] is not None and abs(a[key]/targets[a['n']]-1)<.02
                     for a in traces for key in ('velocity_speed','bond_speed')),
        limit=abs(last['speed']/limit['speed']-1)<.002 and
              abs(last['residue']/limit['residue']-1)<.002 and limit['residue']>.05,
        pulse=waves['pulse_error']<.003 and all(
            peaks[i]['right']>peaks[i-1]['right'] and peaks[i]['left']>peaks[i-1]['left']
            for i in range(1,len(peaks))) and min(peaks[-1]['left'],peaks[-1]['right'])>48)
    verdict = ('PROPAGATING_RESPONSE_ON_EXISTING_PHASE_BRANCH' if all(gates.values())
               else 'UNRESOLVED_MODEL_OR_CONTROLS')
    return dict(verdict=verdict,gates=gates,finite=spectrum,bulk=bulk,waves=waves,limit=limit)


def run(lock,out):
    clean(lock)
    out.mkdir(parents=True,exist_ok=False)
    meta = dict(head=lock,pre_run_bundle_sha256=bundle_hash(),python=sys.version.split()[0],
                numpy=np.__version__,scipy=scipy.__version__)
    (out/'lock.json').write_bytes(encode(meta))
    raw = dict(meta=meta,finite=[],waves=[])
    for n in (3,4):
        for angle in (0.,modes.BIAS,-modes.BIAS,math.pi/6):
            print('full diamond',n,angle,flush=True)
            raw['finite'].append(modes.finite(n,angle))
    print('two-layer control',flush=True)
    raw['bulk'] = bulk_control.measure(modes.INERTIA)
    (out/'raw.json').write_bytes(encode(raw))
    raw['waves'] = wave_test.measure()
    (out/'raw.json').write_bytes(encode(raw))
    summary = summarize(json.loads((out/'raw.json').read_bytes()))
    (out/'summary.json').write_bytes(encode(summary))
    clean(lock)
    (out/'SHA256SUMS').write_text(''.join(digest((out/f).read_bytes())+'  '+f+'\n'
                                for f in ('lock.json','raw.json','summary.json')))
    print(summary['verdict'])


if __name__ == '__main__':
    mode,out = sys.argv[1],Path(sys.argv[2])
    if mode=='verify':
        raw = json.loads((out/'raw.json').read_bytes())
        assert raw['meta'] == json.loads((out/'lock.json').read_bytes())
        assert raw['meta']['pre_run_bundle_sha256']==bundle_hash()
        assert encode(summarize(raw))==(out/'summary.json').read_bytes()
        print('Summary recomputed from raw spectra and traces. Bundle matches.')
    else:
        run(mode,out)
