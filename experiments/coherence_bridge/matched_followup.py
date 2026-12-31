"""Post-lock CB-003I accounting for changes in the signed gap.

Use recorded links' loop summaries at EACH update. This is a symmetric
product identity, not a counterfactual intervention on either channel.
"""
import json
from pathlib import Path
import sys

import numpy as np

from matched_paths import A, ARMS, BLOCK, DEG, PUSH, STEP, WALL, R
from matched_study import read, encode
from matched_verdict import CHECKPOINTS, describe

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003i'
FIGURE = HERE/'matched-003i.html'


def split(row, n):
    """Return cumulative contributions after each intact update of one triplet."""
    def arm(key):
        x = row[key+'_pre'][:n, WALL]
        p = row[key+'_plaq'][:n*BLOCK].reshape(n,BLOCK,A.shape[1]).mean(axis=1)
        a = (np.maximum(p,0.) @ A.T)[:,WALL]
        return x, a
    p, ap = arm('plus')
    m, am = arm('minus')
    j = float(row['j'])
    dt = STEP/32
    d = DEG[WALL]
    same, change = np.zeros_like(p),np.zeros_like(m)
    for _ in range(32):
        rp, rm = R(p), R(m)
        same += dt*((rp-rm)*((ap+am)/2+j)-2*(p-m)/d)
        change += dt*(rp+rm)*(ap-am)/2
        p = p+dt*(rp*(ap+j)-2*p/d)
        m = m+dt*(rm*(am+j)-2*m/d)
        assert np.all(p > 0) and np.all(m > 0)  # no substep clipping
    np.testing.assert_allclose(p,row['plus_post'][:n,WALL],atol=1e-13,rtol=0)
    np.testing.assert_allclose(m,row['minus_post'][:n,WALL],atol=1e-13,rtol=0)
    terms = np.stack([np.r_[0.,v.mean(axis=1).cumsum()/(2*PUSH)] for v in (same,change)])
    actual = np.r_[1.,(p-m).mean(axis=1)/(2*PUSH)]
    error = abs(1.+terms.sum(axis=0)-actual)
    assert error.max() < 1e-10
    return terms,float(error.max())


def account(out, side, group):
    histories = group['triplets']
    last = min(len(a['wall_mean']) for t in histories for a in t['arms'])-1
    arms = np.array([[a['wall_mean'][:last+1] for a in t['arms']] for t in histories])
    results = [split(read(out/f'triplet-{side}-{t["rep"]}.npz'),last) for t in histories]
    terms = np.stack([v[0] for v in results])
    means = arms.mean(axis=0)
    report, view = {}, []
    for step in CHECKPOINTS:
        raw = group['checkpoints'][str(step)]
        assert raw['complete'] == (step <= last)
        if step > last:
            continue
        m,c,p = arms[:,:,step].T
        gain = (p-m)/(2*PUSH)
        # Same stratified estimand as the primary test, with paired samples.
        np.testing.assert_allclose(describe(gain)['band'],raw['gain']['band'],atol=1e-12,rtol=0)
        np.testing.assert_allclose(means[:,step],raw['means'],atol=1e-13,rtol=0)
        ratio = raw['gain']['scale']/raw['independent_scale'] if step and raw['independent_scale'] else None
        # Individual hits are supplementary. The locked rule applies to group means.
        near = np.abs(arms[:,:,step]-group['x']) < PUSH-1e-12
        both = int((near[:,0] & near[:,2]).sum())
        distances = np.abs(arms[:,:,step]-group['x'])
        push_sq = (distances[:,0]**2 + distances[:,2]**2)/2
        center_sq = distances[:,1]**2
        units = dict(closer_gap=int((np.abs(gain) < 1-1e-12).sum()),
                     both_inside=both, all_inside=int(near.all(axis=1).sum()),
                     reversed=int((gain < 0).sum()),
                     median_farthest=float(np.median(distances[:,[0,2]].max(axis=1))),
                     rms_pushed=float(np.sqrt(push_sq.mean())),
                     rms_unpushed=float(np.sqrt(center_sq.mean())),
                     excess_in_kick_squares=describe((push_sq-center_sq)/PUSH**2),
                     mean_absolute_gain=float(np.abs(gain).mean()),
                     signed_by_start=[float(gain[i::2].mean()) for i in (0,1)])
        report[str(step)] = dict(common=describe(terms[:,0,step]),
                                 differential=describe(terms[:,1,step]),
                                 paired_scale_ratio=ratio,
                                 individual=units,
                                 center=raw['drift'], midpoint_bias=raw['midpoint_bias'],
                                 farthest_mean=raw['distance'])
        view.append(dict(t=step,g=raw['gain']['mean'],range=raw['gain']['band'],
                         m=raw['means'],drift=raw['drift']['mean'],
                         terms=terms[:,:,step].mean(axis=0).tolist(),
                         samples=arms[:,:,step].round(7).tolist(), inside=both))
    summary = dict(last_complete=last,max_gap_error=max(v[1] for v in results),steps=report)
    return summary, dict(x=group['x'], steps=view, last=last,
                         losses=[len(group['losses'][name]) for name in ARMS])


def compute(out):
    data = json.loads((out/'summary.json').read_bytes())
    logs, panels = [],[]
    for s,group in enumerate(data['sides']):
        record, panel = account(out,s,group)
        logs.append(record)
        test = data['tests'][s]
        panel['validation'] = [dict(x=r['x'], j=r['j'], interval=r['j_range'])
                               for r in test.get('rows',[])]
        panel['passed'] = test['passed']
        panels.append(panel)
    return logs, dict(sides=panels,load=data['calibration']['load'],push=PUSH)


if __name__ == '__main__':
    analysis, figure = compute(OUT)
    if len(sys.argv) == 1:
        sys.stdout.buffer.write(encode(analysis))
    else:
        marker = 'const dataset='
        head, rest = FIGURE.read_text().split(marker,1)
        old, tail = rest.split(';',1)
        expected = json.dumps(figure,allow_nan=False,separators=(',',':'))
        if sys.argv[1] == 'write':
            FIGURE.write_text(head+marker+expected+';'+tail)
        elif sys.argv[1] == 'verify':
            assert old == expected
            print('Displayed samples, fitted intervals and paired gap components reproduced.')
        else:
            raise SystemExit('Use write, verify or no argument.')
