"""CB-003B. Locked open-slab study and deterministic summary replay."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import mpmath
import numpy as np
import scipy

from extract_slab import PIN
from slab_drive import drive, CHANNELS
from slab_spectrum import matrices, evaluate, VOLUMES, V_SCALE

HERE = Path(__file__).resolve().parent
DATA = 'inputs/slab-003b.json'
BUNDLE = (DATA, 'extract_slab.py', 'Slab.lean', 'WallBound.lean', 'slab_spectrum.py', 'slab_clr.py',
          'slab_drive.py', 'slab_study.py', 'cb-003b.md', 'review-003b.md')
FILES = ('lock.json', 'raw.json', 'summary.json')


def digest(data):
    return sha256(data).hexdigest()


def bundle_hash():
    return digest(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0' for f in BUNDLE))


def encode(data):
    return (json.dumps(data, sort_keys=True, indent=2, allow_nan=False)+'\n').encode()


def clean(lock):
    def git(*args):
        return subprocess.check_output(['git', '-C', HERE, *args], text=True).strip()
    if git('rev-parse', 'HEAD') != lock or git('status', '--porcelain', '--untracked-files=all'):
        raise RuntimeError('Need a clean checkout at the requested study lock')


def inputs():
    data = json.loads((HERE/DATA).read_bytes())
    assert data['foundation'] == PIN and len(data['profiles']) == 16
    return data['profiles']


def eligible(profile):
    h, v = (profile[x+'_final_by_s'] for x in ('Kh', 'Kv'))
    assert len(h) == profile['N5'] == len(v)+1
    assert h == h[::-1] and v == v[::-1] and profile['ka5_warp'] == 0
    assert profile['group'] == 'SU(5)' and profile['channel_mode'] == '2ch_Kh_Kv'
    assert profile['alignment_mode'] == 'L2_full5D'
    return min(h+v) > .08 and profile['n_alive_final'] == profile['N5']


def difference(a, b):
    return float(np.max(abs(np.asarray(a)-np.asarray(b))))


def scan(profile, r):
    h, _, lap = matrices(profile)
    n = len(h)
    x, u, signs = (np.array(r[name]) for name in ('eigenvalues', 'basis', 'parity'))
    error = max(abs(x[0]), difference(u.T @ (h[:, None]*u), np.eye(n)),
                difference(lap @ u, h[:, None]*u*x), difference(u[::-1], u*signs),
                abs(u[0, 0]**2*h.sum()-1))
    curl_error = max(max(difference(a['direct'], a['reduced']), a['imaginary']) for a in r['curl'])
    time_error = max(difference(a['direct'], a['poles']) for a in r['temporal'])
    omit_error = abs(r['temporal'][0]['direct'][0]-r['temporal'][0]['plus_only'])
    pair_error = max(difference(a[c]['euclidean'], a['direct'][c])
                     for a in r['volumes'] if a['L'] == 4 for c in CHANNELS)
    rest = [a for a in r['volumes'] if a['momentum_index'][0] == 0]
    moving = [a for a in r['volumes'] if a['momentum_index'][0] != 0]
    assert [a['L'] for a in rest] == [a['L'] for a in moving] == list(VOLUMES)
    odd = r['points'][0]['energy'][1]
    ratios = {c: rest[-1][c]['weight']/rest[-2][c]['weight'] for c in CHANNELS}
    shrinking = all(np.all(np.diff([a[c]['edge'] for a in rest]) < 0) for c in CHANNELS)
    positive = all(a[c]['edge'] > 0 and a[c]['weight'] > 0 and min(a[c]['euclidean']) > 0
                   for a in r['volumes'] for c in CHANNELS)
    d = r['drive']
    t = d['tangent']
    corresponding = next(a for a in rest if a['L'] == d['L'])
    trace_error = max(abs(tr['convolution_at_4']-tr['delta_K'][32])
                      for c in CHANNELS for tr in d[c]['traces'])
    c0_error = max(abs(d[c]['c0']-corresponding[c]['euclidean'][0]) for c in CHANNELS)
    null = max(max(abs(np.array(d[c]['frozen']['delta_K']))) for c in CHANNELS)
    projection_error = max(difference(d['mean']['mirrored'], d['mean']['delta_P']),
                           difference(d['difference']['mirrored'], 0.))
    peaks = {c: [float(max(abs(np.array(tr['delta_K'])))) for tr in d[c]['traces']]
             for c in CHANNELS}
    gates = dict(
        path=error < 1e-8 and x[1] > 0 and min(abs(u[0])) > 0 and
             np.array_equal(signs, (-1)**np.arange(n)),
        gauge=curl_error < 1e-8 and all(a['nullity'] == 2*n for a in r['curl']),
        transfer=time_error < 1e-9 and omit_error > 1e-6 and
                 np.all(np.diff([a['energy'] for a in r['points']], axis=0) > 0),
        wick=positive and pair_error < 1e-9 and c0_error < 1e-10,
        volume=shrinking and rest[-1]['difference']['edge'] > odd and max(ratios.values()) < .2,
        drive=t['precision_error'] < 1e-15 and trace_error < 1e-7 and
              min(map(min, peaks.values())) > 1e-8 and max(null, projection_error) < 1e-14)
    return dict(source=profile['source'], gates={k: bool(v) for k, v in gates.items()},
                errors=dict(path=error, gauge=curl_error, temporal=time_error, wick=pair_error,
                            c0=c0_error, convolution=trace_error, null=null, mirror=projection_error),
                omitted_staggered_error=omit_error, odd_rest=odd, wall_zero_fraction=h[0]/h.sum(),
                min_wall_residue=min(u[0]**2), weight_ratio_32_over_16=ratios,
                mean_edge=rest[-1]['mean']['edge'], difference_edge=rest[-1]['difference']['edge'],
                moving_mean_edge=moving[-1]['mean']['edge'],
                moving_difference_edge=moving[-1]['difference']['edge'],
                last_archive_step=profile['trajectory_summary'][-1]['max_dK'],
                g=t['g'], matched_minus_archive=t['c_star']-t['c_archive'], peaks=peaks)


def summarize(raw):
    checks, excluded = [], []
    for p, r in zip(inputs(), raw['rows'], strict=True):
        assert p['source'] == r['source'] and eligible(p) == r['included']
        if r['included']:
            checks.append(scan(p, r))
        else:
            excluded.append(r['source'])
    gates = {name: all(row['gates'][name] for row in checks) for name in checks[0]['gates']}
    gates['coverage'] = len(checks) == 15 and len(excluded) == 1
    verdict = ('GAUSSIAN_PAIR_THRESHOLDS' if all(gates.values()) else 'UNRESOLVED_CONTROLS')
    return dict(verdict=verdict, gates=gates, profiles=checks, excluded=excluded,
                nonrelaxing_matched_walls=[r['source'] for r in checks if r['g'] <= 0],
                maximum_errors={k:max(r['errors'][k] for r in checks) for k in checks[0]['errors']})


def manifest(out):
    return ''.join(digest((out/f).read_bytes())+'  '+f+'\n' for f in FILES)


def run(lock, out):
    clean(lock)
    out.mkdir(parents=True, exist_ok=False)
    meta = dict(head=lock, pre_run_bundle_sha256=bundle_hash(), foundation=PIN,
                python=sys.version.split()[0], numpy=np.__version__, scipy=scipy.__version__,
                mpmath=mpmath.__version__, vertical_scale=V_SCALE)
    (out/'lock.json').write_bytes(encode(meta))
    raw = dict(meta=meta, rows=[])
    for p in inputs():
        row = dict(source=p['source'], included=eligible(p))
        print('study' if row['included'] else 'broken path', p['source'], flush=True)
        if row['included']:
            row.update(evaluate(p))
            row['drive'] = drive(p, row)
        raw['rows'].append(row)
        (out/'raw.json').write_bytes(encode(raw))
    summary = summarize(json.loads((out/'raw.json').read_bytes()))
    (out/'summary.json').write_bytes(encode(summary))
    clean(lock)
    (out/'SHA256SUMS').write_text(manifest(out))
    print(summary['verdict'], summary['gates'])


if __name__ == '__main__':
    mode, out = sys.argv[1], Path(sys.argv[2])
    if mode == 'verify':
        assert manifest(out) == (out/'SHA256SUMS').read_text()
        raw = json.loads((out/'raw.json').read_bytes())
        assert raw['meta'] == json.loads((out/'lock.json').read_bytes())
        assert raw['meta']['pre_run_bundle_sha256'] == bundle_hash()
        assert encode(summarize(raw)) == (out/'summary.json').read_bytes()
        print('Raw profile and trace summary recomputed. Bundle and hashes match.')
    else:
        run(mode, out)
