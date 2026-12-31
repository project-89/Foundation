"""CB-003N. Matched finite-horizon displacement and conditional spread."""
from statistics import NormalDist

import numpy as np
from scipy.stats import t as student

from corridor_paths import LIMIT, LOADS, PERIODS, REPEATS, SHIFTS, STEP

RADIUS = .02
TOL = RADIUS-1e-12
SMALL, LARGE = (1,3), (0,4)
CELLS = [(period,load) for period in PERIODS for load in LOADS]
STARTS = [(b,i) for b in range(4) for i in range(8)]
PAIRS = [(8*b+i,8*b+i+4) for b in range(4) for i in range(4)]


def cell(period, load):
    return f'{period}_{load}'


def secant(means, pair):
    i,j = pair
    return (means[...,j]-means[...,i])/(SHIFTS[j]-SHIFTS[i])


def calibrate(a, b, q, time):
    """The stationary comparison is meaningful only under the additional model."""
    rate = (1-a)/time
    diffusion = q/(2*time)
    out = dict(a=a,b=b,Q=q,k=rate,D=diffusion,stationary=None)
    if q>0:
        raw = rate*RADIUS**2/diffusion
        precision = (1-a*a)*RADIUS**2/q
        np.testing.assert_allclose(raw*(1-rate*time/2),precision,rtol=1e-12,atol=1e-11)
        out.update(ratio=raw,score=precision)
        if abs(a)<1:
            fixed = b/(1-a)
            sd = np.sqrt(q/(1-a*a))
            z = NormalDist()
            target_mass = z.cdf((RADIUS-fixed)/sd)-z.cdf((-RADIUS-fixed)/sd)
            out['stationary'] = dict(mean=fixed,sd=float(sd),
                                     centered_gaussian=2*z.cdf(np.sqrt(precision))-1,
                                     target_gaussian=target_mass)
    return out


def endpoint(x, u):
    """Input shape: start, release, displacement. Use only release spread for Q."""
    means = x.mean(axis=1)
    var = x.var(axis=1,ddof=1)
    a, large = (secant(means,pair) for pair in (SMALL,LARGE))
    avg, spread = means.mean(axis=0), var.mean(axis=0)
    time = u*STEP
    b, q = float(avg[2]),float(spread[2])
    central = calibrate(float(a.mean()),b,q,time)
    large_fit = calibrate(float(large.mean()),b,q,time)
    # Within a start, E[(x-m)^2] uses denominator 4 in this empirical partition.
    within = q*(REPEATS-1)/REPEATS
    between = float(means[:,2].var())
    np.testing.assert_allclose(within+between,x[:,:,2].var(),rtol=0,atol=1e-14)
    hit = abs(x)<TOL
    output = dict(means=avg.tolist(),variances=spread.tolist(),small=central,large=large_fit,
                  even_small=float((avg[1]+avg[3])/2-b),
                  even_large=float((avg[0]+avg[4])/2-b),
                  center_total_var=float(within+between),center_between=between,
                  center_hits=int(hit[:,:,2].sum()),
                  joint_hits=int((hit[:,:,1]&hit[:,:,3]).sum()))
    # Preserve the matched cluster structure across all four cells.
    return output, np.column_stack((a,large,means[:,2],var[:,2]))


def describe(worlds, load, origin):
    groups = [{(s['name'],s['repeat']):s for s in w['schedules']} for w in worlds]
    arms = [[g[load,r]['arms'] for r in range(REPEATS)] for g in groups]
    err = np.array([[[a['wall_mean'] for a in row] for row in group] for group in arms])-origin
    rates = np.array([[[a['initial_rate'] for a in row] for row in group] for group in arms])
    assert err.shape==(32,REPEATS,len(SHIFTS),LIMIT+1)
    np.testing.assert_allclose(err[:,:,:,0],np.broadcast_to(SHIFTS,err.shape[:-1]),rtol=0,atol=1e-14)
    initial = rates.mean(axis=(0,1))
    series = {}
    for u in range(1,LIMIT+1):
        series[str(u)], rows = endpoint(err[:,:,:,u],u)
    first, second = series['4']['small'],series['8']['small']
    a = first['a']
    # Deviations from extending a common affine transition for a second interval.
    propagation = dict(a=second['a']-a*a,b=second['b']-(1+a)*first['b'],
                       Q=second['Q']-(1+a*a)*first['Q'])
    inside = np.abs(err)<TOL
    held = (inside[:,:,1,5:]&inside[:,:,3,5:]).all(axis=2)
    j = np.array([g['on',0]['j'] for g in groups])[:,None,None]
    # Removing J at the displaced start changes the source energy by +10 J X.
    switch = 20*j*(origin+err[:,:,:,0]) if load=='off' else np.zeros_like(err[:,:,:,0])
    transfer = 20*j*(err[:,:,:,-1]-err[:,:,:,0]) if load=='on' else np.zeros_like(switch)
    summary = dict(series=series,initial_rates=initial.tolist(),
                   first_k=float(-secant(initial,SMALL)),first_large_k=float(-secant(initial,LARGE)),
                   propagation_error=propagation, center_stayed=int(inside[:,:,2,1:].all(axis=2).sum()),
                   held=int(held.sum()),all_repeats_held=int(held.all(axis=1).sum()),
                   switch_energy=float(switch.mean()),support_transfer=float(transfer.mean()))
    return summary, rows


def contrasts(data):
    """Contrasts of pooled moments. A signed score outside stability is descriptive only."""
    out = {}
    time = LIMIT*STEP
    for period in PERIODS:
        on,off = (data[cell(period,load)] for load in LOADS)
        out[f'k_off_{period}'] = (1-off[0])/time
        out[f'support_k_{period}'] = (off[0]-on[0])/time
        for load,m in zip(LOADS,(on,off),strict=True):
            out[f'large_minus_small_{period}_{load}'] = (m[0]-m[1])/time
    for load in LOADS:
        small,big = (data[cell(period,load)] for period in PERIODS)
        out['log_Q_scale_'+load] = np.log(big[3]/small[3])
        out['score_scale_'+load] = RADIUS**2*((1-big[0]**2)/big[3]-(1-small[0]**2)/small[3])
    return out


def uncertainty(arrays):
    """Stratified linearization. Two independent preparation indices per stratum."""
    def values(skip=None):
        return contrasts({k:(v if skip is None else np.delete(v,skip,axis=0)).mean(axis=0)
                          for k,v in arrays.items()})
    estimates = values()
    omitted = [values(i) for i in range(len(STARTS))]
    assert len(estimates)==12
    critical = float(student.ppf(1-.05/(2*len(estimates)),df=len(PAIRS)-1))
    comparisons = {}
    for key,theta in estimates.items():
        pseudo = np.array([32*theta-31*row[key] for row in omitted])
        se = float(np.sqrt(sum((pseudo[i]-pseudo[j])**2 for i,j in PAIRS))/32)
        comparisons[key] = dict(estimate=float(theta),se=se,low=float(theta-critical*se),
                                high=float(theta+critical*se))
    return dict(critical=critical,comparisons=comparisons)


def evaluate(worlds, x, checks):
    assert [(w['period'],w['batch'],w['rep']) for w in worlds]==[
        (t,b,i) for t in PERIODS for b,i in STARTS]
    if not all(checks.values()):
        return dict(eligible=False)
    cells, arrays = {}, {}
    for t,load in CELLS:
        name = cell(t,load)
        cells[name],arrays[name] = describe([w for w in worlds if w['period']==t],load,x)
    normal = NormalDist()
    positive = all(np.count_nonzero(v[:,3])>1 for v in arrays.values())
    return dict(eligible=True,cells=cells,uncertainty=uncertainty(arrays) if positive else None,
                marginal_threshold=normal.inv_cdf(.875)**2,
                sufficient_path_threshold=normal.inv_cdf(1-.25/(2*32))**2)
