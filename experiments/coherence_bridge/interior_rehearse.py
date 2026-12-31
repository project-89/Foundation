"""Rehearse the R scorer and ledger with Q's recorded gauge measurements.

These are replayed AFTER changing S, so they are deliberately unresponsive
to the write. No new random samples. The wall contrast must remain zero.
"""
from itertools import product
from pathlib import Path

import numpy as np

from average_paths import _elastic
from interior_design import write
from interior_ledger import ledger
from interior_paths import KICKS, REPEATS, TREATMENTS, stem
from interior_score import evaluate, world_score

HERE = Path(__file__).resolve().parent


def archived(q):
    row = {key:q[key] for key in ('case','j')}
    for r,kick in product(REPEATS,KICKS):
        p = f'elastic_{r}_{kick}_'
        for key in ('pre','beta','plaq','post','proposal','slow'):
            stop = dict(slow=17,plaq=256).get(key,16)
            row[stem(r,kick,'prefix')+'_'+key] = q[p+key][:stop]
        for a in TREATMENTS:
            name = stem(r,kick,a)+'_'
            k = q[p+'pre'][16]
            slow = [write(k,q[p+'slow'][16],a)]
            pre,post = [],[]
            samples = q[p+'plaq'][256:]
            for block in samples.reshape(16,16,21):
                pre.append(k)
                _,k,s = _elastic(k,slow[-1],block.mean(axis=0),float(q['j']))
                post.append(k)
                slow.append(s)
            from thickness import beta
            rows = dict(pre=pre,beta=[beta(k) for k in pre],post=post,proposal=post,
                        plaq=samples,slow=slow)
            row.update({name+key:np.array(v) for key,v in rows.items()})
            if a=='sham':
                np.testing.assert_array_equal(post,q[p+'post'][16:])
    return row


if __name__=='__main__':
    records,starts = [],[]
    for b,i in product(range(4),range(8)):
        with np.load(HERE/f'receipts/cb-003q/world-{b}-{i}.npz',allow_pickle=False) as f:
            raw = archived(dict(f))
        records.append(ledger(raw))
        starts.append(world_score(raw))
    result = evaluate(starts)
    assert not result['passed'] and all(t['ties']==32 for t in result['tests'].values())
    assert all(p['mean']==24 and p['walls']==14 for p in result['policies'].values())
    print('No-response archive control reproduced Q fixed scores. All six contrasts tied.')
    for f in ('residual','jump_error','state_error','source_error'):
        print(f,max(r[f] for r in records))
        assert max(r[f] for r in records)<1e-11
