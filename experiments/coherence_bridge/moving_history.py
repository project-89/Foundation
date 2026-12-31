"""CB-003Q after inspecting results. Wall memory as a rival explanation.

Offline linear projection only. Neither forecasts nor fit coefficients enter
the living lattice. P supplies all coefficients, Q supplies the score.
"""
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np

from moving_score import (ARMS, ENDPOINTS, HORIZON, INSIDE, MODES, ORIGINS, REPEATS,
                          WALL, calibration, displacement)
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OLD = 'd90303393f7477ace2512a496c56b358c896f9e76b4fb52d092b581572a56906'
NEW = 'c6697f864f7b9d8844cb2a6e142f102ab0acfb45343fd19aa7dfe2d17d65a65c'


def channels(v):
    # repeat A minus B cancels the common kick, fixed reference and load.
    left,right = np.moveaxis(v[0]-v[1],-1,0)
    return np.stack([(left+right)/2,(left-right)/2],axis=-1)


def data(folder,digest,mode):
    manifest = (folder/'SHA256SUMS').read_bytes()
    assert sha256(manifest).hexdigest()==digest
    checks = {name:h for h,name in (line.split() for line in manifest.decode().splitlines())}
    cal = calibration()
    features, outcomes, keys = [], [], []
    for b in range(4):
        for i in range(8):
            file = folder/f'world-{b}-{i}.npz'
            assert sha256(file.read_bytes()).hexdigest()==checks[file.name]
            with np.load(file,allow_pickle=False) as raw:
                def read(name):
                    return np.array([[raw[f'{mode}_{r}_{a}_{name}'] for a in ARMS] for r in REPEATS])
                keys.extend([int(raw['case'][-1]),*raw['release_seeds'].ravel().tolist()])
                before = read('pre')
                profile = before[:,:,ORIGINS]
                now = profile[...,WALL]
                history = [channels(now),channels(before[:,:,ORIGINS-HORIZON][...,WALL])]
                if mode=='elastic':
                    history.append(channels(read('slow')[:,:,ORIGINS][...,WALL]-now))
                _,shift = displacement(profile[...,INSIDE],float(raw['j']),cal['pooled'],
                                       np.array(cal['anchor']))
                features.append(np.stack([*history,channels(shift)],axis=-1))
                outcomes.append(channels(read('post')[:,:,ENDPOINTS-1][...,WALL]-now))
    assert len(keys)==len(set(keys))==224
    return np.stack(features),np.stack(outcomes),set(keys)


def compare(mode):
    a,b,old = data(HERE/'receipts/cb-003p',OLD,mode)
    x,y,new = data(HERE/'receipts/cb-003q',NEW,mode)
    assert old.isdisjoint(new) and b.shape==y.shape==(32,3,9,2)
    errors,fit = {},{}
    for name,keep in [('wall',slice(None,-1)),('with_interior',slice(None))]:
        errors[name] = np.empty_like(y)
        fit[name] = {}
        for c,channel in enumerate(('shared','difference')):
            predictors = a[...,c,keep]
            design = predictors.reshape(-1,predictors.shape[-1])
            coef,_,rank,_ = np.linalg.lstsq(design,b[...,c].ravel(),rcond=None)
            assert rank==len(coef) and np.isfinite(coef).all()
            fit[name][channel] = coef.tolist()
            errors[name][...,c] = y[...,c]-x[...,c,keep]@coef
    result = dict(fit=fit)
    for subset,arms in [('all',slice(None)),('unpushed',slice(1,2))]:
        panels = {}
        for label,ids in [('both',slice(None)),('shared',slice(0,1)),('difference',slice(1,2))]:
            # Sum shared and difference variances to recover average wall error.
            base,aug = [np.mean(np.sum(error[:,arms,:,ids]**2,axis=-1),axis=(1,2))
                        for error in errors.values()]
            panels[label] = dict(wall_mse=float(base.mean()),augmented_mse=float(aug.mean()),
                                 fraction_saved=float(1-aug.mean()/base.mean()),
                                 starts_better=int((aug<base).sum()))
        result[subset] = panels
    return result


if __name__=='__main__':
    raw = encode({mode:compare(mode) for mode in MODES})
    dst = HERE/'receipts/history-003q.json'
    if sys.argv[1:]==['create']:
        with dst.open('xb') as f:
            f.write(raw)
    assert dst.read_bytes()==raw
    print('Rebuilt the exploratory P-to-Q repeat-difference comparison.')
