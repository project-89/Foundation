"""Unregistered CB-003F path diagnostics and compact interactive chart data."""
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003f'
PAGE = HERE/'thickness-003f.html'


def scan():
    result = json.loads((OUT/'summary.json').read_bytes())
    calibration = json.loads((OUT/'checks.json').read_bytes())['turn']
    thresholds = [calibration['K_turn'], .6, .4, .2, .08]
    m = calibration['d_min']
    rows, view = [], []
    for box in result['boxes']:
        n, l, t = (box[x] for x in ('N', 'L', 'T'))
        group = dict(N=n, L=l, T=t)
        records, traces = [], []
        for i, history in enumerate(box['histories']):
            with np.load(OUT/f'N{n}-L{l}-T{t}-live-{i}.npz', allow_pickle=False) as f:
                post = f['K'][:, [0, n-1]]
                held = np.maximum(f['plaq'][64:].reshape(-1, 4, 2*n-1).mean(axis=1), 0.)
            # At a deletion show the finite proposal, never the forced jump to zero.
            if history['lost']:
                post[-1] = [w['proposal'] for w in history['walls']]
            weaker = post.min(axis=1)
            align = (12*held[:, [0, n-1]] + held[:, [n, 2*n-2]])/13
            hit = []
            for level in thresholds:
                where = np.flatnonzero(weaker <= level)
                hit.append(int(where[0]) if len(where) else None)
            assert (hit[-1] is not None) == any(j in (0, n-1)
                                                 for j in history['initial_crossings'])
            assert hit[0] == min((w['turn'] for w in history['walls']
                                 if w['turn'] is not None), default=None)
            # Include both sides, irrespective of which crosses first.
            records.append(dict(rep=i, hit=hit, minimum=float(weaker.min()),
                                last=float(weaker[-1]), both_low=int(np.all(align < m, axis=1).sum()),
                                last_alignment=align[-1].tolist(),
                                return_above_turn=bool(hit[0] is not None and
                                                       np.any(weaker[hit[0]:] > thresholds[0]))))
            traces.append(weaker.round(6).tolist())
        rows.append(dict(**group, records=records))
        f = box.get('fixed', {})
        view.append(dict(**group, traces=traces, losses=box['losses'], b=f.get('b'),
                         high=f.get('high'), verdict=box['verdict']))
    probes = [dict(k=f['K'][0], wall=f['wall_curvature'], full=f['stiffness_min'],
                   b=f['b'], residual=f['wall_residual'])
              for f in (row['fixed'] for row in result['transient'])]
    return dict(thresholds=thresholds, boxes=rows), view, probes


if __name__ == '__main__':
    extra, view, probes = scan()
    if len(sys.argv) == 1:
        print(json.dumps(extra, indent=2, allow_nan=False, sort_keys=True))
    else:
        page = PAGE.read_text()
        for label, data in (('boxes', view), ('probes', probes)):
            marker = 'const '+label+'='
            head, rest = page.split(marker, 1)
            old, tail = rest.split(';', 1)
            encoded = json.dumps(data, allow_nan=False, separators=(',', ':'))
            if sys.argv[1] == 'write':
                page = head+marker+encoded+';'+tail
            else:
                assert old == encoded
        if sys.argv[1] == 'write':
            PAGE.write_text(page)
        else:
            print('Chart paths, curvatures and feedback estimates match the receipts.')
