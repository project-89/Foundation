"""CB-003U. Forecast error accounting and descriptive policy diagnostics.

Decompose a bias correction into its alignment with the remaining error
and the cost of its size. Re-asking the controller on the same input
measures action differences only. No outcomes are imputed for those choices.
"""
import json
from pathlib import Path
import sys
import numpy as np

from observer_control import ARMS, Controller, choose, state
from observer_score import FORKS, PREDICTORS, window
from interior_score import X, TOL
from thickness_study import encode, manifest

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003u'


def loss(truth,pred):
    mse = {k:float(np.mean((p-truth)**2)) for k,p in pred.items()}
    e = truth-pred['fresh']
    shift = pred['learned']-pred['fresh']
    cross = float(2*np.mean(e*shift))
    penalty = float(np.mean(shift**2))
    np.testing.assert_allclose(mse['fresh']-mse['learned'],cross-penalty,rtol=0,atol=1e-18)
    right = (e*shift)>0
    improve = right & (abs(shift)<2*abs(e))
    assert np.array_equal(improve,abs(e-shift)<abs(e))
    return dict(mse=mse,cross=cross,penalty=penalty,n=int(e.size),
                right=int(right.sum()),improve=int(improve.sum()),
                overshoot=int((right&~improve).sum()))


def choices(raw,record):
    rows = []
    for i,(r,k) in enumerate(FORKS):
        name = f'{r}_{k}_adaptive'
        live = raw[name+'_0_pre'][0]
        slow = raw[f'{r}_{k}_sham_0_slow'][0]
        j = float(raw['j'])
        ctl = Controller('adaptive',live,slow,j)
        ctl.step(0,live,slow)
        changes = []
        for n,d in enumerate((4,8),1):
            live = raw[f'{name}_{d}_pre'][0]
            slow = raw[f'{name}_{d-4}_slow'][-1]
            ctl.step(d,live,slow)
            idx = ctl.indices[d]
            assert idx==record['indices']['adaptive'][i][n]
            z = state(live,slow,j)
            correction = ctl.forecasts[d]['correction']
            fresh = choose(z,d)
            skew_only = choose(z,d,correction-correction.mean())
            center_only = choose(z,d,correction.mean())
            changes.append([idx!=fresh,idx!=skew_only,idx!=center_only,
                            idx!=record['indices']['plan'][i][n],
                            idx!=record['indices']['refresh'][i][n]])
        rows.append(changes)
    return np.array(rows)


def diagnose(y,summary):
    mid = abs(y.mean(axis=-1)-X)
    gap = abs(y[...,0]-y[...,1])/2
    maxerr = abs(y-X).max(axis=-1)
    np.testing.assert_allclose(mid+gap,maxerr,atol=1e-15,rtol=0)
    good = (maxerr<TOL).all(axis=1)
    assert good.sum(axis=0).tolist()==summary['instant']
    assert int(good.all(axis=1).sum())==summary['walls']
    np.testing.assert_allclose(np.mean(mid**2)+np.mean(gap**2),summary['mse'],rtol=0,atol=1e-17)
    return dict(center_mse=float(np.mean(mid**2)),gap_mse=float(np.mean(gap**2)),
                first_miss=int((~good[:,0]).sum()),later_only=int((good[:,0]&~good.all(axis=1)).sum()),
                center_miss=32-summary['mean'],wall_only=summary['mean']-summary['walls'])


def compute():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    data = json.loads((OUT/'summary.json').read_bytes())
    result,worlds = data['result'],data['worlds']
    starts = result['starts']
    truth = np.array([v['truth'] for v in starts])
    pred = {k:np.array([v['predictions'][k] for v in starts]) for k in PREDICTORS}
    forecasts = {'pooled':loss(truth,pred)}
    for i,d in enumerate((4,8)):
        forecasts[str(d)] = loss(truth[:,:,i],{k:v[:,:,i] for k,v in pred.items()})
    for k in PREDICTORS:
        np.testing.assert_allclose(forecasts['pooled']['mse'][k],result['forecast'][k],atol=1e-17,rtol=0)
    paths,changed = [],[]
    for w,s in zip(worlds,starts,strict=True):
        with np.load(OUT/'world-{batch}-{rep}.npz'.format(**w),allow_pickle=False) as f:
            raw = dict(f)
        changed.append(choices(raw,s))
        paths.append([[window(raw,r,k,a) for r,k in FORKS] for a in ARMS])
    names = ['without_memory','without_center','without_skew','vs_plan','vs_refresh']
    changes = dict(zip(names,np.sum(changed,axis=(0,1)).T.tolist(),strict=True))
    geometry,work = {},{}
    for i,a in enumerate(ARMS):
        geometry[a] = diagnose(np.stack([p[i] for p in paths]),result['policies'][a])
        parts = [w['ledger']['paths'][f'{r}_{k}_{a}'] for w in worlds for r,k in FORKS]
        work[a] = {f:float(np.mean([p[f] for p in parts])) for f in
                   ('rate_work','weighted','source_net','terminal','reset_distance','write')}
        work[a]['mean_jumps'] = np.mean([p['jumps'] for p in parts],axis=0).tolist()
        work[a]['shock_abs'] = float(np.mean([abs(p['shock_transfer']) for p in parts]))
    checks = {k:max(w['ledger'][k] for w in worlds)
              for k in ('residual','jump_error','state_error','source_error')}
    checks.update({k:min(w['ledger'][k] for w in worlds) for k in ('min_motion','min_block')})
    return dict(forecast=forecasts,changes=changes,geometry=geometry,
                policies=result['policies'],work=work,checks=checks)


if __name__=='__main__':
    data = compute()
    model = {k:data[k] for k in ('forecast','changes','policies')}
    view = (HERE/'observer_view.html.in').read_text().replace(
        '/*DATA*/null',json.dumps(model,sort_keys=True,separators=(',',':')))
    for path,blob in [(HERE/'receipts/followup-003u.json',encode(data)),(HERE/'observer-003u.html',view.encode())]:
        if sys.argv[1:]==['create']:
            with path.open('xb') as handle:
                handle.write(blob)
        assert path.read_bytes()==blob
    print('Rebuilt bias decomposition, same-state choices, work and figure.')
