"""CB-003O. Extract preparation data only from the verified CB-003N archive."""
from hashlib import sha256
import json
from pathlib import Path

import numpy as np

import corridor_paths as previous
from matched_balance import anchors
from repeat_design import DATA as SMALL
from thickness_study import encode

HERE = Path(__file__).resolve().parent
SOURCE = 'receipts/cb-003n'
DIGEST = 'e0eb5d4c9eb8cfb183bb95698331696513b9422ea45f0ea8702cd0dd7ab11c1a'
DATA = 'inputs/starts-003o.json'
INDEX = [(t,b,i) for t in previous.PERIODS for b in range(4) for i in range(8)]


def extract():
    raw = (HERE/SOURCE/'summary.json').read_bytes()
    assert sha256(raw).hexdigest()==DIGEST
    prior = json.loads(raw)
    assert all(prior['checks'].values())
    original = json.loads((HERE/SMALL).read_bytes())['starts']
    k = anchors()[1]
    starts = []
    for (t,b,i),w in zip(INDEX,prior['worlds'],strict=True):
        assert (t,b,i)==(w['period'],w['batch'],w['rep'])
        key = previous.seeds(t,b,i)[0]
        old = original[8*b+i]
        assert (old['batch'],old['rep'])==(b,i)
        with np.load(HERE/SOURCE/f'world-{t}-{b}-{i}.npz',allow_pickle=False) as f:
            np.testing.assert_array_equal(f['case'],[previous.N,previous.L,t,b,i,key])
            np.testing.assert_array_equal(f['warm_K'],k)
            assert len(f['warm_plaq'])==w['warmup']==previous.warmup(i)
            digest = f['launch_sha256'][0].tobytes().hex()
            assert digest==w['launch_sha256'] and (t!=8 or digest==old['launch_sha256'])
            assert w['warm_seed']==key and f['j']==old['j']
            assert (f['launch_plaq']==f['warm_plaq'][-1]).all()
        starts.append(dict(period=t,batch=b,rep=i,j=old['j'],warm_seed=key,
                           launch_sha256=digest,alignment=w['alignment']))
    return dict(source=SOURCE,summary_sha256=DIGEST,x=float(k[0]),starts=starts)


if __name__=='__main__':
    assert encode(extract())==(HERE/DATA).read_bytes()
    print('All 64 preparations and loads reproduced from the prior archive.')
