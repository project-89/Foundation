"""CB-003Q. Predict from the interior at the forecast origin, never from the future."""
from hashlib import sha256
import json

import numpy as np

from average_verdict import adjust
from exchange_paths import ARMS, MODES, REPEATS, WALL
from exchange_verdict import contrast
from filter_ledger import DT
from moving_calibration import DATA, INSIDE
from reliable_verdict import TOL

HORIZON = 8
ENDPOINTS = np.arange(24,33)
ORIGINS = ENDPOINTS-HORIZON
CONTROLS = dict(forecast=('constant','swap','persist'), relation=('constant','swap','fixed'))


def calibration():
    raw = DATA.read_bytes()
    assert sha256(raw).hexdigest()=='d64b705af366119a19a42941b5906b76dd69167ad02994c08c8ea2a3328f42f2'
    c = json.loads(raw)
    assert c['interior']==INSIDE.tolist()
    return c


def displacement(interior, j, model, anchor):
    """The conditioning vector never contains a wall, slow state, or release label."""
    D, B = np.array(model['D']), np.array(model['B'])
    constant = np.linalg.solve(D, np.array(model['residual'])+j)
    shift = (interior-anchor[INSIDE]) @ np.linalg.solve(D,B).T
    return constant, shift


def forecast(walls, slow, target, force):
    # In coordinates about target, with the interior held for the forecast only.
    eye = np.eye(2)
    if slow is None:
        advance = eye-DT*force
        initial = walls-target
    else:
        advance = np.block([[eye-DT*(force+eye),DT*eye], [DT*eye,(1-DT)*eye]])
        initial = np.concatenate([walls-target,slow-target],axis=-1)
    assert np.max(abs(np.linalg.eigvals(advance)))<1
    return target+initial @ np.linalg.matrix_power(advance,32*HORIZON)[:2].T


def predict(start, slow, j, cal):
    """Input shape (repeat, kick, forecast origin, spatial coordinate)."""
    anchor = np.array(cal['anchor'])
    x = anchor[WALL]
    walls, interior = start[...,WALL], start[...,INSIDE]
    model = cal['pooled']
    bias, shift = displacement(interior,j,model,anchor)
    own = x+bias+shift
    targets = dict(fixed=x, constant=x+bias, own=own, swap=own[::-1])
    force = cal['mobility']*np.array(model['D'])
    predicted = {key:forecast(walls,slow,target,force) for key,target in targets.items()
                 if key!='fixed'}
    predicted['persist'] = walls
    return targets,predicted


def held(err):
    # Both signs, repeats and all late checks. Never average the two releases.
    signs = err[:,[0,2]]
    mean = signs.mean(axis=-1)
    return dict(mean=int(np.all(abs(mean)<TOL)),walls=int(np.all(abs(signs)<TOL)),
                minus=int(np.all(abs(mean[:,0])<TOL)),plus=int(np.all(abs(mean[:,1])<TOL)))


def mse(error):
    return float(np.mean(error**2))


def score(raw,mode,cal):
    def read(field):
        return np.array([[raw[f'{mode}_{r}_{a}_{field}'] for a in ARMS] for r in REPEATS])
    start = read('pre')[:,:,ORIGINS]
    slow = read('slow')[:,:,ORIGINS][...,WALL] if mode=='elastic' else None
    targets,predicted = predict(start,slow,float(raw['j']),cal)
    truth = read('post')[:,:,ENDPOINTS-1][...,WALL]
    assert truth.shape==(2,3,9,2)
    forecast_errors = {key:truth-p for key,p in predicted.items()}
    departures = {key:truth-p for key,p in targets.items()}
    # Swapping the predicted increments preserves their total size within a pair.
    # This cross-term checks the entire swap comparison independently of the losses.
    def paired(errors):
        a,b = errors['own']
        d = errors['swap'][0]-a
        np.testing.assert_allclose(errors['swap'][1],b-d,atol=2e-15,rtol=0)
        gain = float(np.mean((a-b+d)*d))
        np.testing.assert_allclose(gain,mse(errors['swap'])-mse(errors['own']),atol=1e-16,rtol=0)
        return gain
    relation = {key:err[:,1] for key,err in departures.items()}
    shift = targets['own']-targets['constant']
    return dict(forecast={k:mse(e) for k,e in forecast_errors.items()},
                relation={k:mse(e) for k,e in relation.items()},
                held={k:held(e) for k,e in departures.items()},
                paired_gain=dict(forecast=paired(forecast_errors),relation=paired(relation)),
                shift_sq=mse(shift),shift_peak=float(abs(shift).max()),
                repeat_shift_sq=mse(shift[0]-shift[1])/2,
                fixed_offset=float((targets['constant']-targets['fixed']).mean()),
                origin_interior_max=float(abs(start[...,INSIDE]-np.array(cal['anchor'])[INSIDE]).max()))


def summarize(rows):
    result = dict(starts=rows)
    for field in ('forecast','relation','held'):
        result[field] = {}
        for key in rows[0][field]:
            parts = [row[field][key] for row in rows]
            if field=='held':
                result[field][key] = {f:sum(r[f] for r in parts) for f in parts[0]}
            else:
                result[field][key] = sum(parts)/len(parts)
    result['shift_rms'] = float(np.sqrt(np.mean([r['shift_sq'] for r in rows])))
    result['repeat_shift_rms'] = float(np.sqrt(np.mean([r['repeat_shift_sq'] for r in rows])))
    result['largest_shift'] = max(r['shift_peak'] for r in rows)
    result['interior_excursion'] = max(r['origin_interior_max'] for r in rows)
    return result


def tracking(out,worlds):
    cal = calibration()
    starts = set(cal['launch_hashes'])
    old_keys = set(cal['keys'])
    modes, tests = {}, {}
    for mode in MODES:
        rows = []
        for w in worlds:
            b,i = w['batch'],w['rep']
            assert w['launch_sha256'] not in starts and w['warm_seed'] not in old_keys
            assert old_keys.isdisjoint(np.ravel(w['release_seeds']))
            with np.load(out/f'world-{b}-{i}.npz',allow_pickle=False) as raw:
                np.testing.assert_array_equal(raw['warm_K'],cal['anchor'])
                row = score(raw,mode,cal)
            rows.append(dict(batch=b,rep=i,**row))
        modes[mode] = panel = summarize(rows)
        for field,controls in CONTROLS.items():
            for other in controls:
                # Same two-sided sign rule as P, lower loss is favorable.
                test = contrast([{'loss':r[field]['own']} for r in rows],
                                [{'loss':r[field][other]} for r in rows],'loss')
                test['mean_gain'] = panel[field][other]-panel[field]['own']
                tests[f'{mode}.{field}.{other}'] = test
    adjust(list(tests.values()))
    for test in tests.values():
        test['gain'] = test['mean_gain']>0 and test['wins']>test['losses'] and test['adjusted']<=.05
    for mode,panel in modes.items():
        for field,controls in CONTROLS.items():
            panel[field+'_pass'] = all(tests[f'{mode}.{field}.{c}']['gain'] for c in controls)
        panel['passed'] = panel['forecast_pass'] and panel['relation_pass']
    return dict(horizon=HORIZON,modes=modes,tests=tests,passed=all(p['passed'] for p in modes.values()))
