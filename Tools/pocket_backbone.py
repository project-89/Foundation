"""Backbone-only counterfactuals. Coordinates are rows, all angles are radians."""

import numpy as np

# LP099 forward kernel, in N→CA→C→N and N–CA–C, CA–C–N, C–N–CA order.
LENGTH = (1.458, 1.525, 1.329)
ANGLE = np.deg2rad([111.2, 116.2, 121.7])
CO_LENGTH = 1.231
CACO_ANGLE = np.deg2rad(120.8)


def _unit(a):
    size = np.linalg.norm(a, axis=-1, keepdims=True)
    if not np.all(size > 1e-10):
        raise ValueError("degenerate backbone frame")
    return a / size


def backbone_frame(bb):
    """Right-handed unit rows at CA. x points to C, z ∝ (CA−N)×(C−CA).

    A row vector in this frame maps to world coordinates by right multiplication
    by the returned matrix. A local point additionally needs its CA origin.
    """
    n, ca, c = bb[:, 0], bb[:, 1], bb[:, 2]
    x = _unit(c - ca)
    z = _unit(np.cross(ca - n, x))
    return np.stack((x, np.cross(z, x), z), axis=1)


def fit(moving_bb, ref_bb):
    """Apply the proper CA least-squares rigid motion to every moving atom."""
    mobile, ref = moving_bb[:, 1], ref_bb[:, 1]
    a, b = mobile.mean(axis=0), ref.mean(axis=0)
    u, _, vt = np.linalg.svd((mobile - a).T @ (ref - b))
    if np.linalg.det(u @ vt) < 0:
        u[:, -1] *= -1
    return (moving_bb - a) @ (u @ vt) + b


def _directions(u, normal, torsion, ideal):
    """Propagate tangent frames for successive bonds with a local bend and twist."""
    if ideal:
        bend = np.pi - np.resize(ANGLE, len(torsion))
    else:
        bend = np.arctan2(np.linalg.norm(normal, axis=1), (u[:-1] * u[1:]).sum(axis=1))
    a, b = np.cos(bend), np.sin(bend)
    c, s = np.cos(torsion), np.sin(torsion)
    # First twist y,z around x, then bend x toward the twisted y.
    turns = np.array([[a, b*c, b*s], [-b, a*c, a*s], [np.zeros_like(c), -s, c]])
    z = _unit(normal[0])
    frame = np.array([u[0], np.cross(z, u[0]), z])
    direction = np.empty_like(u)
    direction[0] = u[0]
    for i, turn in enumerate(turns.transpose(2, 0, 1), 1):
        frame = turn @ frame
        direction[i] = frame[0]
    return direction


def rebuild(bb, *, lengths=False, angles=False, trans=False, oxygen=False, terminal_psi=0.):
    """Change chosen internal coordinates of a chain with rows [N, CA, C, O].

    Keep N0, the initial N→CA direction and initial plane fixed. Switches replace
    main-chain lengths, main-chain angles, omega, and O placement independently.
    Phi and psi are retained. With oxygen=False transport the measured C→O vector
    in the residue frame, preserving its bond length, angle and local torsion.
    Ideal O uses psi+π. Terminal psi is undefined from the main chain alone.
    The LP099 extracted reference uses zero, while archived candidates can pass
    the terminal value of their own saved torsion array.
    """
    bb = np.asarray(bb, dtype=np.float64)
    if bb.ndim != 3 or bb.shape[1:] != (4, 3) or not len(bb) or not np.isfinite(bb).all():
        raise ValueError("expected finite backbone coordinates with shape (n, 4, 3)")
    result = bb.copy()
    path = bb[:, :3].reshape(-1, 3)
    bonds = np.diff(path, axis=0)
    u = _unit(bonds)
    normal = np.cross(u[:-1], u[1:])
    z = _unit(normal)
    y = np.cross(z, u[1:])
    # First bend defines the plane. Subsequent twists are psi, omega, phi in turn.
    twist = np.zeros(len(normal))
    twist[1:] = np.arctan2((u[2:] * z[:-1]).sum(axis=1), (u[2:] * y[:-1]).sum(axis=1))
    if trans:
        twist[2::3] = np.pi
    if lengths or angles or trans:
        size = np.resize(LENGTH, len(u)) if lengths else np.linalg.norm(bonds, axis=1)
        direction = _directions(u, normal, twist, angles) if angles or trans else u
        main = np.vstack((path[0], path[0] + np.cumsum(size[:, None] * direction, axis=0)))
        result[:, :3] = main.reshape(-1, 3, 3)
    if oxygen:
        azimuth = np.r_[twist[1::3], terminal_psi] + np.pi
        local = CO_LENGTH * np.column_stack((
            np.full(len(bb), -np.cos(CACO_ANGLE)),
            np.sin(CACO_ANGLE) * np.cos(azimuth),
            np.sin(CACO_ANGLE) * np.sin(azimuth)))
    elif lengths or angles or trans:
        local = np.einsum("nij,nj->ni", backbone_frame(bb), bb[:, 3] - bb[:, 2])
    else:
        return result
    result[:, 3] = result[:, 2] + np.einsum("ni,nij->nj", local, backbone_frame(result))
    return result
