"""CB-003K. Separate matched-state agreement from a prelaunch predictor."""
from math import comb

import numpy as np

from reliable_verdict import stats, score

POINTS = (1, 4, 8, 16, 24, 32)
# Same prior support, link initialization class and warm duration within each pair.
PAIRS = [(8*b+i,8*b+i+4) for b in range(4) for i in range(4)]


def diff(values):
    return np.array([values[l]-values[r] for l,r in PAIRS])


def flip_tail(products, two_sided=False):
    """Exact enumeration. A zero product creates tied permutations."""
    terms = np.asarray(products)
    totals = np.zeros(1)
    for v in terms:
        totals = np.r_[totals+v,totals-v]
    observed = totals[0]
    if two_sided:
        totals,observed = abs(totals),abs(observed)
    return float(np.mean(totals>=observed))


def holm(p, q):
    a,b = min(p,q),max(p,q)
    adj = (min(1.,2*a),min(1.,max(2*a,b)))
    return list(adj if p<=q else adj[::-1])


def metrics(rows):
    return {str(u):stats([score(r['schedule'],r['x'],u) for r in rows]) for u in POINTS}


def branch(worlds, name, x):
    return [dict(schedule=next(s for s in w['schedules'] if s['name']==name),x=x) for w in worlds]


def midpoints(rows,u):
    errors = [score(r['schedule'],r['x'],u)['errors'] for r in rows]
    if any(None in e for e in errors):
        return None
    return np.array([(e[0]+e[2])/2 for e in errors])


def endpoint(a,b,drive):
    if a is None or b is None:
        return None
    # Two independent outcomes per state. Never pool warm states across loads here.
    c = (a+b)/2
    da,db,dz = diff(a),diff(b),diff(drive)
    dc = (da+db)/2
    ref = float(np.sum(da**2+db**2))
    cross = float(da @ db)
    np.testing.assert_allclose(np.sum((da-db)**2),ref-2*cross,atol=1e-15,rtol=1e-12)
    assert abs(2*cross) <= ref+1e-14
    noise = float(np.mean((a-b)**2)/2)
    product = float(np.mean(a*b))
    np.testing.assert_allclose(np.mean(c**2),product+noise/2,atol=1e-15,rtol=1e-12)
    return dict(a=a.tolist(), b=b.tolist(), drive=drive.tolist(),
                contrasts_a=da.tolist(), contrasts_b=db.tolist(), contrasts_drive=dz.tolist(),
                agreement=2*cross/ref if ref else None,
                same_sign=int(np.sum(a*b>0)), same_order=int(np.sum(da*db>0)),
                drive_order=int(np.sum(dz*dc>0)), drive_sign=int(np.sum(drive*c>0)),
                mean_bias=float(c.mean()), noise_mse=noise, cross_mse=product,
                observed_mse=float(np.mean(a**2+b**2)/2),
                contrast_cross=float(np.mean(da*db)),
                contrast_noise=float(np.mean((da-db)**2)/2),
                drive_cross=float(np.mean(dz*dc)))


def screen(worlds, x, starts, checks):
    a,b,short = [branch(worlds,name,x) for name in ('A','B','short')]
    z = np.array([s['drive'] for s in starts])
    rows = {str(u):endpoint(midpoints(a,u),midpoints(b,u),z) for u in POINTS}
    final = rows['32']
    valid = all(checks.values()) and final is not None
    out = dict(eligible=valid, series=rows, triggered=False,
               recovery=dict(A=metrics(a),B=metrics(b),short=metrics(short)))
    if valid:
        da,db,dz = [np.array(final['contrasts_'+s]) for s in ('a','b','drive')]
        p = flip_tail(da*db)
        q = flip_tail(dz*((da+db)/2),True)
        adj = holm(p,q)
        out.update(raw_p=[p,q],holm_p=adj,triggered=min(adj)<=.05)
    return out


def preference(starts):
    """Fix the kept and comparison state without seeing a release."""
    return [sorted([l,r], key=lambda i:(abs(starts[i]['drive']),i)) for l,r in PAIRS]


def win_tail(wins, losses):
    n=wins+losses
    return sum(comb(n,k) for k in range(wins,n+1))/2**n


def confirm(worlds,x,starts,valid):
    rows=branch(worlds,'C',x)
    pairs=preference(starts)
    out=dict(pairs=pairs,kept=metrics([rows[i] for i,_ in pairs]),
             other=metrics([rows[i] for _,i in pairs]),passed=False)
    y=midpoints(rows,32)
    if y is None or not valid:
        return out
    held=[score(r['schedule'],x,32)['held'] for r in rows]
    w=sum(abs(y[i])<abs(y[j]) for i,j in pairs)
    l=sum(abs(y[i])>abs(y[j]) for i,j in pairs)
    h=sum(held[i] and not held[j] for i,j in pairs)
    k=sum(held[j] and not held[i] for i,j in pairs)
    means=[float(np.mean([abs(y[pair[s]]) for pair in pairs])) for s in [0,1]]
    p=max(win_tail(w,l),win_tail(h,k))
    out.update(midpoint_wins=int(w),midpoint_losses=int(l),held_wins=h,held_losses=k,
               mean_abs=means,joint_p=p,passed=bool(p<=.05 and means[0]<means[1]))
    return out
