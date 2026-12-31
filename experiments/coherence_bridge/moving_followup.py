"""CB-003Q. Descriptive error accounting and a viewer, separate from the locked verdict."""
import json
from pathlib import Path
import sys

import numpy as np

from exchange_followup import compute as fixed_detail
from moving_score import (ARMS, ENDPOINTS, MODES, ORIGINS, REPEATS, WALL,
                          calibration, predict)
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003q'
FIG = HERE/'moving-003q.html'
SUPPLEMENT = HERE/'receipts/followup-003q.json'


def partition(error, correction):
    """Before minus after, with equal mass for each wall."""
    def terms(e,c):
        overlap = float(np.mean(e*c))
        cost = float(np.mean(c**2))
        gain = float(np.mean(e**2)-np.mean((e-c)**2))
        np.testing.assert_allclose(gain,2*overlap-cost,atol=1e-17,rtol=0)
        return dict(overlap=overlap,cost=cost,gain=gain)
    joint = terms(error,correction)
    shared = terms(error.mean(axis=-1),correction.mean(axis=-1))
    difference = terms(np.diff(error,axis=-1)/2,np.diff(correction,axis=-1)/2)
    for k,v in joint.items():
        np.testing.assert_allclose(v,shared[k]+difference[k],atol=1e-17,rtol=0)
    return dict(both=joint,shared=shared,difference=difference)


def panel(out,mode,registered):
    cal = calibration()
    data = []
    for b in range(4):
        for i in range(8):
            with np.load(out/f'world-{b}-{i}.npz',allow_pickle=False) as f:
                def read(key):
                    return np.array([[f[f'{mode}_{r}_{a}_{key}'] for a in ARMS] for r in REPEATS])
                start = read('pre')[:,:,ORIGINS]
                slow = read('slow')[:,:,ORIGINS][...,WALL] if mode=='elastic' else None
                targets,guesses = predict(start,slow,float(f['j']),cal)
                truth = read('post')[:,:,ENDPOINTS-1][...,WALL]
                data.append(np.stack([truth,targets['own'],np.broadcast_to(targets['constant'],truth.shape),
                                      guesses['own'],guesses['constant'],guesses['persist']]))
    truth,own,const,moving,baseline,initial = np.stack(data,axis=1)
    relation = partition((truth-const)[:,:,1],(own-const)[:,:,1])
    forecast = partition(truth-baseline,moving-baseline)
    for k,d in [('relation',relation),('forecast',forecast)]:
        loss = registered[k]
        np.testing.assert_allclose(d['both']['gain'],loss['constant']-loss['own'],atol=1e-17,rtol=0)
    # The unpushed target can point toward the earlier position without
    # explaining the next movement. Split their contributions exactly.
    shift = (own-const)[:,:,1]
    earlier = float(np.mean((initial-const)[:,:,1]*shift))
    onward = float(np.mean((truth-initial)[:,:,1]*shift))
    np.testing.assert_allclose(earlier+onward,relation['both']['overlap'],atol=1e-17,rtol=0)
    transitions = {}
    for score in ('mean','walls'):
        a,b = np.array([[s['held'][ref][score] for s in registered['starts']]
                        for ref in ('fixed','own')],dtype=bool)
        transitions[score] = dict(both=int((a&b).sum()),fixed_only=int((a&~b).sum()),
                                  moving_only=int((b&~a).sum()),neither=int((~a&~b).sum()))
    parts = dict(forecast=forecast,relation=relation,prior=earlier,onward=onward,
                 transitions=transitions)
    # Integer millionths of coupling relative to the original mark, display only.
    traces = np.rint((np.stack([truth,own,moving,baseline],axis=-1)-cal['anchor'][0])*1e6)
    return parts,traces.astype(int).tolist()


def artifacts(out):
    summary = json.loads((out/'summary.json').read_bytes())
    assert summary['result']['eligible']
    fixed = fixed_detail(out)['modes']
    extra,view = {},{}
    history = json.loads((HERE/'receipts/history-003q.json').read_bytes())
    for mode,p in summary['tracking']['modes'].items():
        parts,traces = panel(out,mode,p)
        assert fixed[mode]['edges']['both_repeats']==p['held']['fixed']['walls']
        assert fixed[mode]['events']['held']==p['held']['fixed']['mean']
        parts.update({k:fixed[mode][k] for k in ('work','events','edges')})
        extra[mode] = parts
        view[mode] = dict(forecast=p['forecast'],relation=p['relation'],held=p['held'],traces=traces,
                          history={k:history[mode][k] for k in ('all','unpushed')})
    html = (HERE/'moving_view.html.in').read_text().replace('/*INSERT_DATA*/null',
            json.dumps(view,allow_nan=False,separators=(',',':')))
    return encode(extra),html.encode()


if __name__=='__main__':
    raw,html = artifacts(OUT)
    if sys.argv[1:]==['create']:
        for path,data in [(SUPPLEMENT,raw),(FIG,html)]:
            with path.open('xb') as f:
                f.write(data)
    assert raw==SUPPLEMENT.read_bytes() and html==FIG.read_bytes()
    print('Rebuilt error decomposition, fixed recovery, support accounting and viewer.')
