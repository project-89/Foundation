"""CB-003H descriptive diagnostics. Keep fitted and observed quantities separate."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

from branch_balance import Ensemble, GRID, W, V, REPS, KEEP
from release_study import anchor, bank

ROOT = Path(__file__).resolve().parent
OUT = ROOT/'receipts/cb-003h'
FIG = ROOT/'release-003h.html'


def influence(model, row):
    """Linearized error of the inferred support after rebalancing the interior.

    Each chain is one sampling unit. At an exact load extremum the shift
    in the minimizing wall position has zero first-order contribution.
    The estimate is conditional on the model and fitted branch.
    """
    k, u = np.array(row['K']), np.array(row['tangent'])
    z = V*(model.centered @ (k-model.base))
    w = np.exp(z-z.max())
    w /= w.sum()
    q = model.centered @ u
    by_chain = -REPS*(w*(q-w @ q)).reshape(REPS,-1).sum(axis=1)/20
    assert abs(by_chain.sum()) < 1e-10
    scale = np.sqrt(sum(np.var(by_chain[i::2],ddof=1) for i in (0,1))/(2*REPS))
    return dict(values=by_chain.tolist(), scale=float(scale))


def fit_scale(model, fit, plan):
    """Model-implied distances only. The interpolation has no confidence label."""
    if not fit.get('minimum'):
        return None
    m = fit['minimum']
    x0 = m['x']
    row = dict(x=x0, j=m['j'], minimum_influence=influence(model,m))
    if model.solve(GRID[-1])['b'] < .99:
        x99 = brentq(lambda x:model.solve(x)['b']-.99, x0, GRID[-1], xtol=1e-10)
        u = model.solve(x99)
        row.update(x99=float(x99), delta_x=float(x99-x0), delta_load=u['j']-m['j'])
    if plan:
        j = plan[0]['j']
        row['above_minimum'] = j-m['j']
        row['launch_load_scales'] = [influence(model,model.solve(plan[i]['x']))['scale']
                                     for i in (1,4)]
        if 0 < j-m['j'] and min(fit['grid'][i]['j'] for i in (0,-1)) > j:
            row['roots'] = [float(brentq(lambda x:model.solve(x)['j']-j, l,r,xtol=1e-10))
                            for l,r in [(GRID[0],x0),(x0,GRID[-1])]]
    return row


def check_influence(data):
    """Perturb a single chain weight and independently refit the interior."""
    errors = []
    for g, name in enumerate(('design', 'independent')):
        model = Ensemble(anchor(), bank(OUT, g))
        row = data[name]
        step = .0005
        for i in (0, 5):
            loads = []
            for change in (-step, step):
                model.prior = np.ones(REPS*KEEP)
                model.prior.reshape(REPS, KEEP)[i] += change
                loads.append(model.solve(row['x'])['j'])
            slope = (loads[1]-loads[0])/(2*step)
            errors.append(abs(slope-row['minimum_influence']['values'][i]/REPS))
    assert max(errors) < 1e-10
    print(f'Maximum absolute chain derivative discrepancy {max(errors):.5g}')


def sample_paths(s):
    by_arm = {}
    diagnostics = {}
    for spec in s['training']['plan']:
        name = spec['arm']
        paths, ends, first = [], [], []
        histories = s['groups'][name]['histories']
        for i, h in enumerate(histories):
            with np.load(OUT/f'{name}-{i}.npz',allow_pickle=False) as raw:
                states = np.vstack((raw['pre'][0],raw['post']))
                if h['lost']:
                    states[-1] = raw['proposal'][-1]
                block = raw['plaq'][64:68].mean(axis=0)
            wall = states[:, W].mean(axis=1)
            first.append(float((12*block[W]+block[[11,20]]).mean()/13+spec['j']))
            np.testing.assert_allclose(wall[0],spec['x'],atol=1e-13,rtol=0)
            for step, val in h['wall_mean'].items():
                if val is not None:
                    np.testing.assert_allclose(wall[int(step)],val,atol=1e-13,rtol=0)
            paths.append(wall.round(7).tolist())
            ends.append(h['lost'])
        # Mean only while every chain is connected. A final failed
        # proposal is for path display only.
        length = min(len(p)-int(d) for p,d in zip(paths,ends))
        by_arm[name] = dict(x=spec['x'],traces=paths,lost=ends,
                            mean=np.mean([p[:length] for p in paths],axis=0).round(7).tolist())
        diagnostics[name] = dict(last_complete=length-1, first_loaded_alignment=first,
                                 first_change=float(np.mean([h['wall_mean']['1']-spec['x']
                                                   for h in histories]))
                                 if length>1 else None)
    return diagnostics, by_arm


def compute():
    s = json.loads((OUT/'summary.json').read_bytes())
    train, check = s['training'], s['check']
    plan = train['plan']
    diag, curves = sample_paths(s)
    data = dict(arms=diag)
    for g, (label, fit) in enumerate([('design',train),('independent',check)]):
        data[label] = fit_scale(Ensemble(anchor(),bank(OUT,g)),fit,plan)
    levels = []
    for a,b in zip(train.get('grid',[]),check.get('grid',[])):
        levels.append(dict(x=a['x'], design=a['j'], independent=b['j'], E=b['even'],
                           band=b.get('even_range'), b=b['b'], bounds=b.get('b_range')))
    view = dict(grid=levels, paths=curves, turn=check.get('minimum',{}).get('x'),
                load=plan[0]['j'] if plan else None, bracket=s['result']['bracket'],
                checkpoints={k:s['result'].get(k,{}) for k in ('left','right')})
    return data, view


if __name__ == '__main__':
    data, view = compute()
    if len(sys.argv)==1:
        print(json.dumps(data,allow_nan=False,indent=2,sort_keys=True))
    else:
        marker = 'const study='
        head, rest = FIG.read_text().split(marker,1)
        old, tail = rest.split(';',1)
        text = json.dumps(view,allow_nan=False,separators=(',',':'))
        if sys.argv[1]=='write':
            FIG.write_text(head+marker+text+';'+tail)
        elif sys.argv[1]=='verify':
            check_influence(data)
            assert text==old
            print('All displayed trajectories, sources and static estimates reproduced.')
        else:
            raise SystemExit('Expected write, verify or no argument.')
