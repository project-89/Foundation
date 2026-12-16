"""Check the exact energy changes on both sides of every saved displacement."""
import numpy as np
from scipy.special import i0, i1

from contact_panel import require
import funnel_contacts
from return_verify import verify as geometry
from return_motion import motion


def cost(b, internal, k, omit):
    """Exchange deficit and transient excess. Recompute the minimum using SciPy."""
    a = np.minimum(b,internal)
    bare = np.zeros_like(a)
    mask = a>2./3.
    c = a[mask]
    if c.size:
        lo,hi = np.zeros_like(c),np.full_like(c,3.)
        for _ in range(42):
            m = (lo+hi)*.5
            up = c*i1(m)/i0(m)>m/3.
            lo,hi = np.where(up,m,lo),np.where(up,hi,m)
        bare[mask] = m*m/6.-c*np.log(i0(m))
    lag = 1.6*(k*k/6.-a*np.log(i0(k))-bare).sum(axis=-1)
    polar = (0. if omit else 1.6)*(b-a).sum(axis=-1)
    return polar,lag


def fields(t,r,arm):
    """At the same conformers and K compute each step with three water rules.

    held means the original input shell. local means a fresh shell frozen
    only across the current step. fresh recomputes it at both endpoints.
    """
    _,water,_,penalty = arm.split("_")
    s = r["shell"]
    b = np.array([site[2] for site in t["sites"]])
    seq = np.vstack([b,s["exposure"]])
    active = np.stack((seq[:-1],seq[1:]),axis=1)
    inc = np.vstack([[0.,0.],s["offsets"]])
    env = np.stack((inc[:-1],inc[1:]),axis=1)
    pairs,k = np.asarray(s["I"]),np.asarray(s["K"])[:,None,:]
    bset = np.stack(np.broadcast_arrays(b,active[:,:1],active))
    polar,lag = cost(bset,pairs,k,penalty=="omit")
    charge = polar.copy()
    charge[1] += env[:,:1].sum(-1)
    charge[2] += env.sum(-1)
    cur = 2 if water=="fresh" else 0
    parts = np.array(r["moves"])[:,4:12].reshape(4,2,4)
    delta = np.diff(parts[:,:,0]+parts[:,:,2]+charge+lag,axis=-1)[:,:,0]
    boundary = inc[-1].sum() if cur else 0.
    final = seq[-1] if cur else b
    p,l = cost(final,np.array(r["I"]),np.array(r["K"]),penalty=="omit")
    errors = dict(exchange=abs(parts[:,:,1]-charge[cur]).max(),
                  lag=abs(parts[:,:,3]-lag[cur]).max(),
                  charge=abs(p-r["polar"]),terminal_lag=abs(l-r["lag"]),
                  solvent=abs(boundary-r["solvent"]),
                  drop=abs(delta[cur]+np.array(r["steps"])[:,2]).max())
    require(max(errors.values())<1.e-6,f"water mismatch {errors}")
    return final,errors,delta,np.diff(inc,axis=0) if cur else np.zeros((4,2))


def verify(aa,t,r,arm,springs):
    mode,_,law,_ = arm.split("_")
    b,errors,_,_ = fields(t,r,arm)

    def endpoint(aa,t,_,rule,springs):
        # Restore the full polar term on these atoms for the inherited
        # checker. Independently check the actual scoring rule below.
        sites = [[i,g,v,*old] for (i,g,_,*old),v in zip(t["sites"],b,strict=True)]
        p = float(1.6*np.maximum(b-r["I"],0.).sum())
        full = dict(r,polar=p,score=r["score"]-r["solvent"]-r["polar"]+p)
        return funnel_contacts.verify(aa,dict(t,sites=sites),full,rule,springs)

    ledger = dict(r,polar=r["polar"]+r["solvent"])
    errors.update(geometry(aa,t,ledger,3 if mode=="block" else 4,springs,endpoint=endpoint))
    require(abs(t["eq"]+sum(r[k] for k in ("internal","clash","polar","solvent"))-r["score"])<1.e-7,
            "equilibrium readout")
    if law=="fixed":
        require(len(set(r["K"]))==1 and np.all(np.array(r["shell"]["K"])==r["K"][0]),"fixed field")
    return errors


def moves(t,r,arm,ref):
    path = motion(t,r,ref)
    _,_,delta,env = fields(t,r,arm)
    for m,alternative,(burial,shielding) in zip(path,delta.T,env,strict=True):
        # Replace the old combined attribution before computing summaries.
        for key in ("necessary","sole_necessary","sole_driver"):
            del m[key]
        terms = m["terms"]
        terms["polar"] -= float(burial+shielding)
        terms.update(burial=float(burial),shielded=float(shielding))
        m["cost_changes"] = dict(zip(("held","local","fresh"),alternative.tolist(),strict=True))
    return path
