"""CB-001. Run only from the locked, clean study commit. Write outside it."""
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
import sys

import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import i0e, i1e

import diamond as d
import realspace

HERE = Path(__file__).resolve().parent
GRIDS = (24, 40)
MASSES = (.08, .16)
EPS = (.002, .001)
TIMES = (8., 32.)
BUNDLE = ('Response.lean', 'diamond.py', 'realspace.py', 'study.py', 'cb-001.md')


def git(*args):
    return subprocess.check_output(['git', '-C', HERE, *args], text=True).strip()


def bundle_hash():
    return sha256(b''.join(name.encode()+b'\0'+(HERE/name).read_bytes()+b'\0'
                           for name in BUNDLE)).hexdigest()


def calibration():
    rows = realspace.checks()
    for row in rows:
        k, w = d.finite_grid(row['L'])
        h = d.spectral(k, w, row['q'], [(1., row['M'])], row['p'], row['beta'],
                       row['map'], finite=True)
        row['bloch'] = h[row['field_a']+'_'+row['field_b']]
    return rows


def drive():
    def R(k):
        return i1e(k)/i0e(k)

    K = brentq(lambda k: R(k)-0.4*k, 1, 2, xtol=1e-14)
    gamma = .4 - (1-R(K)**2-R(K)/K)
    phase = 2*np.pi*(np.arange(64)+.5)/64
    # Exact antipodal null with the same multiset (half-cell sampling).
    half = np.cos(phase[:32])
    coherent = np.r_[half, half[::-1]]
    shuffled = half[np.random.default_rng(891).permutation(32)]
    rows = []
    for eps in EPS:
        profiles = {'coherent':1+coherent, 'scrambled':1+np.tile(shuffled, 2),
                    'uniform_shift':np.zeros(64), 'homogeneous':np.ones(64),
                    'frozen':1+coherent}
        for name, loss in profiles.items():
            c = 1-eps*loss
            assert np.all((0 <= c) & (c <= 1))
            eta = 0. if name == 'frozen' else 1.
            sol = solve_ivp(lambda t,k: eta*(c*R(k)-.4*k), (0,TIMES[-1]), np.full(64,K),
                            t_eval=TIMES, method='DOP853', rtol=2e-13, atol=1e-14, max_step=.5)
            assert sol.success and np.all(sol.y > 0)
            for t, ks in zip(TIMES, sol.y.T):
                rows.append(dict(arm=name, eps=eps, t=t, K=ks.tolist(),
                                 alignment=c.tolist()))
    return dict(K5=K, R5=R(K), gamma=gamma, phases=phase.tolist(), rows=rows)


def measure(source):
    rows = []
    for n in GRIDS:
        k,w = d.grid(n)
        for mass in MASSES:
            print(f"cubature n={n}, M={mass}", file=sys.stderr, flush=True)
            for p,beta in d.CASES:
                for scale in (0.,.02,.04):
                    q = mass*scale
                    for mapping in d.MAPS:
                        y = d.spectral(k,w,q,d.pv(mass),p,beta,mapping)
                        rows.append(dict(n=n,M=mass,p=p,beta=beta,scale=scale,
                                         mapping=mapping,eps=0.,H=y))
                    for eps in EPS:
                        sample = next(r for r in source['rows'] if r['arm']=='homogeneous'
                                      and r['eps']==eps and r['t']==TIMES[-1])
                        u = math.log(sample['K'][0]/source['K5'])
                        y = d.spectral(k,w,q,d.pv(mass),p,beta,'mid',u0=u,tensor=True)
                        rows.append(dict(n=n,M=mass,p=p,beta=beta,scale=scale,
                                         mapping='mid',eps=eps,H=y))
    return rows


def drive_summary(source):
    k5, g = source['K5'], source['gamma']
    cs = np.cos(source['phases'])
    responses, errors, nulls = [], [], []
    for row in source['rows']:
        u = np.log(np.array(row['K'])/k5)
        proj = float(2*np.mean(u*cs))
        eps, t = row['eps'], row['t']
        slope = -source['R5']*(1-math.exp(-g*t))/(k5*g)
        if row['arm'] == 'coherent':
            errors.append(abs(proj/(eps*slope)-1))
            controls = next(a for a in source['rows'] if a['arm']=='scrambled'
                            and a['eps']==eps and a['t']==t)
            assert sorted(controls['alignment']) == sorted(row['alignment'])
        elif row['arm'] != 'homogeneous':
            nulls.append(abs(proj))
        responses.append(dict(arm=row['arm'],eps=eps,t=t,u_q=proj,u_mean=float(u.mean()),
                              tangent=slope))
    return dict(max_linear_error=max(errors), max_null=max(nulls), projections=responses)


def summarize(raw):
    try:
        return normalized_summary(raw)
    except ArithmeticError as issue:
        return dict(verdict='UNRESOLVED_CALIBRATION_OR_RESOLUTION', reason=str(issue))


def normalized_summary(raw):
    check = raw['calibration']
    fd_err = max(max(abs(r['value']-r['bloch']), r['err']) for r in check)
    drive_result = drive_summary(raw['drive'])
    hh = {(r['n'],r['M'],r['p'],r['beta'],r['mapping'],r['eps'],r['scale']):r['H']
          for r in raw['rows']}
    results, baselines = [], []
    for n in GRIDS:
        for mass in MASSES:
            for p,beta in d.CASES:
                h = (1-p)/2
                for scale in (.02,.04):
                    def curv(mapping='mid', eps=0.):
                        key = (n,mass,p,beta,mapping,eps)
                        zero, moved = hh[key+(0.,)], hh[key+(scale,)]
                        return {a:(moved[a]-zero[a])/(scale*mass)**2 for a in zero}
                    base = curv()
                    tt = ('plus_plus','cross_cross')
                    kap = sum(base[a] for a in tt)/2
                    if not (math.isfinite(kap) and kap > 0):
                        raise ArithmeticError("nonpositive or invalid shear normalization")
                    baseline = max(abs(base['phi_phi']/(4*kap)),abs(base['psi_psi']/(4*kap)+1),
                                   abs(base['phi_psi']/(4*kap)-1),
                                   abs(base[tt[0]]-base[tt[1]])/kap)
                    baselines.append(baseline)
                    homogeneous = []
                    for eps in EPS:
                        sample = next(r for r in raw['drive']['rows'] if r['arm']=='homogeneous'
                                      and r['eps']==eps and r['t']==TIMES[-1])
                        u = math.log(sample['K'][0]/raw['drive']['K5'])
                        moved = curv(eps=eps)
                        for a in tt:
                            ratio = moved[a]/base[a]
                            if not (math.isfinite(ratio) and ratio > 0):
                                raise ArithmeticError("nonpositive or invalid shear ratio")
                            lab = math.log(ratio)/u
                            homogeneous.append(dict(eps=eps, mode=a, lab=lab, intrinsic=lab-h))
                    for mapping in d.MAPS:
                        c = curv(mapping)
                        phi = -(c['u_phi']-h*c['phi_phi'])/(2*kap)
                        psi = (c['u_psi']-h*c['phi_psi'])/(4*kap)
                        results.append(dict(n=n,M=mass,p=p,beta=beta,mapping=mapping,
                                            scale=scale,kappa=kap,baseline_error=baseline,
                                            D_phi=phi,D_psi=psi,TT=homogeneous))
    # Compare like-for-like refinements, and separately test agreement among operators.
    def slopes(r):
        return [r['D_phi'], r['D_psi']]+[t['intrinsic'] for t in r['TT']]
    def spread(values):
        return max(values)-min(values)
    refine = max(spread(z) for p,beta in d.CASES for mapping in d.MAPS for m in MASSES
                 for z in zip(*(slopes(r) for r in results if
                               (r['p'],r['beta'],r['mapping'],r['M'])==(p,beta,mapping,m))))
    all_slopes = [s for r in results for s in slopes(r)]
    # Within each prescription, compare the operators at matched settings.
    # The homogeneous estimates are shared by the two interpolations.
    contrasts = []
    for p,beta in d.CASES:
        for mapping in d.MAPS:
            subset = [r for r in results if (r['p'],r['beta'],r['mapping'])==(p,beta,mapping)]
            gap = max(spread(slopes(r)) for r in subset)
            contrasts.append(dict(p=p, beta=beta, mapping=mapping, max_gap=gap,
                                  compatible=gap<=.10))
    null_error = max(abs(t['intrinsic']) for r in results if r['beta']==1-r['p']
                     for t in r['TT'])
    gates = dict(homogeneous_null=null_error<.05, calibration=fd_err<1e-8, clr=drive_result['max_linear_error']<.03,
                 nulls=drive_result['max_null']<1e-11, baseline=max(baselines)<.15,
                 refinement=refine<.05)
    if not all(gates.values()):
        for contrast in contrasts:
            contrast['compatible'] = None
        verdict = 'UNRESOLVED_CALIBRATION_OR_RESOLUTION'
    elif spread(all_slopes) > .10:
        verdict = 'NO_COMMON_SLOPE_AT_TESTED_SETTINGS'
    else:
        verdict = 'SIGN_UNRESOLVED'
    return dict(verdict=verdict, gates=gates, max_calibration_error=fd_err,
                max_baseline_error=max(baselines), max_refinement_spread=refine,
                max_homogeneous_null_error=null_error, contrasts=contrasts,
                min_slope=min(all_slopes),max_slope=max(all_slopes),
                drive=drive_result, results=results)


def encode(data):
    return (json.dumps(data, sort_keys=True, indent=2, allow_nan=False)+'\n').encode()


def run(lock, out):
    if git('rev-parse','HEAD') != lock or git('status','--porcelain','--untracked-files=all'):
        raise RuntimeError('Need a clean checkout at the requested lock')
    out.mkdir(parents=True, exist_ok=False)
    meta = dict(head=lock,pre_run_bundle_sha256=bundle_hash(),python=sys.version.split()[0],
                numpy=np.__version__, scipy=scipy.__version__)
    (out/'lock.json').write_bytes(encode(meta))
    source = drive()
    raw = dict(meta=meta, calibration=calibration(), drive=source, rows=measure(source))
    (out/'raw.json').write_bytes(encode(raw))
    summary = summarize(json.loads((out/'raw.json').read_bytes()))
    (out/'summary.json').write_bytes(encode(summary))
    if git('rev-parse','HEAD') != lock or git('status','--porcelain','--untracked-files=all'):
        raise RuntimeError('checkout changed during run')
    files = ('lock.json','raw.json','summary.json')
    (out/'SHA256SUMS').write_text(''.join(
        sha256((out/f).read_bytes()).hexdigest()+'  '+f+'\n' for f in files))
    print(summary['verdict'])


if __name__ == '__main__':
    if sys.argv[1] == 'verify':
        root = Path(sys.argv[2])
        raw = json.loads((root/'raw.json').read_bytes())
        assert encode(summarize(raw)) == (root/'summary.json').read_bytes()
        assert raw['meta'] == json.loads((root/'lock.json').read_bytes())
        assert raw['meta']['pre_run_bundle_sha256'] == bundle_hash()
        print('Summary and pre-run inputs verified')
    else:
        run(sys.argv[1], Path(sys.argv[2]))
