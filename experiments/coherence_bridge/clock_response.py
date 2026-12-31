"""Exploratory CB-003W. Compare advancing a pulse with delivering it at 8.

Use the actual issued changes in S on each matched path. The linear
propagation of that difference is diagnostic, not a prediction available
to the controller. The residual includes model error and all later changes
in the living response, not just random fluctuations.
"""
import numpy as np
import sys

from clock_control import PROJECT, I, SIZE, STEP, WALL, state
from clock_followup import OUT, HERE, FORKS, TIMES, X, TOL, encode, manifest
from observer_score import window


def effects(raw,r,k,d):
    name = f'{r}_{k}_f{d}'
    current = raw[f'{name}_{d}_slow'][0]
    old = raw[f'{name}_{d-1}_slow'][-1]
    delta = (current-old)[I]
    effect = PROJECT[d][:,SIZE+I]@delta
    # Expand the observed path into linear transport from the post-4
    # state, the issued jump and the sum of step prediction residuals.
    j = float(raw['j'])
    z = state(raw[name+'_4_pre'][0],raw[name+'_4_slow'][0],j)
    base = PROJECT[4]@z
    residual = np.zeros_like(z)
    for t in range(4,12):
        part = f'{name}_{min(t,8)}'
        i = max(t-8,0)
        before = state(raw[part+'_pre'][i],raw[part+'_slow'][i],j)
        after = state(raw[part+'_post'][i],raw[part+'_slow'][i+1],j)
        residual = STEP@residual+(after-STEP@before)
    actual = window(raw,r,k,f'f{d}')[0]-X
    np.testing.assert_allclose(base+effect+residual[WALL],actual,atol=1e-14,rtol=0)
    return base,effect,residual[WALL],actual


def compare(treatment,late,sign):
    np.testing.assert_array_equal(treatment[0],late[0])
    linear,other,observed = [sign*float(np.mean(late[i]-treatment[i])) for i in (1,2,3)]
    assert abs(linear+other-observed)<1e-14
    new,old = abs(treatment[3]).max(),abs(late[3]).max()
    return dict(linear=linear,residual=other,observed=observed,
                improved=new<old,worse=new>old,
                saved=new<TOL<=old,lost=old<TOL<=new)


def derive():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    records = dict(f5=[],f6=[],f7=[],triggered=[])
    for path in sorted(OUT.glob('world-*.npz')):
        with np.load(path,allow_pickle=False) as f:
            raw = dict(f)
        for r,k in FORKS:
            chosen = int(raw[f'{r}_{k}_adaptive'])
            e = {d:effects(raw,r,k,d) for d in TIMES}
            for d in TIMES[:-1]:
                row = compare(e[d],e[8],1 if k=='plus' else -1)
                records[f'f{d}'].append(row)
                if d==chosen:
                    records['triggered'].append(row)
    result = {}
    for key,rows in records.items():
        counts = {q:int(sum(r[q] for r in rows)) for q in ('improved','worse','saved','lost')}
        stats = {}
        if rows:
            for field in ('linear','residual','observed'):
                v = np.array([r[field] for r in rows])
                stats[field] = dict(mean=float(v.mean()),rms=float(np.sqrt(np.mean(v**2))),
                                    positive=int((v>0).sum()))
        result[key] = dict(n=len(rows),**counts,**stats)
    return result


if __name__=='__main__':
    blob = encode(derive())
    path = HERE/'receipts/response-003w.json'
    if sys.argv[1:]==['create']:
        with path.open('xb') as f:
            f.write(blob)
    assert path.read_bytes()==blob
    print('Rebuilt forecast response and step residuals through the first check on 512 branches.')
