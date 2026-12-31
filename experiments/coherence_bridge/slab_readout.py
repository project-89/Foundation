"""Descriptive checks after CB-003B. Read only the captured inputs and locked run."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def readout():
    data = json.loads((HERE/'receipts/cb-003b/raw.json').read_bytes())
    profiles = json.loads((HERE/'inputs/slab-003b.json').read_bytes())['profiles']
    chart, rows = [], []
    for row, p in zip(data['rows'], profiles, strict=True):
        assert row['source'] == p['source']
        if not row['included']:
            continue
        label = f"{p['N5']} layers · ξ = {p['xi_geom']:.0f} · {p['init_mode']}"
        series = []
        for v in row['volumes']:
            series.append([[v[c]['edge'], v[c]['weight'], v[c]['euclidean'][0]]
                           for c in ('mean', 'difference')])
        chart.append([label, row['points'][0]['energy'][1], series])
        t = row['drive']['tangent']
        rest = [v for v in row['volumes'] if not v['momentum_index'][0]]
        changes = {c: rest[-1][c]['euclidean'][0]/rest[-2][c]['euclidean'][0]-1
                   for c in ('mean', 'difference')}
        rows.append(dict(profile=label, g_matched=t['g'],
                         g_at_archive=1/3-t['c_archive']*t['dR_dK'],
                         drift_at_archive=t['c_archive']*t['R']-t['K']/3,
                         relative_total_change=changes))
    html = (HERE/'spectra-003b.html').read_text()
    assert chart == json.loads(html.split('const profiles=')[1].split(';')[0])
    return dict(rows=rows,
                negative_matched=sum(r['g_matched'] < 0 for r in rows),
                negative_at_archive=sum(r['g_at_archive'] < 0 for r in rows),
                max_relative_total_change={c: max(abs(r['relative_total_change'][c]) for r in rows)
                                           for c in ('mean', 'difference')})


if __name__ == '__main__':
    print(json.dumps(readout(), sort_keys=True, indent=2, allow_nan=False))
