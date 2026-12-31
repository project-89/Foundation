"""CB-002. Confirm from a clean study revision, with receipts outside the checkout."""
from hashlib import sha256
import json
import math
from pathlib import Path
import sys
import numpy as np
import scipy

import clock_probes as probes
import proper_time as heat
import study

HERE = Path(__file__).resolve().parent
PREVIOUS = 'receipts/cb-001/raw.json'
BUNDLE = ('Clock.lean','Endpoint.lean','proper_time.py','clock_probes.py','clock_study.py',
          'diamond.py','realspace.py','study.py','cb-002.md',PREVIOUS)
GRIDS = (10,14)
SETTINGS = {'matched08':(.08,1/(heat.PV_COEFF*.08**2)),
            'matched16':(.16,1/(heat.PV_COEFF*.16**2)),
            'inverse_gap':(math.sqrt(2),.5),
            'period':(1/(math.sqrt(2)*math.pi),2*math.pi**2)}


def bundle_hash():
    return sha256(b''.join(f.encode()+b'\0'+(HERE/f).read_bytes()+b'\0'
                           for f in BUNDLE)).hexdigest()


def uniform(source,eps):
    item = next(r for r in source['rows'] if r['arm']=='homogeneous'
                and r['t']==32 and r['eps']==eps)
    return math.log(item['K'][0]/source['K5'])


def measure(source):
    rows = []
    for n in GRIDS:
        k,weights = heat.grid(n)
        for label,(m,s) in SETTINGS.items():
            print('cubature',n,label,flush=True)
            clocks = heat.CLOCKS if label.startswith('matched') else (.5,)
            for w in clocks:
                for scale in (0.,.02,.04):
                    for mapping,eps in [('mid',0.),('ends',0.),('mid',.002),('mid',.001)]:
                        u0 = uniform(source,eps) if eps else 0.
                        data = heat.response(k,weights,m*scale,s,w,mapping,u0=u0)
                        rows.append(dict(n=n,label=label,clock=w,scale=scale,q=m*scale,
                                         s0=s,mapping=mapping,eps=eps,**data))
    return rows


def controls(raw):
    cal = max(max(abs(r['dense']-r['bloch']),abs(r['dense']-r['coarse']))
              for r in raw['calibration'])
    source = study.drive_summary(raw['drive'])
    ticks = probes.clock_summary(raw['ticks'],raw['drive'])
    spatial = probes.spatial_summary(raw['spatial'],raw['drive'])
    phase_errors = []
    for r in spatial:
        a,b = r['tangent'],r['finite']
        phase_errors.extend([abs(a['uniform']), abs(a['quadrature']), abs(b['quadrature']),
                             abs(a['matched']+a['opposite']),abs(b['matched']+b['opposite']),
                             abs(a['matched']-r['prediction'])])
        if r['arm'] != 'coherent':
            phase_errors.extend([abs(a['matched']),abs(b['matched'])])
    gates = dict(dense=cal<1e-8,
                 clock=all(abs(t['optical']-.5)<.02 and abs(t['vertical'])<1e-8
                           and t['backreaction']<1e-6 for t in ticks),
                 source=source['max_linear_error']<.03 and source['max_null']<1e-11,
                 spatial=max(phase_errors)<1e-11 and all(
                     r['finite']['matched']>0 for r in spatial if r['arm']=='coherent'))
    return dict(gates=gates,max_calibration_error=cal,clock_estimates=ticks,
                max_spatial_error=max(phase_errors),spatial=spatial,source=source)


def slopes(row):
    return [row['D_phi'],row['D_psi']]+[v['intrinsic'] for v in row['TT']]


def spread(xs):
    return max(xs)-min(xs)


def extract(data,source,n,label,w,scale,mapping):
    m,s = SETTINGS[label]

    def sample(scale,eps=0.):
        return data[n,label,w,scale,'mid' if eps else mapping,eps]

    def curvature(eps=0.):
        flat,moved = sample(0.,eps)['A'],sample(scale,eps)['A']
        return {k:(moved[k]-flat[k])/(m*scale)**2 for k in flat}

    z = sample(0.)
    lam = z['vacuum']
    expected = [1.,-3.,9.,0.,0.,4*w-1.5,-3*(4*w-1.5)]
    ward = {k:(z['A'][k]/lam-v)/max(1.,abs(v)) for k,v in zip(heat.FIELDS,expected)}
    c = curvature()
    kap = sum(c[k] for k in heat.TT)/2
    result = dict(n=n,label=label,clock=w,mapping=mapping,scale=scale,kappa=kap,
                  kappa_ratio=kap*192*math.pi**2*s,ward=ward,curvatures=c)
    if not all(c[k]>0 for k in heat.TT):
        return dict(**result,invalid='nonpositive background shear')
    err = max(abs(c['phi_phi']/(4*kap)), abs(c['phi_psi']/(4*kap)-1),
              abs(c['psi_psi']/(4*kap)+1),abs(c['plus_plus']-c['cross_cross'])/kap)
    tensor = []
    for eps in study.EPS:
        u = uniform(source,eps)
        moved = curvature(eps)
        for k in heat.TT:
            if moved[k]<=0:
                return dict(**result,invalid='nonpositive perturbed shear')
            lab = math.log(moved[k]/c[k])/u
            tensor.append(dict(mode=k,eps=eps,lab=lab,intrinsic=lab-.5))
    return dict(**result,baseline_error=err,TT=tensor,
                D_phi=-(c['u_phi']-.5*c['phi_phi'])/(2*kap),
                D_psi=(c['u_psi']-.5*c['phi_psi'])/(4*kap))


def summarize(raw):
    checks = controls(raw)
    reference = study.summarize(json.loads((HERE/PREVIOUS).read_bytes()))
    assert all(reference['gates'].values())
    pv = {(r['M'],r['beta']/2,r['mapping'],r['scale']):r for r in reference['results']
          if r['p']==0 and r['n']==40}
    data = {(r['n'],r['label'],r['clock'],r['scale'],r['mapping'],r['eps']):r for r in raw['rows']}
    results = [extract(data,raw['drive'],n,label,w,scale,mapping)
               for n,label,w,scale,mapping,eps in data if eps==0 and scale!=0]
    decisions = []
    for label,(m,_) in SETTINGS.items():
        for w in heat.CLOCKS:
            group = [r for r in results if r['label']==label and r['clock']==w]
            if not group:
                continue
            diagnostic = dict(label=label,clock=w,
                              ward=max(abs(v) for r in group for v in r['ward'].values()),
                              kappa_error=max(abs(1-r['kappa_ratio']) for r in group))
            if any('invalid' in r for r in group):
                decisions.append(dict(**diagnostic,verdict='UNRESOLVED_SHEAR'))
                continue
            refine = max(spread(v) for mapping in heat.d.MAPS for v in zip(
                *(slopes(r) for r in group if r['mapping']==mapping)))
            baseline = max(r['baseline_error'] for r in group)
            null_error = max(abs(t['intrinsic']) for r in group for t in r['TT']) if w==.5 else None
            gates = dict(controls=all(checks['gates'].values()), ward=diagnostic['ward']<.15,
                         normalization=diagnostic['kappa_error']<.15, baseline=baseline<.15,
                         refinement=refine<.05, shear_null=null_error is None or null_error<.05)
            gaps = {mapping:max(spread(slopes(r)) for r in group if r['mapping']==mapping)
                    for mapping in heat.d.MAPS}
            comparison = None
            if label.startswith('matched'):
                comparison = {}
                for mapping in heat.d.MAPS:
                    fine = [r for r in group if r['n']==max(GRIDS) and r['mapping']==mapping]
                    old = [pv[m,w,mapping,r['scale']] for r in fine]
                    delta = max(abs(x-y) for r,o in zip(fine,old)
                                for x,y in zip(slopes(r),slopes(o)))
                    old_gap = max(spread(slopes(o)) for o in reference['results']
                                  if o['M']==m and o['p']==0 and o['beta']==2*w
                                  and o['mapping']==mapping)
                    comparison[mapping] = dict(max_delta=delta,pv_gap=old_gap)
            if not all(gates.values()):
                verdict = 'UNRESOLVED_CONTROLS_OR_GEOMETRY'
            elif max(gaps.values())>.10:
                verdict = 'INCONSISTENT_WITHIN_PROPER_TIME'
            elif comparison is None:
                verdict = 'COMPATIBLE_PROPER_TIME_ONLY'
            elif any(max(v.values())>.10 for v in comparison.values()):
                verdict = 'NOT_ROBUST_ACROSS_REGULATORS'
            else:
                verdict = 'COMPATIBLE_UNDER_ASSUMED_CLOCK'
            values = [v for r in group for v in slopes(r)]
            decisions.append(dict(**diagnostic,verdict=verdict,gates=gates,max_gap=gaps,
                comparison=comparison,max_refinement=refine,max_baseline=baseline,
                null_error=null_error,low=min(values),high=max(values)))
    return dict(controls=checks,decisions=decisions,results=results)


def run(lock,out):
    def clean():
        if study.git('rev-parse','HEAD')!=lock or study.git('status','--porcelain','--untracked-files=all'):
            raise RuntimeError('Need a clean checkout at the requested revision')
    clean()
    out.mkdir(parents=True,exist_ok=False)
    meta = dict(head=lock,pre_run_bundle_sha256=bundle_hash(),python=sys.version.split()[0],
                numpy=np.__version__,scipy=scipy.__version__)
    (out/'lock.json').write_bytes(study.encode(meta))
    source = study.drive()
    raw = dict(meta=meta,drive=source,ticks=probes.ticks(source['K5']),spatial=probes.spatial(source),
               calibration=heat.dense_checks(),rows=measure(source))
    (out/'raw.json').write_bytes(study.encode(raw))
    summary = summarize(json.loads((out/'raw.json').read_bytes()))
    (out/'summary.json').write_bytes(study.encode(summary))
    clean()
    (out/'SHA256SUMS').write_text(''.join(sha256((out/f).read_bytes()).hexdigest()+'  '+f+'\n'
                                for f in ('lock.json','raw.json','summary.json')))
    for r in summary['decisions']:
        print(r['label'],r['clock'],r['verdict'])


if __name__ == '__main__':
    mode,root = sys.argv[1],Path(sys.argv[2])
    if mode=='verify':
        raw = json.loads((root/'raw.json').read_bytes())
        assert raw['meta'] == json.loads((root/'lock.json').read_bytes())
        assert raw['meta']['pre_run_bundle_sha256']==bundle_hash()
        assert study.encode(summarize(raw)) == (root/'summary.json').read_bytes()
        print('Summary recomputed from both studies. Bundle matches.')
    else:
        run(mode,root)
