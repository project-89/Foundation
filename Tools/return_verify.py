"""Independent checks of the return experiment's four successive backbone moves."""
import numpy as np
from scipy.spatial.transform import Rotation

import funnel_contacts
from centered_contact import require
from fit_angles import _internal, _lengths, angles
from tip_coarse import C, CA, N, O


def _windows(aa, motion):
    """Reconstruct eligible directions and the common number of probes per turn."""
    interior = range(1, len(aa)-1)

    def pivots(widths):
        return [(i, i+w) for w in widths for i in interior
                if i+w in interior and aa[i] != 12 and aa[i+w] != 12]

    single = [(i, axis) for i in interior for axis in (-1, -2) if axis == -2 or aa[i] != 12]
    lists = (pivots((2,)), pivots((4, 8, 12)), single)
    return lists[motion-2], min(map(len, lists))


def _replay(bb, i, j, theta):
    """Rotate the open interval between anchors or the tail after a phi/psi bond."""
    out = bb.copy()
    if j > 0:
        origin, end = bb[i, CA], bb[j, CA]
        atoms = out.reshape(-1, 3)[4*i+C:4*j+CA]
    else:
        left, right, first = (N, CA, C) if j == -1 else (CA, C, O)
        origin, end = bb[i, left], bb[i, right]
        atoms = out.reshape(-1, 3)[4*i+first:]
    axis = end-origin
    rotation = Rotation.from_rotvec(theta*axis/np.linalg.norm(axis))
    atoms[:] = rotation.apply(atoms-origin) + origin
    if j < 0:
        # The open chain mover restores the centroid of all CA coordinates.
        out += (bb[:, CA]-out[:, CA]).mean(axis=0)
    return out


def verify(aa, t, r, motion, springs, *, endpoint=funnel_contacts.verify):
    """Recompute intermediate geometry and check the ledger against the descent trace."""
    aa, springs = np.asarray(aa), np.asarray(springs, float)
    n, m = len(aa), 3*len(aa)-2
    errors = endpoint(aa, t, r, 3, springs)
    ledger, steps, trace = (np.asarray(r[k], float) for k in ("moves", "steps", "trace"))
    require(motion in (1, 2, 3, 4) and ledger.shape == (4, 12+12*n) and
            steps.shape == (4, 3) and trace.shape == (97,) and
            all(np.isfinite(v).all() for v in (ledger, steps, trace)), "motion ledger layout")

    def record(key, residual):
        error = float(np.max(np.abs(residual)))
        require(error < 1.e-6, f"motion {key} mismatch {error}")
        errors[key] = max(errors.get(key, 0.), error)

    # At sweeps 3, 11, 19 and 27 the move sits between packing and field updates.
    energy = trace[1:].reshape(32, 3)[3::8, :2]
    parts = ledger[:, 4:12].reshape(4, 2, 4)
    record("ledger_total", parts.sum(axis=2)-energy)
    record("step_gain", energy[:, 0]-energy[:, 1]-steps[:, 2])
    record("trace_end", trace[-1]-sum(r[k] for k in ("clash", "polar", "internal", "lag")))

    bb = np.asarray(t["bb"], float)
    initial = current = angles(bb)
    lengths, ref = _lengths(bb), _internal(aa, initial, springs)
    limits = np.deg2rad(np.repeat([1., 3., 2.], [m, 2*n, n]))
    bends = np.maximum(np.deg2rad(8.), abs(initial[:m]))
    omega = slice(m+2*n+1, None)
    # Keep the same trans center on the unwrapped branch of each starting omega.
    center = np.pi + 2*np.pi*np.rint((initial[omega]-np.pi)/(2*np.pi))
    caps = np.maximum(np.deg2rad(15.), abs(initial[omega]-center))
    if motion != 1:
        options, count = _windows(aa, motion)
        require(count > 0, "no common motion probes")
    change = 0.
    for slot, row in enumerate(ledger):
        after = row[12:].reshape(n, 4, 3)
        attempts, peak, gain = steps[slot]
        moved = gain > 0.
        require(attempts in range(11) and 0. <= peak <= .4 and gain >= 0. and
                (attempts >= 1 if moved else attempts in (0, 10)), "line search receipt")
        record("step_peak", np.linalg.norm(after-bb, axis=-1).max()-peak)
        record("step_length", _lengths(after)-lengths)
        if not moved:
            record("rejected_step", after-bb)

        # Reconstruct the continuous branch even when a torsion has crossed ±pi.
        delta = angles(after)-current
        delta[m:] = np.arctan2(np.sin(delta[m:]), np.cos(delta[m:]))
        current = current+delta
        require(np.all(abs(delta) <= limits+1.e-9) and np.all(abs(current[:m]) <= bends+1.e-9)
                and np.all(abs(current[omega]-center) <= caps+1.e-9), "angular movement limits")
        previous, change = change, _internal(aa, current, springs)-ref
        record("step_internal", parts[slot, :, 2]-[previous, change])

        if motion != 1:
            i, j, theta, probes = row[:4]
            sample = [options[(8*k+2*slot+1)*len(options)//(8*count)] for k in range(count)]
            require(probes == count and ((i, j) in sample if attempts else (i, j) == (-1, -1))
                    and (theta != 0.) == moved, "selected motion")
            if moved:
                i, j = int(i), int(j)
                record("replay", _replay(bb, i, j, theta)-after)
                # A crank changes only two CA openings and their phi/psi angles.
                # An open-chain rotation changes just the declared torsion.
                residual = delta.copy()
                if j > 0:
                    for k in (i, j):
                        residual[[3*k, m+k, m+n+k]] = 0.
                else:
                    residual[m+i+(n if j == -2 else 0)] -= theta
                record("step_angle", residual)
        bb = after
    record("last_frame", bb-r["bb"])
    record("last_angles", current-r["angles"])
    return errors
