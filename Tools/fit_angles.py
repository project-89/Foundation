"""Independent NumPy checks of backbone geometry and internal energy changes."""
import numpy as np


_IDEAL = np.deg2rad([111.2, 116.2, 121.7])


def _dot(a, b):
    return np.sum(a*b, axis=-1)


def angles(bb):
    """Pack bend offsets, phi, psi and omega in radians from N, CA, C, O rows."""
    bb = np.asarray(bb, dtype=np.float64)
    if bb.ndim != 3 or bb.shape[1:] != (4, 3) or not len(bb) or not np.isfinite(bb).all():
        raise ValueError("expected a finite, nonempty backbone of shape (n, 4, 3)")
    bond = np.diff(bb[:, :3].reshape(-1, 3), axis=0)
    normal = np.cross(bond[:-1], bond[1:])
    area = np.linalg.norm(normal, axis=1)
    if np.any(area == 0.):
        raise ValueError("undefined backbone plane")
    bend = np.arctan2(area, -_dot(bond[:-1], bond[1:])) - np.resize(_IDEAL, len(area))

    # Signed rotation between successive plane normals around the shared bond.
    axis = bond[1:-1]
    axis = axis / np.linalg.norm(axis, axis=1, keepdims=True)
    dihedral = np.arctan2(_dot(axis, np.cross(normal[:-1], normal[1:])),
                          _dot(normal[:-1], normal[1:]))
    phi, psi, omega = np.zeros((3, len(bb)))
    psi[:-1], omega[1:], phi[1:] = dihedral.reshape(-1, 3).T
    return np.concatenate((bend, phi, psi, omega))


# LP099 residue order ACDEFGHIKLMNPQRSTVWY.
_ALPHA = np.array([.45, -.10, -.15, .35, .15, -.35, .05, -.15, .25, .40,
                   .30, -.25, -.40, .30, .25, -.10, -.20, -.25, -.15, -.15])
_BETA = np.array([-.10, .20, -.15, -.15, .30, -.20, .05, .40, .00, .10,
                  .10, -.15, -.20, .00, .05, .05, .35, .45, .35, .35])


def _rama(aa, phi, psi):
    """Ramachandran cost of the interior residues, with separate Gly and Pro wells."""
    a, p, s = aa[1:-1], phi[1:-1], psi[1:-1]

    def well(k, p0, s0):
        return np.exp(k*(np.cos(p-p0) + np.cos(s-s0) - 2.))

    z = (.05 + np.exp(_ALPHA[a])*well(2.2, -1.08, -.75)
         + np.exp(_BETA[a])*well(1.6, -2.23, 2.36) + .55*well(1.6, -1.26, 2.48))
    gly = a == 5
    z[gly] = (.15 + well(1.2, -1.15, -.70) + well(1.2, 1.15, .70)
              + .8*well(1., -2.40, 2.40))[gly]
    pro = a == 12
    offsets = s[pro, None] - np.deg2rad([-40., 145.])
    z[pro] = .05 + np.exp(1.5*(np.cos(offsets)-1.)).sum(axis=1)
    restraint = 18.*(1.-np.cos(p[pro]+np.deg2rad(63.))).sum()
    return restraint - 1.1*np.log(z).sum()


def _internal(aa, x, springs):
    m = 3*len(aa)-2
    phi, psi, omega = x[m:].reshape(3, -1)
    bend = .5*np.dot(np.resize(springs, m), x[:m]**2)
    peptide = (49.768291/2.)*(1.+np.cos(omega[1:])).sum()
    return bend + peptide + _rama(aa, phi, psi)


def _lengths(bb):
    # Per residue N-CA, CA-C and C-O, then the inter-residue C-N links.
    local = np.linalg.norm(np.diff(bb, axis=1), axis=2)
    links = np.linalg.norm(bb[1:, 0]-bb[:-1, 2], axis=1)
    return np.concatenate((local.ravel(), links))


def check(aa, t, r, springs):
    """Compare reported angles and energy change with both measured backbones."""
    aa = np.asarray(aa)
    springs = np.asarray(springs, float)
    before, after = (np.asarray(row["bb"], float) for row in (t, r))
    initial, final = angles(before), angles(after)
    reported = np.asarray(r["angles"], float)
    if (aa.shape != (len(before),) or np.any((aa < 0) | (aa >= 20))
            or springs.shape != (3,) or initial.shape != final.shape
            or reported.shape != final.shape):
        raise ValueError("inconsistent backbone, residue, spring or angle inputs")

    error = final - reported
    phi, psi, omega = error[3*len(aa)-2:].reshape(3, -1)
    for active in (phi[1:], psi[:-1], omega[1:]):
        active[:] = np.arctan2(np.sin(active), np.cos(active))
    change = _internal(aa, final, springs) - _internal(aa, initial, springs)
    errors = dict(angle=float(np.max(abs(error))),
                  length=float(np.max(abs(_lengths(after)-_lengths(before)))),
                  internal=float(abs(change-r["internal"])))
    if not np.max(list(errors.values())) < 1.e-6:
        raise ValueError(f"backbone mismatch {errors}")
    return errors
