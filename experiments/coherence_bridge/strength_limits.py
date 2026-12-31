"""Exploratory hindsight over complete, already simulated trajectories only."""
import sys
import numpy as np

from strength_followup import ARMS, FORKS, HERE, OUT, TOL, X, encode, manifest, window


def bound(x):
    err = abs(x-X)
    passes = (err<TOL).all(axis=(3,4))
    # Preparation × arm × release/sign. Never switch arms within a path.
    shared = passes.all(axis=2).any(axis=1)
    separate = passes.any(axis=1).all(axis=1)
    assert np.all(~shared|separate)
    impossible = ~passes.any(axis=1)
    return dict(one_per_preparation=int(shared.sum()),one_per_path=int(separate.sum()),
                no_saved_success=int(impossible.sum()),
                no_success_by_batch=impossible.reshape(4,8,4).sum(axis=(1,2)).tolist(),
                no_success_by_sign=impossible.reshape(32,2,2).sum(axis=(0,1)).tolist(),
                first_check_uncovered=int(((err[:,:,:,0]>=TOL).any(axis=3).all(axis=1)).sum()))


def derive():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    paths = []
    for path in sorted(OUT.glob('world-*.npz')):
        with np.load(path,allow_pickle=False) as f:
            paths.append([[window(f,r,k,a) for r,k in FORKS] for a in ARMS])
    ys = np.array(paths)
    assert ys.shape==(32,6,4,9,2)
    results = {}
    for name,arms in [('own',('single','equal','early','adaptive')),('all',ARMS)]:
        x = ys[:,[ARMS.index(a) for a in arms]]
        results[name] = dict(arms=arms,walls=bound(x),center=bound(x.mean(axis=-1,keepdims=True)))
    return results


if __name__=='__main__':
    blob = encode(derive())
    path = HERE/'receipts/limits-003v.json'
    if sys.argv[1:]==['create']:
        with path.open('xb') as f:
            f.write(blob)
    assert path.read_bytes()==blob
    print('Checked hindsight over whole observed paths, separately for both criteria.')
