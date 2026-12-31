"""Independent finite-torus calibration of CB-001's static Bloch Hessian.

This is a single massive test species at finite q, without a Brillouin-zone
integrator or analytic vertices. It checks the response operator at a given
snapshot. The evolving couplings are supplied by the separate CLR calculation.
"""
from itertools import product
from math import fsum, pi

import numpy as np


def _torus(L, q):
    """Edges carry their actual displacement even across a periodic seam."""
    nn = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    nnn = np.array([[0, 2, 2], [0, 2, -2], [2, 0, 2], [2, 0, -2],
                    [2, 2, 0], [2, -2, 0]])
    basis = nn[0] - nn[1:]
    cells = np.array(list(product(range(L), repeat=3)))
    sites = np.vstack([cells @ basis, cells @ basis + nn[0]])
    edges = []
    for sub in (0, 1):
        for kind, d in enumerate(np.vstack([nn, nnn])):
            if sub and kind < 4:
                continue  # A to B only, each undirected nearest link once
            other = 1 if kind < 4 else sub
            offset = d - (other - sub) * nn[0]
            shift = np.rint(np.linalg.solve(basis.T, offset)).astype(int)
            assert np.array_equal(shift @ basis, offset)
            for i, cell in enumerate(cells):
                j = np.ravel_multi_index((cell + shift) % L, (L, L, L))
                a, b = sub * L**3 + i, other * L**3 + j
                edges.append((a, b, kind, 2 * sites[a, 2] + d[2]))
    a, b, kind, twice_z = np.asarray(edges).T
    assert len(edges) == 16 * L**3
    site_wave = np.cos(q * sites[:, 2])
    mid_wave = np.cos(q * twice_z / 2)
    return a, b, kind, site_wave, mid_wave


def _weights(kind, plus, cross):
    """Map exp(-h) to normalized bonds, following EXP-LP-016A, lines 136–165."""
    h = np.zeros((len(kind), 3, 3))
    h[:, 0, 0], h[:, 1, 1] = plus, -plus
    h[:, 0, 1] = h[:, 1, 0] = cross
    eigen, vec = np.linalg.eigh(h)
    tensor = (vec * np.exp(-eigen)[:, None, :]) @ vec.transpose(0, 2, 1)
    trace = tensor.trace(axis1=1, axis2=2) / 3
    weights = trace / 4
    for axis in range(3):
        shear = tensor[:, (axis + 1) % 3, (axis + 2) % 3]
        base = trace / 32 - (tensor[:, axis, axis] - trace) / 8
        for side in (0, 1):
            sel = kind == 4 + 2 * axis + side
            weights[sel] = base[sel] + (-1)**side * shear[sel] / 8
    return weights


def checks():
    """Return 2 Γ_AB/V, with Γ = Tr sqrt(H)/2. err is an absolute difference."""
    L, M = 3, 0.31
    q = pi / L
    a, b, kind, wave, mid = _torus(L, q)
    ends = (wave[a] + wave[b]) / 2
    flat = np.where(kind < 4, 1/4, 1/32)

    def row(A, B, p=1, beta=0, location="mid"):
        def action(ea, eb):
            fields = dict.fromkeys(("phi", "psi", "u", "plus", "cross"), 0.0)
            fields[A] += ea
            fields[B] += eb
            phi, psi, u = fields["phi"], fields["psi"], fields["u"]
            w = flat
            if fields["plus"] or fields["cross"]:
                w = _weights(kind, fields["plus"] * mid, fields["cross"] * mid)
            w = w * np.exp((phi - psi) * mid + u * (mid if location == "mid" else ends))
            lap = np.zeros((len(wave), len(wave)))
            for i, j, sign in ((a, a, 1), (b, b, 1), (a, b, -1), (b, a, -1)):
                np.add.at(lap, (i, j), sign * w)
            scale = np.exp(0.5 * (phi + 3 * psi - p * u) * wave)
            H = lap * np.outer(scale, scale)
            H[np.diag_indices_from(H)] += M**2 * np.exp((2 * phi + beta * u) * wave)
            eig = np.linalg.eigvalsh(H)
            assert eig.min() > 0
            return fsum(np.sqrt(eig)) / (16 * L**3)  # twice the action density

        def mixed(h):
            return fsum(s * t * action(s*h, t*h)
                        for s, t in product((-1, 1), repeat=2)) / (4*h*h)

        def richardson(h):
            return (4 * mixed(h/2) - mixed(h)) / 3

        coarse, fine = richardson(0.010), richardson(0.007)
        return dict(field_a=A, field_b=B, p=p, beta=beta, map=location,
                    L=L, M=M, ir=0, q=q, value=fine, err=abs(fine - coarse))

    rows = [row("u", field, p, beta, location)
            for p, beta in ((1, 0), (0, 0), (0, 1))
            for location in ("mid", "ends") for field in ("phi", "psi")]
    rows.extend(row(*pair) for pair in (("phi", "phi"), ("phi", "psi"),
                                        ("psi", "psi"), ("plus", "plus"), ("cross", "cross")))
    return rows


if __name__ == "__main__":
    import json
    print(json.dumps(checks(), indent=2, allow_nan=False))
