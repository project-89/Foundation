"""CB-003U. Build an affine forecast and two spatial modes from P preparation only."""
from hashlib import sha256
import sys
import json
from pathlib import Path

import numpy as np

from average_paths import A, DEG, N, R, SIZE, WALL, weights
from filter_ledger import DT
from interior_design import HIGH, I, reference
from moving_calibration import DIGEST, SOURCE
from moving_score import calibration
from thickness import mirror
from thickness_study import encode

DATA = Path(__file__).resolve().parent/'inputs/observer-003u.json'


def extract():
    manifest = (SOURCE/'SHA256SUMS').read_bytes()
    assert sha256(manifest).hexdigest()==DIGEST
    hashes = {f:h for h,f in [line.split() for line in manifest.decode().splitlines()]}
    obs = []
    anchor = np.array(calibration()['anchor'])
    for b in range(4):
        for i in range(8):
            file = SOURCE/f'world-{b}-{i}.npz'
            assert sha256(file.read_bytes()).hexdigest()==hashes[file.name]
            with np.load(file,allow_pickle=False) as w:
                np.testing.assert_array_equal(anchor,w['warm_K'])
                obs.append(w['warm_plaq'][64:])
    y = np.vstack(obs)@A.T
    y = np.vstack([y,y[:,mirror(N)]])
    c = 64*np.cov(y.T,ddof=0)*weights(N)
    mob = R(anchor)
    bare = (2/DEG)*(1-anchor*R(anchor,1)/mob)
    # Basis response of [K-anchor, S-anchor, constant, load]. Use R's
    # linearization and keep the P residual at the anchor as affine input.
    eye = np.eye(2*SIZE+2)
    x,slow = eye[:SIZE],eye[SIZE:2*SIZE]
    drive = mob[:,None]*(c@x)
    drive[:,-2] = mob*y.mean(axis=0)-2*anchor/DEG
    drive[WALL,-1] = mob[WALL]
    for _ in range(32):
        lag = x-slow
        x,slow = x+DT*(drive-bare[:,None]*x-lag),slow+DT*lag
    step = np.vstack((x,slow,eye[-2:]))
    response = np.array([np.linalg.matrix_power(step,d)[np.ix_(WALL,SIZE+I)]@HIGH
                         for d in range(1,17)])
    np.testing.assert_allclose(response.mean(axis=1),reference()[:,0],atol=1e-14,rtol=0)
    q = calibration()['pooled']
    gain = np.linalg.solve(q['D'],q['B'])[:,:9]
    skew = (gain[0]-gain[1])
    skew = skew-skew[::-1]
    skew /= np.linalg.norm(skew)
    theta = 2*np.pi*np.arange(64)/64
    directions = np.cos(theta[:,None])*HIGH+np.sin(theta[:,None])*skew
    directions[[0,16,32,48]] = [HIGH,skew,-HIGH,-skew]
    np.testing.assert_allclose(np.linalg.norm(directions,axis=1),1,atol=1e-14,rtol=0)
    assert abs(HIGH@skew)<1e-14
    return dict(anchor=anchor.tolist(),step=step.tolist(),directions=directions.tolist(),
                source_manifest=DIGEST,discard=64,samples=len(y)//2)


def read():
    data = json.loads(DATA.read_bytes())
    assert data['source_manifest']==DIGEST
    return tuple(np.array(data[k]) for k in ('anchor','step','directions'))


if __name__=='__main__':
    blob = encode(extract())
    if sys.argv[1:]==['create']:
        with DATA.open('xb') as handle:
            handle.write(blob)
    assert DATA.read_bytes()==blob
    print('Rebuilt P affine model, R response and interior directions.',sha256(blob).hexdigest())
