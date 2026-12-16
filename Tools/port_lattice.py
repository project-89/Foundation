"""Synchronous phase and bond updates. No global decision in a graph step."""
from dataclasses import dataclass

import numpy as np
from scipy.special import i0e, i1e

DT, ETA = .1, .25
KICK, LOAD = .25, .18
WINDOW, HORIZON = 200, 400
LAWS = ("living", "fixed", "replay")


@dataclass
class Graph:
    pin: np.ndarray
    i: np.ndarray
    j: np.ndarray
    weight: np.ndarray
    k: np.ndarray
    port: int

    def static(self):
        """Instantaneous, and full-network DC compliance at initial stiffness."""
        h = np.diag(self.pin)
        for i, j, g in zip(self.i, self.j, self.k*self.weight, strict=True):
            h[i,i] += g
            h[j,j] += g
            h[i,j] -= g
            h[j,i] -= g
        return [float(-h[self.port,self.port]), float(np.linalg.inv(h)[self.port,self.port])]


def arm(d, first, support):
    k = np.full(d, 2.)
    k[0] = first
    return Graph(np.r_[np.zeros(d),support], np.arange(d), np.arange(1,d+1),
                 np.ones(d), k, 0)


def backbone(ca, port):
    """Geometry sets fixed edge multiplicities, separate from changing K."""
    n = len(ca)
    i, j = np.triu_indices(n,1)
    dist = np.linalg.norm(ca[j]-ca[i],axis=1)
    w = np.where(j-i==1, .4, np.where(j-i>=3, .15*np.clip((8.-dist)/4.,0.,1.), 0.))
    keep = w>0
    return Graph(np.full(n,.125), i[keep], j[keep], w[keep], np.full(sum(keep),2.),port)


def response(graphs, law, load=False, initial_remote=False, clamp=False):
    """One disjoint union, with no communication between copies or arms."""
    assert law in LAWS
    starts = np.cumsum([0]+[len(g.pin) for g in graphs[:-1]])
    port = starts + np.array([g.port for g in graphs])
    i, j = [np.concatenate([getattr(g,key)+b for b,g in zip(starts,graphs,strict=True)])
            for key in ("i","j")]
    pin,w,k = [np.concatenate([getattr(g,key) for g in graphs]) for key in ("pin","weight","k")]
    n = len(pin)
    def both(a):
        return np.bincount(i,weights=a,minlength=n) + np.bincount(j,weights=a,minlength=n)
    if np.max(DT*(pin+3*both(w)))>=1:
        raise ValueError("step does not meet degree bound")
    x = np.zeros(n)
    if initial_remote:
        x[np.r_[starts[1:],n]-1] = KICK
    elif not load:
        x[port] = KICK
    local = np.zeros(n,bool)
    local[port] = True
    incident = local[i]|local[j]
    local[i[incident]] = True
    local[j[incident]] = True
    y = [x[port]]
    initial = k.copy()
    for _ in range(HORIZON if load else WINDOW):
        angle = x[j]-x[i]
        f = w*k*np.sin(angle)
        v = np.bincount(i,weights=f,minlength=n)-np.bincount(j,weights=f,minlength=n)
        if load:
            v[port] += LOAD
        # Both use old x and K, even on incident memory coordinates.
        x = x+DT*(v-pin*np.sin(x))
        if clamp:
            x[~local] = 0.
        if law!="fixed":
            c = np.cos(angle) if law=="living" else 1.
            k = k + DT*ETA*(c*i1e(k)/i0e(k)-k/3)
        y.append(x[port])
    if not ((k>=0).all() and (k<=3).all() and np.isfinite(x).all()):
        raise ValueError("invalid lattice state")
    power = np.add.reduceat(x*x,starts)
    participation = power**2 / np.maximum(np.add.reduceat(x**4,starts),1.e-100)
    remote = np.add.reduceat((~local)*x*x,starts)/np.maximum(power,1.e-100)
    return np.stack(y,axis=1), dict(participation=participation.tolist(),
                                     far_fraction=remote.tolist(),max_bond_change=float(abs(k-initial).max()),
                                     final_port_adjacent=k[np.isin(i,port)|np.isin(j,port)].tolist())


def paired(trace):
    return trace.reshape(-1,2,trace.shape[-1])


def selector(trace):
    """An engineered phase latch driven by two ports. Positive picks port 0."""
    z = np.zeros(len(trace))
    for delta in (trace[:,0]-trace[:,1]).T:
        z += DT*delta*np.cos(z)
    return z


def forecasts(graphs):
    out, history, fields = {}, {}, {}
    for law in LAWS:
        x, fields[law] = response(graphs,law)
        history[law] = paired(x)
        out[law] = selector(history[law])
    x, fields["clamp"] = response(graphs,"living",clamp=True)
    history["clamp"] = paired(x)
    out["clamp"] = selector(history["clamp"])
    static = np.array([g.static() for g in graphs]).reshape(-1,2,2)
    out["local"],out["elastic"] = (static[:,0]-static[:,1]).T
    out["early"] = selector(history["living"][:,:,:2])
    out["reversed"] = selector(history["living"][:,::-1,:])
    return out, history, fields


def toy_predictions():
    # World index is always paired with its support reversal. Reflect the
    # port order as a check, never as another independent problem.
    cases, graphs = [], []
    for d in range(1,5):
        for low,high in ((.125,2.),(.75,1.25),(.97,1.03)):
            for first in ((2.4,1.6),(1.6,2.4)):
                for pins in ((low,high),(high,low)):
                    cases.append(dict(d=d,first=first,pins=pins))
                    graphs.extend(arm(d,k,p) for k,p in zip(first,pins,strict=True))
    out, history, fields = forecasts(graphs)
    live = history["living"]
    other = np.arange(len(cases)) ^ 1
    t = np.arange(WINDOW+1)
    boundary = np.array([2*c["d"]+1 for c in cases])
    early = t[None,None,:] < boundary[:,None,None]
    out["swap"] = selector(np.where(early,live,live[other]))
    out["sham"] = selector(np.where(early,live[other],live))
    out["cut"] = selector(np.where(early,live,live.mean(axis=1,keepdims=True)))
    # One-way control changes the distant initial state, with no port kick.
    history["one_way"] = paired(response(graphs,"living",initial_remote=True)[0])
    return graphs, dict(cases=cases, fields=fields, history=history, scores=out)


def outcome(graphs):
    x, fields = response(graphs,"living",load=True)
    # This is a separate finite forcing trial starting from rest.
    vals = paired(x)
    return dict(history=vals, compliance=vals[:,:,-80:].mean(axis=2)/LOAD,
                max_port=float(abs(x).max()), fields=fields)
