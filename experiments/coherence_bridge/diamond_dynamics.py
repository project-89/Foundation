"""CB-003 finite diamond torus with inertial phases and evolving CLR bonds.

Independent real-space implementation of the undamped inertial CLR equations
at eta_K = 1, r = 5. The optional supporting torque is fixed in the laboratory
frame. No mode decomposition enters the graph, vector field or linearization.
"""

import numpy as np
from scipy.special import i0e, i1e


def graph(L):
    """Return site positions, incidence D and physical A-to-B bond vectors.

    Sites are all A then all B in C-order primitive cells. Each row of D
    measures theta_A - theta_B. Periodic images retain distinct links even
    for small quotients (L >= 3 preserves the diamond lattice's girth).
    """
    if L < 1:
        raise ValueError("L must be positive")
    primitive = np.array([[0., 2., 2.], [2., 0., 2.], [2., 2., 0.]])
    basis = np.ones(3)
    shape = (L, L, L)
    cells = np.indices(shape).reshape(3, -1).T
    positions = cells @ primitive
    coordinates = np.vstack((positions, positions + basis))

    # For each A, take the B in its cell and the B one cell back along
    # each primitive axis. Roll only the site labels across periodic seams.
    count = L**3
    b = np.arange(count, 2 * count).reshape(shape)
    neighbors = np.stack([b] + [np.roll(b, 1, axis=i) for i in range(3)], axis=-1)
    incidence = np.zeros((4 * count, 2 * count))
    rows = np.arange(4 * count)
    incidence[rows, rows // 4] = 1
    incidence[rows, neighbors.ravel()] = -1
    displacement = np.tile(np.vstack((basis, basis - primitive)), (count, 1))
    return coordinates, incidence, displacement


def rhs(y, incidence, external, inertia):
    """Derivative of [theta, velocity, K] with external torque per site."""
    n = incidence.shape[1]
    theta, velocity, coupling = np.split(y, [n, 2 * n])
    strain = incidence @ theta
    torque = incidence.T @ (coupling * np.sin(strain))
    acceleration = (external - torque) / inertia
    ratio = i1e(coupling) / i0e(coupling)
    drift = np.cos(strain) * ratio - 0.4 * coupling
    return np.concatenate((velocity, acceleration, drift))


def jacobian(y, incidence, inertia):
    """Full real Jacobian by fourth-order centered differences of the RHS.

    A state-independent supporting torque cancels in all differences. The
    outer stencil points stay at least half a coupling away from K = 0.
    """
    state = np.asarray(y, dtype=float)
    first_bond = 2 * incidence.shape[1]
    if np.any(state[first_bond:] <= 0):
        raise ValueError("Centered linearization requires positive couplings")
    matrix = np.empty((state.size, state.size))
    def difference(step):
        return (rhs(state + step, incidence, 0., inertia)
                - rhs(state - step, incidence, 0., inertia))

    step = np.zeros_like(state)
    for j in range(state.size):
        h = 2.0**-11
        if j >= first_bond:
            h = min(h, state[j] / 4)
        step[j] = h
        matrix[:, j] = (8 * difference(step) - difference(2 * step)) / (12 * h)
        step[j] = 0.
    return matrix
