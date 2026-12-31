"""CB-003S descriptive diagnostics. The locked score never calls this file."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

from average_paths import WALL
from interior_paths import REPEATS, KICKS, stem
from interior_score import X, AT
from reliable_verdict import TOL
from surprise_design import RADII, SENSORS, TREATMENTS
from thickness_study import encode, manifest

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003s'
FORKS = list(product(REPEATS,KICKS))
RULES = ('plan',*SENSORS)


def read_history(world,record):
    path = OUT/'world-{batch}-{rep}.npz'.format(**world)
    with np.load(path,allow_pickle=False) as archive:
        raw = dict(archive)
    branches = {a:np.stack([raw[stem(r,k,a)+'_post'][AT:,WALL]-X for r,k in FORKS])
                for a in TREATMENTS}
    accounts = world['ledger']['accounts']
    work = {}
    for key in record['policies']:
        rows = []
        for i,(r,k) in enumerate(FORKS):
            arm = 'sham'
            if key!='sham':
                size,rule = key.split('_')
                arm = size+'_'+record['chosen'][rule][i]
            settle,gap,tail = accounts[r+'_settle'],accounts[stem(r,k,'gap')],accounts[stem(r,k,arm)]
            amounts = {f:settle[f]+gap[f]+tail[f] for f in
                       ('rate_work','weighted','source_net','source_in','source_out')}
            rows.append(dict(**amounts,shock_transfer=gap['shock_transfer'],
                             write=tail['write'],reset_distance=tail['reset_distance'],
                             terminal=tail['final_storage']))
        work[key] = rows
    return branches,work


def decompose(arms,decisions,policies):
    """Average loss of both reset directions, then gain from the chosen direction."""
    control = arms['sham']
    errors = {'sham':control}
    directions = {}
    for size in RADII:
        up,down = arms[size+'_up'],arms[size+'_down']
        center = (up+down)/2
        half = (up-down)/2
        base = float(np.mean(center**2+half**2))
        details = dict(equal_polarity_mse=base,mean_half_response=float(half.mean()),
                       reset_penalty=base-policies['sham']['mse'],choice_gain={})
        for rule,signs in decisions.items():
            key = f'{size}_{rule}'
            s = signs[:,:,None,None]
            errors[key] = np.where(s>0,up,down)
            gain = float(-2*np.mean(s*center*half))
            np.testing.assert_allclose(base-gain,policies[key]['mse'],atol=1e-17,rtol=0)
            details['choice_gain'][rule] = gain
        directions[size] = details
    breakdown = {}
    for key,e in errors.items():
        mid = abs(e.mean(axis=-1))
        spread = abs(e[:,:,:,0]-e[:,:,:,1])/2
        np.testing.assert_allclose(mid+spread,abs(e).max(axis=-1),atol=1e-15,rtol=0)
        held = (mid+spread).max(axis=(1,2))<TOL
        mid_fail = mid.max(axis=(1,2))>=TOL
        assert int(held.sum())==policies[key]['walls']
        assert int(mid_fail.sum())==len(e)-policies[key]['mean']
        breakdown[key] = dict(mean_exit=int(mid_fail.sum()),additional_wall_exit=int((~held&~mid_fail).sum()),
                              max_mean_avg=float(mid.max(axis=(1,2)).mean()),
                              max_half_gap_avg=float(spread.max(axis=(1,2)).mean()),
                              rmse=float(np.sqrt(np.mean(e**2))))
    return directions,breakdown


def compute():
    assert (OUT/'SHA256SUMS').read_text()==manifest(OUT)
    summary = json.loads((OUT/'summary.json').read_text())
    result = summary['result']
    starts,worlds = result['starts'],summary['worlds']
    decisions = {p:np.where(np.array([w['chosen'][p] for w in starts])=='up',1,-1)
                 for p in RULES}
    correct = np.array([1,-1,1,-1])
    counts = {}
    for rule,signs in decisions.items():
        good = signs==correct
        counts[rule] = dict(opposed=int(good.sum()),both=int(good.reshape(-1,2).all(axis=1).sum()),
                            neither=int((~good).reshape(-1,2).all(axis=1).sum()),
                            switched=int((signs!=decisions['plan']).sum()))
    paths,work = zip(*(read_history(w,s) for w,s in zip(worlds,starts,strict=True)))
    arms = {a:np.stack([p[a] for p in paths]) for a in TREATMENTS}
    directions,breakdown = decompose(arms,decisions,result['policies'])
    prices = {}
    for key in result['policies']:
        flat = [v for record in work for v in record[key]]
        prices[key] = {f:float(np.mean([v[f] for v in flat])) for f in flat[0]}
        prices[key]['removed'] = sum(v['write']<0 for v in flat)
        prices[key]['shock_abs'] = float(np.mean([abs(v['shock_transfer']) for v in flat]))
    lag = np.array([s['prior_lag'] for s in starts])
    pre = np.array([s['before'] for s in starts])
    drift = np.array([[p['wall'] for p in s['signals']] for s in starts])+.02*correct
    reports = [w['ledger'] for w in worlds]
    checks = {k:max(r[k] for r in reports) for k in ('state_error','jump_error','source_error','residual')}
    checks.update({k:min(r[k] for r in reports) for k in ('min_block','min_motion')})
    return dict(counts=counts,median_lag=float(np.median(lag)),max_lag=float(lag.max()),
                ready=int((abs(pre-X)<TOL).all(axis=-1).sum()),max_shift_without_kick=float(abs(drift).max()),
                checks=checks,work=prices,direction=directions,breakdown=breakdown,
                bounds=result['blind_bounds'],policies=result['policies'])


if __name__=='__main__':
    data = compute()
    view = (HERE/'surprise_view.html.in').read_text()
    chart = {k:data[k] for k in ('policies','bounds','counts')}
    html = view.replace('/*DATA*/null',json.dumps(chart,sort_keys=True,separators=(',',':')))
    for path,blob in [(HERE/'receipts/followup-003s.json',encode(data)),(HERE/'surprise-003s.html',html.encode())]:
        if sys.argv[1:]==['create']:
            with path.open('xb') as f:
                f.write(blob)
        assert path.read_bytes()==blob
    print('Rebuilt sign choices, policy loss decomposition, work and comparison chart.')
