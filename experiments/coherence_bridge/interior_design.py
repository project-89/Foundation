"""CB-003R. Select two interior storage patterns before any new release."""
from hashlib import sha256
from pathlib import Path
import json
import sys

import numpy as np

from average_paths import A, DEG, N, R, WALL, weights
from filter_ledger import DT
from moving_calibration import DIGEST, SOURCE
from moving_score import calibration
from thickness import mirror
from thickness_study import encode

HERE = Path(__file__).resolve().parent
DATA = HERE/'inputs/response-003r.json'
I = np.arange(1,N-1)
TREATMENTS = ('sham','up','down','weak_up','weak_down')
H = .04


def patterns():
    ref = calibration()['pooled']
    gain = np.linalg.solve(ref['D'],ref['B']).mean(axis=0)[:9]
    even = (gain+gain[::-1])/2
    u = even/np.linalg.norm(even)
    alt = (-1.)**np.arange(9)
    weak = alt-u*(u@alt)
    v = weak/np.linalg.norm(weak)
    np.testing.assert_allclose(np.vstack((u,v))@np.stack((u,v),axis=1),np.eye(2),atol=1e-14,rtol=0)
    assert np.all(u>0) and abs(gain@v)<1e-14
    return u,v


HIGH, LOW = patterns()


def write(k,s,arm):
    """Reset only the nine horizontal interior lags, adding H²/2 in every active arm."""
    assert arm in TREATMENTS
    new = s.copy()
    if arm!='sham':
        direction = LOW if arm.startswith('weak') else HIGH
        lag = s[I]-k[I]
        radius = np.sqrt(H**2+lag@lag)
        sign = 1 if arm.endswith('up') else -1
        new[I] = k[I]+sign*radius*direction
    return new


def extract():
    """Prior fixed-profile tangent. Each linear gauge response is held one block."""
    manifest = (SOURCE/'SHA256SUMS').read_bytes()
    assert sha256(manifest).hexdigest()==DIGEST
    hashes = {f:h for h,f in [line.split() for line in manifest.decode().splitlines()]}
    ref = calibration()
    k = np.array(ref['anchor'])
    loops = []
    for b in range(4):
        for i in range(8):
            file = SOURCE/f'world-{b}-{i}.npz'
            assert sha256(file.read_bytes()).hexdigest()==hashes[file.name]
            with np.load(file,allow_pickle=False) as w:
                np.testing.assert_array_equal(k,w['warm_K'])
                loops.append(w['warm_plaq'][64:])
    y = np.vstack(loops)@A.T
    y = np.vstack([y,y[:,mirror(N)]])
    C = 64*np.cov(y.T,ddof=0)*weights(N)
    np.testing.assert_allclose(C[np.ix_(WALL,ref['interior'])],ref['pooled']['B'],atol=1e-14,rtol=0)
    mobility = R(k)
    bare = (2/DEG)*(1-k*R(k,1)/mobility)
    x = np.zeros((len(k),2))
    slow = x.copy()
    slow[I] = np.column_stack((HIGH,LOW))
    response,live = [],[]
    for _ in range(16):
        source = mobility[:,None]*(C@x)
        for _ in range(32):
            lag = x-slow
            x,slow = x+DT*(source-bare[:,None]*x-lag),slow+DT*lag
        response.append(x[WALL].mean(axis=0).tolist())
        live.append(np.linalg.norm(x[I],axis=0).tolist())
    assert response[0]==[0.,0.] and response[7][0]>abs(response[7][1])
    return dict(source='cb-003p preparation',source_manifest=DIGEST,discard=64,
                u=HIGH.tolist(),v=LOW.tolist(),h=H,step=DT,
                wall_mean_per_unit=response,interior_norm_per_unit=live)


def reference():
    raw = DATA.read_bytes()
    result = json.loads(raw)
    assert result['source_manifest']==DIGEST and result['h']==H and result['step']==DT
    np.testing.assert_array_equal([HIGH,LOW],[result['u'],result['v']])
    return np.array(result['wall_mean_per_unit'])


if __name__=='__main__':
    blob = encode(extract())
    if sys.argv[1:]==['create']:
        with DATA.open('xb') as handle:
            handle.write(blob)
    assert DATA.read_bytes()==blob
    print('Independent warmup response and two stored patterns rebuilt.',sha256(blob).hexdigest())
