"""Backbone-only contact tables on the original finite cone, with optional chemical roles."""
import numpy as np
from scipy.special import i0, i1

from centered_contact import (AROM, BETA, HYDRO, constants, contact, density, fractions,
                              minimize, norm, ref, require, rise)
from side_rotor import LENGTH, NGRID, RADIUS, STEPS, Tables, frames, local_axes, overlap

CHARGE = constants("AA_CHG")
DONOR = np.array([s in "HKNQRSTWY" for s in ref.AA_LIST])
ACCEPT = np.array([s in "DEHNQSTY" for s in ref.AA_LIST])
TIP = np.array([s in "WY" for s in ref.AA_LIST])
FAMILIES = ("off", "nonpolar", "hydrogen", "opposite", "mismatch", "like")


def layout(aa, bb, frame, center):
    """Retain the LP096 weights and old active set. Other polar beads have fixed positions."""
    hp = np.flatnonzero(HYDRO[aa] > .35)
    other = np.flatnonzero((HYDRO[aa] <= .35) & (LENGTH[aa] > 0))
    ids = np.r_[hp, other]
    p = fractions("living")[aa[ids]]
    weight = np.stack((p, 1-p), axis=1)
    ray = frame[ids, 0]
    beta = bb[ids, 1]+BETA*ray
    beta[len(hp):] = center[other]
    dirs = np.einsum("sa,iaj->isj", local_axes(), frame[ids])
    length = (LENGTH[aa[ids]]-BETA)/np.where(p < 1, 1-p, 1.)
    distal = beta[:, None]+length[:, None, None]*dirs
    base = np.broadcast_to(beta[:, None], distal.shape)
    xyz = np.stack((base, distal), axis=2)
    orientation = np.stack((np.broadcast_to(ray[:, None], dirs.shape), dirs), axis=2)
    return len(hp), ids, weight, xyz, orientation


def roles(a, hp):
    # Both carbon and tip sites are nonpolar except for the donor/acceptor tips of W and Y.
    polar = np.column_stack((~hp, ~hp | TIP[a]))
    return polar, polar & DONOR[a, None], polar & ACCEPT[a, None]


def direction_gate(ray, toward):
    return rise(np.sum(ray*toward, axis=-1), .35, .80)


def charge_alignment(d):
    return .86*np.exp(-.5*((d-4.2)/1.8)**2-.05*(d-4.2))*(1-rise(d, 6.5, 10.))


def isolated_energy(c, high, settled):
    if settled:
        return minimize(c)
    k = np.full_like(c, high)
    for _ in range(STEPS):
        k += c*i1(k)/i0(k)-k/3
    return k*k/6-c*np.log(i0(k))


class Pocket(Tables):
    """One edge per residue pair. Site channels are disjoint and strengths stay positive."""
    def __init__(self, aa, bb, high, *, center=None, frame=None, signed=False):
        frame = frames(bb) if frame is None else frame
        if center is None:
            center = bb[:, 1]+LENGTH[aa, None]*frame[:, 0]
        nh, ids, prob, sites, ray = layout(aa, bb, frame, center)
        self.ids, self.high = ids[:nh], high
        self.active = np.flatnonzero(prob[:nh, 1] > 0)
        self.n = len(ids) if signed else nh
        self.nodes = np.arange(self.n)
        self.prob = prob[:nh]
        # Old steric terms, including contacts with every immobile polar bead.
        self.unary = np.zeros((self.n, NGRID))
        self.unary[:nh] = self.obstacles(aa, bb, center, sites[:nh])
        l, r = np.triu_indices(self.n, 1)
        i, j = ids[l], ids[r]
        sep = abs(j-i)
        hpair = r < nh
        radius = RADIUS[aa[i]]+RADIUS[aa[j]]
        a, b = aa[i], aa[j]
        product = prob[l, :, None]*prob[r, None, :]
        arom = AROM[a]*AROM[b]
        hp_scale = 18.*HYDRO[a]*HYDRO[b]*(1+.8*arom)
        rho = density(aa, center)
        coop = .65+.12*arom+.22*np.tanh(.35*(rho[i]+rho[j]))
        q = CHARGE[a]*CHARGE[b]
        pol, donor, accept = roles(aa[ids], np.arange(len(ids)) < nh)
        p1, p2 = pol[l, :, None], pol[r, None, :]
        hb = ((donor[l, :, None] & accept[r, None, :]) |
              (accept[l, :, None] & donor[r, None, :]))
        # 0 off, 1 nonpolar, 2 H-bond, 3 salt, 4 mismatch, 5 like.
        kind = np.ones_like(product, dtype=np.int8)
        if signed:
            kind = np.select([(q > 0)[:, None, None], (q < 0)[:, None, None], p1 != p2,
                              hb, ~(p1 | p2)], [5, 3, 4, 2, 1], default=0)
        kind = np.where((sep[:, None, None] >= np.where(kind == 5, 3, 4)) &
                        (product > 0), kind, 0)
        mismatch = 18.*np.where(p1, HYDRO[b, None, None], HYDRO[a, None, None])
        scale = product*np.choose(kind, [0., hp_scale[:, None, None], 22., 16., mismatch, 2.5])
        # The shape of the cost grid is independent of the number of fixed neighbors.
        # Fixed polar nodes have identical coordinates in all columns and never turn.
        retain = hpair | np.any(scale > 0, axis=(1, 2))
        l, r, a, b, sep, radius, coop, hpair, kind, scale, product = (
            v[retain] for v in (l, r, a, b, sep, radius, coop, hpair, kind, scale, product))
        shape = (len(l), NGRID, NGRID)
        pair = np.zeros(shape)
        c = np.zeros((*shape, 2, 2))
        for group in (hpair, (~hpair) & (l < nh), l >= nh):
            idx = np.flatnonzero(group)
            if not len(idx):
                continue
            u, v = l[idx], r[idx]
            # One entry suffices for an immobile side. Broadcast only on assignment.
            su, sv = (NGRID if u[0] < nh else 1), (NGRID if v[0] < nh else 1)
            diff = sites[v, None, :sv, None, :]-sites[u, :su, None, :, None, :]
            d = norm(diff)
            rad = radius[idx]
            if sv == NGRID:
                cutoff = np.where(sep[idx] == 1, .78*rad, rad)
                cutoff = np.where((sep[idx] >= 4) & (a[idx] == 1) & (b[idx] == 1), 3.10, cutoff)
                pair[idx] = np.einsum("estab,eab->est",
                    overlap(d, cutoff[:, None, None, None, None]), product[idx])
            d0 = (rad+.45)[:, None, None, None, None]
            hp = contact(d, d0)*coop[idx, None, None, None, None]
            if not signed:
                c[idx] = hp
                continue
            e = diff/np.maximum(d[..., None], 1e-12)
            gates = (direction_gate(ray[u, :su, None, :, None, :], e) *
                     direction_gate(ray[v, None, :sv, None, :], -e))
            # Repulsive channels reward separation, using the complement of proximity.
            c[idx] = np.choose(kind[idx, None, None],
                [0., hp, contact(d, d0)*gates, charge_alignment(d),
                 rise(d, d0, d0+4.2), rise(d, 4.2, 10.)])
        require(np.min(c) >= -1e-14 and np.max(c) <= 1+1e-14, "alignment")
        c = np.clip(c, 0., 1.)
        far = ((kind == 4) | (kind == 5)).astype(float)
        # Identically isolated pairs have zero relative cost and cannot affect any turn.
        use = hpair | np.any((c != far[:, None, None]) & (scale[:, None, None] > 0),
                             axis=(1, 2, 3, 4))
        self.left, self.right, self.pair, self.c = l[use], r[use], pair[use], c[use]
        self.index = np.arange(len(self.left))
        self.scale, self.kind, self.far = scale[use], kind[use], far[use]
        self.offset = {}
        for settled in (False, True):
            baseline = isolated_energy(np.array([0., 1.]), high, settled)
            self.offset[settled] = self.scale*baseline[self.far.astype(int)] if signed else 0.
