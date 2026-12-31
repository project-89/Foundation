"""CB-003Q. Fixed-profile reference only, from P's independent warmup chains."""
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np

from filter_paths import A, DEG, N, R, WALL, warmup, weights
from matched_balance import anchors
from thickness import mirror
from thickness_study import encode

HERE = Path(__file__).resolve().parent
DATA = HERE/'inputs/response-003q.json'
SOURCE = HERE/'receipts/cb-003p'
DIGEST = 'd90303393f7477ace2512a496c56b358c896f9e76b4fb52d092b581572a56906'
INSIDE = np.delete(np.arange(len(A)), WALL)


def tangent(p, k):
    # Action derivative in column j is volume * weight[j] * alignment[j].
    # Equal mass to the reflected copy imposes symmetry, adding no samples.
    y = p @ A.T
    y = np.vstack((y,y[:,mirror(N)]))
    avg = y.mean(axis=0)
    response = 64*np.cov(y.T,ddof=0)*weights(N)
    cost = 2*k/(DEG*R(k))
    slope = (2/DEG-cost*R(k,1))/R(k)
    wall = np.ix_(WALL,WALL)
    D = (np.diag(slope)-response)[wall]
    B = response[np.ix_(WALL,INSIDE)]
    vals = np.linalg.eigvalsh(D)
    assert avg.min()>0 and vals[0]>0 and np.allclose(D,D.T,rtol=0,atol=1e-13)
    return dict(D=D.tolist(), B=B.tolist(), residual=(avg-cost)[WALL].tolist(),
                eigenvalues=vals.tolist(), samples=len(p))


def extract():
    manifest = (SOURCE/'SHA256SUMS').read_bytes()
    assert sha256(manifest).hexdigest()==DIGEST
    checks = {name:digest for digest,name in (line.split() for line in manifest.decode().splitlines())}
    k = anchors()[1]
    probes, keys, hashes = [], [], []
    for b in range(4):
        for i in range(8):
            path = SOURCE/f'world-{b}-{i}.npz'
            assert sha256(path.read_bytes()).hexdigest()==checks[path.name]
            with np.load(path,allow_pickle=False) as f:
                np.testing.assert_array_equal(f['warm_K'],k)
                n,l,t,batch,idx,key = f['case']
                assert (n,l,t,batch,idx)==(11,2,16,b,i)
                keys.extend([int(key),*f['release_seeds'].ravel().tolist()])
                hashes.append(f['launch_sha256'][0].tobytes().hex())
                p = f['warm_plaq']
                assert p.shape==(warmup(i),len(A)) and np.isfinite(p).all()
                probes.append(p[64:])
    assert len(set(keys))==224 and len(set(hashes))==32
    # Symmetry and hot/cold separation are calibration diagnostics only.
    return dict(source='cb-003p',manifest_sha256=DIGEST,discard=64,
                keys=keys,launch_hashes=hashes,interior=INSIDE.tolist(),
                anchor=k.tolist(),mobility=float(R(k[0])),
                pooled=tangent(np.vstack(probes),k),
                cold=tangent(np.vstack(probes[::2]),k),
                hot=tangent(np.vstack(probes[1::2]),k))


if __name__=='__main__':
    raw = encode(extract())
    if sys.argv[1:]==['create']:
        with DATA.open('xb') as handle:
            handle.write(raw)
    assert DATA.read_bytes()==raw
    print('Rebuilt fixed-profile response from P warmups.',sha256(raw).hexdigest())
