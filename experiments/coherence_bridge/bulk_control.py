"""CB-003 positive control with an additional inertial diamond layer.

The impulse and readout act only on the base. The extra layer and its
vertical bonds have independent, evolving K with CLR parameter r = 7.
"""

import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import brentq
from scipy.special import i0e, i1e

import diamond_dynamics as dynamics


def measure(inertia):
    """Project the supported two-layer finite-difference generator at L = 3.

    Coordinates are staggered theta_1, theta_2, v_1, v_2, then uniform K_1,
    K_2 and staggered vertical K. Staggered amplitudes multiply +1 on A and
    -1 on B. Each horizontal K amplitude is its layer's bond mean.
    """
    alpha = np.pi / 12

    def equilibrium(r):
        def drift(k):
            return np.cos(alpha) * i1e(k) / i0e(k) - 2 * k / r

        return brentq(drift, 1e-8, r / 2, xtol=1e-14)

    k5, k7 = equilibrium(5), equilibrium(7)
    _, layer, _ = dynamics.graph(3)
    m, n = layer.shape
    sign = np.repeat([1., -1.], n // 2)
    vertical = np.hstack((np.eye(n), -np.eye(n)))
    incidence = np.vstack((block_diag(layer, layer), vertical))
    theta = np.r_[alpha + sign * alpha / 2, sign * alpha / 2]
    coupling = np.repeat([k5, k7], [m, m + n])
    state = np.r_[theta, np.zeros(2 * n), coupling]
    # Each site has four in-plane bonds and one vertical bond. Prescribe
    # torques once from the intended background, independent of perturbations.
    external = np.sin(alpha) * np.r_[4 * k5 * sign + k7, 4 * k7 * sign - k7]
    residual = dynamics.rhs(state, incidence, external, inertia)
    jac = dynamics.jacobian(state, incidence, inertia)

    # The only r dependence in the RHS is the linear cost -2 K/r.
    r7 = np.arange(4 * n + m, state.size)
    shift = 2 / 5 - 2 / 7
    residual[r7] += shift * state[r7]
    jac[r7, r7] += shift

    staggered = sign[:, None]
    uniform = np.ones((m, 1))
    basis = block_diag(staggered, staggered, staggered, staggered,
                       uniform, uniform, staggered)
    action = jac @ basis
    # The columns have disjoint support and different squared lengths.
    generator = (basis.T @ action) / np.sum(basis**2, axis=0)[:, None]
    return dict(inertia=float(inertia), alpha=float(alpha), k5=float(k5), k7=float(k7),
                generator=generator.tolist(), source=[0, 0, 1, 0, 0, 0, 0],
                output=[0, 0, 0, 0, 1, 0, 0],
                equilibrium_error=float(np.max(np.abs(residual))),
                invariance_error=float(np.max(np.abs(action - basis @ generator))),
                strain_error=float(np.max(np.abs(incidence @ theta - alpha))))


def summarize(raw):
    """Recover positive-frequency poles and absolute impulse-response residues."""
    generator = np.asarray(raw["generator"], dtype=float)
    roots, modes = np.linalg.eig(generator)
    # For C (z I - J)^(-1) b, each residue is (C V)_i (V^(-1) b)_i.
    residues = (raw["output"] @ modes) * np.linalg.solve(modes, raw["source"])
    poles = [dict(real=float(z.real), imag=float(z.imag), residue=float(abs(a)))
             for z, a in zip(roots, residues) if z.imag > 0]
    poles.sort(key=lambda pole: pole["imag"])
    separation = poles[1]["imag"] - poles[0]["imag"] if len(poles) == 2 else 0.
    max_real = float(np.max(roots.real))
    stable = max_real < 0
    errors = {key: raw[key] for key in ("equilibrium_error", "invariance_error", "strain_error")}
    passed = (stable and len(poles) == 2 and separation > 1e-3
              and all(p["residue"] > 1e-6 for p in poles)
              and all(error < 1e-8 for error in errors.values()))
    return dict(passed=passed, stable=stable, max_real=max_real, poles=poles,
                separation=separation, **errors)
