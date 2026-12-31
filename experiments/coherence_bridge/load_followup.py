"""CB-003G post-lock descriptive diagnostics and chart data from raw receipts."""
import json
from pathlib import Path
import sys

import numpy as np

from interacting_clr import R, alignment
from thickness import weights
from load_paths import CYCLE, X, TAIL, WALL

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003g'
FIGURE = HERE/'load-003g.html'


def control(row, index):
    """The eight independent chain means at fixed K, conditional on the profile."""
    x = row['x']
    j = []
    for i in range(8):
        with np.load(OUT/f'fixed-{index}-{i}.npz', allow_pickle=False) as a:
            p = a['plaq'][128:]
        z = (12*p[:, WALL] + p[:, [11, 20]])/13
        j.append(float(x/(3*R(x))-z.mean()))
    np.testing.assert_allclose(np.mean(j), row['control_j'], atol=1e-13, rtol=0)
    # The two equally weighted starts each supply four independent chain means.
    se = np.sqrt(sum(np.var(j[t::2], ddof=1) for t in [0, 1])/16)
    h = np.array(row['H'])
    d = np.diag(h)-row['S']
    idx = np.delete(np.arange(len(h)), WALL)
    g = d[np.ix_(idx, idx)]
    r = dict(x=x, chain_loads=j, scale=float(se))
    if np.linalg.eigvalsh(g)[0] <= 0:
        return r
    v = np.zeros(len(h))
    v[WALL] = 1/np.sqrt(2.)
    v[idx] = np.linalg.solve(g, -d[np.ix_(idx, WALL)] @ v[WALL])
    np.testing.assert_allclose((d @ v)[idx], 0., atol=1e-11)
    net = v @ d @ v
    np.testing.assert_allclose(net, row['blocks'][0]['even'], atol=1e-11, rtol=0)
    bare = (v*h) @ v
    r.update(relaxed_direction=v.tolist(), wall_share=float(1/(v @ v)),
             bare=float(bare), cost=float(net))
    if row['positive_H']:
        rayleigh = 1-net/bare
        assert rayleigh <= row['b']+1e-11
        r['relaxed_ratio'] = float(rayleigh)
    return r


def free(arm, group):
    """Only the explicit work of changing j. Count switches actually entered."""
    result, plot = [], []
    for i, hist in enumerate(group['histories']):
        with np.load(OUT/f'{arm}-{i}.npz', allow_pickle=False) as a:
            k, pre, post = a['stage'], a['pre'], a['post']
            proposed = a['proposal']
        levels = np.array(CYCLE if arm == 'cycle' else (0.,))
        changes = np.flatnonzero(np.r_[True, np.diff(k) != 0])
        entry = pre[changes][:, WALL].mean(axis=1)
        applied = levels[k[changes]]
        work = -20*np.diff(np.r_[0., applied])*entry
        assert len(changes) == len(hist['stages'])
        np.testing.assert_allclose(entry, [s['entry_mean'] for s in hist['stages']], atol=1e-13)
        # Stage 0 starts from an unloaded reference. Stages 1–4 return
        # to the initial source level, generally at a different state.
        closed = len(changes) >= 5 and not hist['stages'][4]['lost']
        result.append(dict(rep=i, work=work.tolist(), total_until_stop=float(work.sum()),
                           return_segment=float(work[1:5].sum()) if closed else None))
        trajectory = np.vstack((pre[0], post))
        if hist['lost']:
            trajectory[-1] = proposed[-1]
        plot.append(trajectory[:, WALL].min(axis=1).round(6).tolist())
    return result, plot


def trace_loads():
    j = np.zeros((8, len(X)))
    for i in range(8):
        with np.load(OUT/f'trace-{i}.npz', allow_pickle=False) as a:
            for s, x in enumerate(X if i < 4 else X[::-1]):
                p = a['plaq'][64+4*(48*(s+1)-TAIL):64+4*48*(s+1)]
                j[i, s if i < 4 else len(X)-1-s] = x/(3*R(x))-((12*p[:, WALL]+p[:, [11, 20]])/13).mean()
    return j


def local_changes(rows, stats):
    """Separate motion on a stationary branch from joining the actual profiles.

    Tilt both ways on every adjacent grid segment, including the full change
    in horizontal and mixed couplings. The weights are correlated sweep data.
    Their concentration is a diagnostic only.
    """
    sources = []
    for i, row in enumerate(rows):
        a = alignment(np.array(row['K']))[0]
        loops = []
        for rep in range(8):
            with np.load(OUT/f'fixed-{i}-{rep}.npz', allow_pickle=False) as raw:
                loops.append(raw['plaq'][128:])
        sources.append((np.vstack(loops) @ a.T)*weights(11))

    def tilt(q, change):
        logweight = 32*(q @ change)
        w = np.exp(logweight-logweight.max())
        w /= w.sum()
        c = q[:, WALL].mean(axis=1)/10
        return float(w @ c-c.mean()), float(1/(len(w)*(w @ w)))

    result = []
    for i, (left, right) in enumerate(zip(rows, rows[1:])):
        x, y = left['x'], right['x']
        dk = np.array(right['K'])-left['K']
        dd = y/(3*R(y))-x/(3*R(x))
        forward, fw = tilt(sources[i], dk)
        reverse, rw = tilt(sources[i+1], -dk)
        # On the actual chord the derivative of j along dK is
        # the mean of the two wall rows of D times dK, divided by 10.
        chord = sum(((np.diag(r['H'])-r['S']) @ dk)[WALL].mean()/20 for r in (left, right))
        branch = None
        if 'slope' in left and 'slope' in right:
            branch = (y-x)*(left['slope']+right['slope'])/2
        idx = np.delete(np.arange(len(dk)), WALL)
        actual = float(np.linalg.norm(dk[idx]))
        implied = None
        if all('relaxed_direction' in f for f in stats[i:i+2]):
            # The unit wall vector has components 1/sqrt(2). Varying
            # each wall by dx therefore multiplies the lift by sqrt(2).
            avg = np.mean([f['relaxed_direction'] for f in stats[i:i+2]], axis=0)
            implied = float(np.sqrt(2)*(y-x)*np.linalg.norm(avg[idx]))
        result.append(dict(x=x, y=y, observed_interior_norm=actual,
                           tangent_interior_norm=implied, observed=right['control_j']-left['control_j'],
                           branch=branch, chord=float(chord), forward=float(dd-forward),
                           reverse=float(dd+reverse), weight_fractions=[fw, rw]))
    return result


def summarize():
    s = json.loads((OUT/'summary.json').read_bytes())
    groups = s['groups']
    points = s['fixed']+([s['probe']] if s['probe'] else [])
    stats = [control(r, i) for i, r in enumerate(points)]
    chart = dict(grid=[], schedule=list(CYCLE), decision=s['result'])
    data = dict(controls=stats, changes=local_changes(s['fixed'], stats))
    if s['fixed']:
        loads = trace_loads()
        data['trace_loads'] = loads.tolist()
        np.testing.assert_allclose(loads.mean(axis=0), [r['j'] for r in s['fixed']], atol=1e-13)
        for i, (r, a) in enumerate(zip(points, stats)):
            obs = {k:r.get(k) for k in ('x','j','control_j','even','odd','ok','b','low','high','sign')}
            obs.update(central=r['blocks'][0].get('even'), scale=a['scale'], probe=i == len(X))
            if i < len(X):
                obs.update(up=float(loads[:4, i].mean()), down=float(loads[4:, i].mean()))
            chart['grid'].append(obs)
    for arm in ('cycle','zero'):
        data[arm], chart[arm] = free(arm, groups[arm])
        chart[arm+'_stages'] = groups[arm]['stages']
    return data, chart


if __name__ == '__main__':
    data, chart = summarize()
    if len(sys.argv) == 1:
        print(json.dumps(data, allow_nan=False, sort_keys=True, indent=2))
    else:
        marker = 'const data='
        head, rest = FIGURE.read_text().split(marker, 1)
        old, tail = rest.split(';', 1)
        text = json.dumps(chart, allow_nan=False, separators=(',', ':'))
        if sys.argv[1] == 'write':
            FIGURE.write_text(head+marker+text+';'+tail)
        else:
            assert text == old
            print('Plot matches raw paths, sources, control estimates and sensitivity checks.')
