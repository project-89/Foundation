"""Discrete contact geometry for a fixed archived backbone. No target labels."""
import numpy as np
from scipy.special import i0, i1

from centered_contact import (AROM, BETA, HYDRO, constants, contact, density,
                              fractions, minimize, norm, ref, require)

LENGTH, RADIUS = constants("AA_SC_LEN"), constants("AA_SC_RAD")
BB_RAD = np.array([1.48, 1.72, 1.62, 1.38])
NGRID, STRAIGHT, BEAD = 12, 12, 13
STARTS = (2, 6, 10)
STEPS = 32
TOL = 1e-12
ROTATING = ("living", "permanent", "repulsion")
ARMS = ("sphere", "fixed", "straight_live", *ROTATING)


def unit(v):
    n = norm(v)
    require(np.all(n > 1e-10), "degenerate frame")
    return v/n[..., None]


def frames(backbone):
    """Right-handed frame from N, CA, C only. e is the LP099 side-chain ray."""
    n, ca, co = backbone[:, 0], backbone[:, 1], backbone[:, 2]
    u, v = unit(n-ca), unit(co-ca)
    z = unit(np.cross(u, v))
    tangent = unit(v-np.sum(v*u, axis=-1)[:, None]*u)
    theta, offset = np.radians([110.5, -122.68])
    e = u*np.cos(theta) + np.sin(theta)*(np.cos(offset)*tangent-np.sin(offset)*z)
    e[0] = -.57735026919*unit(u[0]+v[0]) + .81649658093*z[0]
    e = unit(e)
    a = unit(u-np.sum(e*u, axis=-1)[:, None]*e)
    return np.stack([e, a, np.cross(e, a)], axis=1)


def local_axes():
    angle = np.arange(NGRID)*2*np.pi/NGRID
    return np.column_stack([np.full(NGRID, 1/3), np.sqrt(8)/3*np.cos(angle),
                            np.sqrt(8)/3*np.sin(angle)])


def overlap(d, cutoff):
    return 18.*np.maximum(0., 1-d/cutoff)**4


class Tables:
    """One-site costs and pair costs for all choices, including straight and collapsed."""
    def __init__(self, aa, backbone, center, high):
        ids = np.flatnonzero(HYDRO[aa] > .35)
        self.ids, self.high = ids, high
        self.n = len(ids)
        frame = frames(backbone)[ids]
        ca = backbone[ids, 1]
        p = fractions("living")[aa[ids]]
        self.active = np.flatnonzero(p < 1)
        self.prob = np.stack([p, 1-p], axis=1)
        beta = ca + BETA*frame[:, 0]
        length = (LENGTH[aa[ids]]-BETA)/np.where(p < 1, 1-p, 1.)
        offsets = np.einsum("sa,iaj->isj", local_axes(), frame)
        directions = np.concatenate([offsets, frame[:, :1]], axis=1)
        distal = beta[:, None, :] + length[:, None, None]*directions
        sites = np.stack([np.broadcast_to(beta[:, None], distal.shape), distal], axis=2)
        collapsed = np.broadcast_to(center[ids, None, None], (len(ids), 1, 2, 3))
        sites = np.concatenate([sites, collapsed], axis=1)
        self.unary = self.obstacles(aa, backbone, center, sites)
        self.left, self.right = np.triu_indices(self.n, 1)
        l, r = self.left, self.right
        i, j = ids[l], ids[r]
        # Two independent site choices per end, one set of normalized weights per pair.
        d = norm(sites[l, :, None, :, None, :]-sites[r, None, :, None, :, :])
        self.w = self.prob[l, :, None]*self.prob[r, None, :]
        radius = RADIUS[aa[i]]+RADIUS[aa[j]]
        cutoff = np.where(j-i == 1, .78*radius, radius)
        cutoff = np.where((j-i >= 4) & (aa[i] == 1) & (aa[j] == 1), 3.10, cutoff)
        self.pair = np.einsum("estab,eab->est", overlap(d, cutoff[:, None, None, None, None]), self.w)
        rho = density(aa, center)
        arom = AROM[aa[i]]*AROM[aa[j]]
        scale = 18.*HYDRO[aa[i]]*HYDRO[aa[j]]*(1+.8*arom)
        self.scale = self.w*np.where(j-i >= 4, scale, 0.)[:, None, None]
        coop = .65+.12*arom+.22*np.tanh(.35*(rho[i]+rho[j]))
        self.c = contact(d, (radius+.45)[:, None, None, None, None])*coop[:, None, None, None, None]
        require(np.all((self.c >= -1e-14) & (self.c <= 1)), "invalid alignment")
        self.c = np.maximum(0., self.c)
        self.index = np.arange(len(i))
        self.nodes = np.arange(self.n)

    def obstacles(self, aa, backbone, center, sites):
        # Count only pairs involving a represented side chain. The common
        # backbone and untouched side chains remain in the original score.
        other = np.flatnonzero((HYDRO[aa] <= .35) & (aa != ref.AA_TO_IDX["G"]))
        atoms = np.vstack([backbone.reshape(-1, 3), center[other]])
        owner = np.r_[np.repeat(np.arange(len(aa)), 4), other]
        radii = np.r_[np.tile(BB_RAD, len(aa)), RADIUS[aa[other]]]
        sep = abs(self.ids[:, None]-owner[None, :])
        cut = (RADIUS[aa[self.ids], None]+radii[None, :])*np.where(sep == 1, .78, 1.)
        distances = norm(sites[:, :, :, None, :]-atoms[None, None, None])
        costs = overlap(distances, cut[:, None, None, :])
        return np.einsum("ishk,ik,ih->is", costs, (sep > 0), self.prob)

    def values(self, x):
        key = (self.index, x[self.left], x[self.right])
        clash = self.unary[self.nodes, x].sum()+self.pair[key].sum()
        return float(clash), self.c[key]

    def reduced(self, orientation):
        clash, c = self.values(np.full(self.n, orientation))
        return clash, float((self.scale*minimize(c)).sum())

    def turn(self, x, k, order):
        # Terms independent of the local choice cancel in comparisons.
        cost = self.pair[:, :NGRID, :NGRID]-np.einsum(
            "estab,eab->est", self.c[:, :NGRID, :NGRID], self.scale*np.log(i0(k)))
        both = np.zeros((self.n, self.n, NGRID, NGRID))
        both[self.left, self.right] = cost
        both[self.right, self.left] = cost.transpose(0, 2, 1)
        moves = 0
        for i in order:
            row = self.unary[i, :NGRID] + both[i, self.nodes, :, x].sum(axis=0)
            candidate = int(np.argmin(row))
            if row[candidate] < row[x[i]]-TOL:
                x[i] = candidate
                moves += 1
        return moves

    def advance(self, mode, start):
        x = np.full(self.n, STRAIGHT if mode == "straight_live" else start)
        k = np.where(self.scale > 0, 0. if mode == "repulsion" else self.high, 0.)
        def cost(c, k):
            return float((self.scale*(k*k/6-c*np.log(i0(k)))).sum())
        clash, c = self.values(x)
        initial = clash+cost(c, k)
        trace, moves = [initial], []
        for step in range(STEPS):
            order = self.active if step % 2 == 0 else self.active[::-1]
            moves.append(0 if mode == "straight_live" else self.turn(x, k, order))
            clash, c = self.values(x)
            middle = clash+cost(c, k)
            if mode in ("living", "straight_live"):
                update = c*i1(k)/i0(k)-k/3
                k = k+update
                require(np.all((k[self.scale > 0] > 0) & (k[self.scale > 0] <= 3)), "bond interval")
                require(clash+cost(c, k)+5/6*(self.scale*update**2).sum() <= middle+1e-8,
                        "bond descent")
            trace.extend((middle, clash+cost(c, k)))
        require(np.max(np.diff(trace)) < 1e-8, "increasing relaxation energy")
        residual = np.abs(c*i1(k)/i0(k)-k/3)
        return dict(start=start, phase=x[self.active].tolist(), trace=trace, moves=moves,
                    clash=clash, hp=cost(c, k),
                    max_drift=float(np.max(np.where(self.scale > 0, residual, 0.))))

    def solve(self):
        result = {}
        for mode in (*ROTATING, "straight_live"):
            starts = STARTS if mode in ROTATING else (STRAIGHT,)
            trials = [self.advance(mode, start) for start in starts]
            chosen = min(range(len(trials)), key=lambda j: (trials[j]["trace"][-1], j))
            result[mode] = dict(selected=chosen, trials=trials)
        return result
