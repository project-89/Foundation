"""CB-003K. Reuse only the verified CB-003J starting states and loads."""
from hashlib import sha256
import json
from pathlib import Path

import numpy as np

from interacting_clr import R
from load_paths import A, DEG, WALL
from matched_balance import anchors
from reliable_paths import PUSH, seeds, warmup
from thickness_study import encode

HERE = Path(__file__).resolve().parent
SOURCE = 'receipts/cb-003j'
DATA = 'inputs/starts-003k.json'
DIGEST = '6c3565875a1c9610b4e47e1ce04367f13ef943f71f60e9914aba6db5eadb307f'


def drive(x, alignment, j):
    """Exact instantaneous midpoint rate at the common microscopic start."""
    return float((R(x+PUSH)+R(x-PUSH))/2*(alignment+j) - 2*x/DEG[0])


def extract():
    directory = HERE/SOURCE
    blob = (directory/'summary.json').read_bytes()
    assert sha256(blob).hexdigest()==DIGEST
    s = json.loads(blob)
    assert s['result']['support'] and all(c['passed'] for c in s['controls'])
    starts = []
    x = float(anchors()[1][0])
    for w in s['worlds']:
        b,i = w['batch'],w['rep']
        j = s['calibration'][b]['j']
        with np.load(directory/f'world-{b}-{i}.npz',allow_pickle=False) as d:
            assert d['launch_sha256'][0].tobytes().hex()==w['launch_sha256']
            assert d['j']==j and len(d['warm_plaq'])==warmup(i)
            assert w['warm_seed']==seeds(b,i)[0]
            np.testing.assert_array_equal(d['warm_K'],anchors()[1])
            a = float((A @ np.maximum(d['warm_plaq'][-1],0.))[WALL].mean())
        starts.append(dict(batch=b,rep=i,j=j,launch_sha256=w['launch_sha256'],
                           alignment=a,drive=drive(x,a,j)))
    assert [(w['batch'],w['rep']) for w in starts]==[(b,i) for b in range(4) for i in range(8)]
    return dict(source=SOURCE,summary_sha256=DIGEST,x=x,starts=starts)


if __name__=='__main__':
    assert encode(extract())==(HERE/DATA).read_bytes()
    print('Reproduced all launch hashes, measured alignments, applied loads and initial rates.')
