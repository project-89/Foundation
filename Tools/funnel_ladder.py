"""Matched perturbations of a measured N, CA, C, O chain, in angstroms.

Each independent PCG64 draw fixes one signed ray in torsion space. Keep the
first eight draws reaching 9 A on a 1-degree grid up to 90 degrees. Eligibility
therefore conditions on reachability, not on any score. Narrow excursions
between grid points can be missed. No contacts, side chains, steric vetoes
or energy evaluations enter the scan. These are geometric perturbations,
not samples from an equilibrium ensemble. Inference should keep a whole
path together and distinguish paths from independent protein targets.
"""
import numpy as np


GOALS = (1., 2., 3., 4.5, 6.5, 9.)
PATHS = 8
_SCAN = np.deg2rad(np.arange(91))
_MAX_ATTEMPTS = 128


def _rmsd(bb, reference):
    """Batch proper Kabsch fits, using CA atoms only."""
    x, y = bb[:, :, 1], reference[:, 1]
    x = x - x.mean(axis=1, keepdims=True)
    y = y - y.mean(axis=0)
    u, _, vt = np.linalg.svd(x.swapaxes(1, 2) @ y)
    u[np.linalg.det(u @ vt) < 0., :, -1] *= -1.
    delta = x @ (u @ vt) - y
    return np.linalg.norm(delta, axis=(1, 2)) / np.sqrt(len(y))


def _moved(bb, direction, scales):
    """Rotate distal atoms in reverse hinge order, as in fit_hinges.hpp."""
    axes = np.diff(bb[:, :3], axis=1).reshape(-1, 3)
    axes /= np.linalg.norm(axes, axis=1, keepdims=True)
    # For row vectors, v @ skew = axis cross v.
    skew = np.cross(axes[:, None], np.eye(3))
    angle = (scales[:, None] * direction.ravel())[:, :, None, None]
    rotation = np.eye(3) + np.sin(angle)*skew + (1. - np.cos(angle))*(skew @ skew)
    x = np.broadcast_to(bb.reshape(-1, 3), (len(scales), 4*len(bb), 3)).copy()
    for j in reversed(range(2*len(bb))):
        i, psi = divmod(j, 2)
        pivot = bb[i, 1 + psi]
        # Phi starts at C, psi at O, which must move with the next N.
        tail = x[:, 4*i + 2 + psi:]
        tail[:] = (tail - pivot) @ rotation[:, j] + pivot
    x = x.reshape(len(scales), *bb.shape)
    x += (bb[:, 1] - x[:, :, 1]).mean(axis=1)[:, None, None]
    return x


def ladder(aa, bb):
    """Return (path-major rows, all attempts), using zero-based IDs.

    Seeds depend only on chain length (unique here) and attempt. Each phi
    and psi gets an independent U[-1, 1] coefficient times scale in radians,
    except undefined terminal torsions and the ring-constrained proline phi.
    The caller must report an incomplete ladder if the attempt cap is hit.
    """
    aa, bb = np.asarray(aa), np.asarray(bb, dtype=float)
    if (aa.ndim != 1 or len(aa) < 2 or bb.shape != (len(aa), 4, 3)
            or not np.isfinite(bb).all() or not np.issubdtype(aa.dtype, np.integer)
            or np.any((aa < 0) | (aa >= 20))
            or np.any(np.linalg.norm(np.diff(bb[:, :3], axis=1), axis=2) == 0.)):
        raise ValueError("expected integer residues and finite, nondegenerate backbone")
    rows, attempts = [], []
    path = 0
    for attempt in range(_MAX_ATTEMPTS):
        seed = 89000000 + 1000*len(aa) + attempt
        rng = np.random.Generator(np.random.PCG64(seed))
        direction = rng.uniform(-1., 1., (len(aa), 2))
        direction[0, 0] = direction[-1, 1] = 0.
        direction[aa == 12, 0] = 0.
        scan = _rmsd(_moved(bb, direction, _SCAN), bb)
        peak = float(scan.max())
        eligible = peak >= GOALS[-1]
        attempts.append(dict(attempt=attempt, path=path if eligible else None,
                             seed=seed, max_scan_rmsd=peak, eligible=eligible))
        if not eligible:
            continue

        # First sampled upcrossing per level. Retain the below/above
        # bracket even when RMSD is nonmonotone along the ray.
        first = np.argmax(scan[:, None] >= GOALS, axis=0)
        lo, hi = _SCAN[first - 1], _SCAN[first]
        for _ in range(32):
            mid = (lo + hi) / 2.
            below = _rmsd(_moved(bb, direction, mid), bb) < GOALS
            lo[below], hi[~below] = mid[below], mid[~below]
        scales = (lo + hi) / 2.
        moved = _moved(bb, direction, scales)
        actual = _rmsd(moved, bb)
        if not (np.max(abs(actual - GOALS)) < 1.e-6 and np.all(np.diff(scales) > 0.)):
            raise ValueError("unresolved RMSD crossing")
        for goal, dist, chain, scale in zip(GOALS, actual, moved, scales, strict=True):
            rows.append(dict(path=path, goal=goal, actual=float(dist), bb=chain.tolist(),
                             scale=float(scale), attempt=attempt))
        path += 1
        if path == PATHS:
            break
    return rows, attempts
