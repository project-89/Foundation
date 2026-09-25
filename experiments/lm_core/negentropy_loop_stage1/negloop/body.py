"""Batched overdamped-Langevin phase body on the torus with first-law bookkeeping.

ENERGY (k_B = 1, all pair sums over unordered pairs i < j):

    E(phi) = - sum_{i<j} K_ij cos(phi_i - phi_j)            (K symmetric, zero diagonal)
             - sum_{i<j} L_ij sin(phi_i - phi_j)            (L antisymmetric; optional)
             - sum_{i<j} J_ij cos 2(phi_i - phi_j)          (J symmetric; optional, OFF by default)
             - sum_i Re( conj(h_i) e^{i phi_i} )             (complex bias field; optional)
             - sum_i hz_i cos(phi_i - xz_i)                  (soft Zeeman clamp; optional, per chain)

  * L_ij sin(phi_i - phi_j) = L_ij cos(phi_i - phi_j - pi/2): a bond through a quarter-period
    phase shifter. K and L together are the complex coupling M = K - iL (Hermitian), i.e. the
    directional-unit Boltzmann machine parametrisation (Zemel, Williams & Mozer 1992/1995).
  * The bias h_i = hc_i + i hs_i is exactly a pair of couplings (hc_i, hs_i) to two reference
    oscillators permanently clamped at phase 0 and pi/2.

  Complex form used for speed (z = e^{i phi}):  E_pair = -1/2 Re sum_ij M_ij z_i conj(z_j),
  dE/dphi_k = Im( z_k * y_k ) with y = conj(z) @ M^T;  bias: dE/dphi_k = Im( conj(h_k) z_k ).

DYNAMICS (free coords only):  phi_{n+1} = phi_n - grad E(phi_n) dt + sqrt(2 T dt) xi_n.
  Clamped coords: no drift, no noise, no heat (as in sigma_dot_instrument.langevin_segment).

HEAT (Sekimoto, Stratonovich MIDPOINT rule, ported from langevin_segment):
    dQ_n = - grad E( phi_n + dphi_n / 2 ) . dphi_n      (Q > 0 = into the bath)
  Clamped coords have dphi = 0 and contribute nothing.

WORK: parameter changes and clamp/data injections happen between steps, at fixed phases:
    W_param = U(phi; params_new) - U(phi; params_old)
    W_clamp = U(phi_after_injection) - U(phi_before)            (params fixed)
  First law per chain: dU = W - Q, closure residual r = dU - W + Q = O(dt) per unit time.
"""

from __future__ import annotations

import numpy as np

from .api import ThermoLedger

TWO_PI = 2.0 * np.pi


def wrap(x):
    """Wrap angles to [-pi, pi)."""
    return (np.asarray(x) + np.pi) % TWO_PI - np.pi


# ---------------------------------------------------------------------------
# Parameters
# ---------------------------------------------------------------------------


def init_params(n: int, rng, coupling: str = "complex", bias: bool = True,
                second_harmonic: bool = False, init_scale: float = 0.1) -> dict:
    """Small random symmetric couplings; zero biases.

    coupling: 'real' -> K only (the literal cos-coherence rule);
              'complex' -> K and L (cos and quarter-period-shifted cos bonds).
    """
    def sym(a):
        a = np.triu(a, 1)
        return a + a.T

    def asym(a):
        a = np.triu(a, 1)
        return a - a.T

    p = {"K": sym(init_scale * rng.standard_normal((n, n)))}
    p["L"] = asym(init_scale * rng.standard_normal((n, n))) if coupling == "complex" else None
    p["J"] = np.zeros((n, n)) if second_harmonic else None
    p["h"] = np.zeros(n, dtype=complex) if bias else None
    return p


def copy_params(p: dict) -> dict:
    return {k: (None if v is None else np.array(v, copy=True)) for k, v in p.items()}


def params_M(p: dict) -> np.ndarray:
    """Complex Hermitian coupling M = K - i L (or real K)."""
    if p.get("L") is None:
        return p["K"]
    return p["K"] - 1j * p["L"]


def n_param_count(p: dict) -> int:
    n = p["K"].shape[0]
    npair = n * (n - 1) // 2
    c = npair
    if p.get("L") is not None:
        c += npair
    if p.get("J") is not None:
        c += npair
    if p.get("h") is not None:
        c += 2 * n
    return c


# ---------------------------------------------------------------------------
# Energy and gradient (batched: theta (B, N))
# ---------------------------------------------------------------------------


class EnergyModel:
    """Energy / gradient evaluator for fixed parameters (precomputes M^T)."""

    def __init__(self, p: dict, zeeman_field: np.ndarray | None = None):
        self.p = p
        M = params_M(p)
        self.MT = np.ascontiguousarray(M.T)
        self.J = p.get("J")
        self.h = p.get("h")
        self.hconj = None if self.h is None else np.conj(self.h)
        self.zf = zeeman_field                     # (B, N) complex or None
        self.zfconj = None if zeeman_field is None else np.conj(zeeman_field)

    def grad_z(self, z: np.ndarray) -> np.ndarray:
        """dE/dphi given z = exp(i phi); (B, N) real."""
        y = np.conj(z) @ self.MT
        g = (z * y).imag
        if self.J is not None:
            w = z * z
            g = g + 2.0 * (w * (np.conj(w) @ self.J.T)).imag
        if self.hconj is not None:
            g = g + (self.hconj * z).imag
        if self.zfconj is not None:
            g = g + (self.zfconj * z).imag
        return g

    def grad(self, theta: np.ndarray) -> np.ndarray:
        return self.grad_z(np.exp(1j * theta))

    def energy_z(self, z: np.ndarray) -> np.ndarray:
        y = np.conj(z) @ self.MT
        e = -0.5 * np.sum((z * y).real, axis=-1)
        if self.J is not None:
            w = z * z
            e = e - 0.5 * np.sum((w * (np.conj(w) @ self.J.T)).real, axis=-1)
        if self.hconj is not None:
            e = e - np.sum((self.hconj * z).real, axis=-1)
        if self.zfconj is not None:
            e = e - np.sum((self.zfconj * z).real, axis=-1)
        return e

    def energy(self, theta: np.ndarray) -> np.ndarray:
        return self.energy_z(np.exp(1j * theta))


def energy_direct(theta: np.ndarray, p: dict) -> np.ndarray:
    """Slow, explicit reference implementation of E (used only by tests)."""
    theta = np.atleast_2d(theta)
    d = theta[:, :, None] - theta[:, None, :]
    iu = np.triu_indices(theta.shape[1], 1)
    e = -np.sum(p["K"][iu] * np.cos(d[:, iu[0], iu[1]]), axis=1)
    if p.get("L") is not None:
        e -= np.sum(p["L"][iu] * np.sin(d[:, iu[0], iu[1]]), axis=1)
    if p.get("J") is not None:
        e -= np.sum(p["J"][iu] * np.cos(2 * d[:, iu[0], iu[1]]), axis=1)
    if p.get("h") is not None:
        e -= np.sum(p["h"].real * np.cos(theta) + p["h"].imag * np.sin(theta), axis=1)
    return e


# ---------------------------------------------------------------------------
# The body
# ---------------------------------------------------------------------------


class PhaseBody:
    """B chains of an N-oscillator body with per-(chain, coord) clamp mask and a ledger.

    Every mutating operation books its energy change:
      run()            -> heat (midpoint rule), steps
      set_params()     -> W_param (at fixed phases)
      inject()         -> W_clamp (clamped coords set to new data values, params fixed)
      set_zeeman()     -> W_clamp (soft-clamp field / target change at fixed phases)
      set_clamp_mask() -> no energy change (mask is not part of U)
    and then reports the directly measured total energy to the ledger.
    """

    def __init__(self, n: int, n_chains: int, T: float, dt: float, params: dict, rng,
                 theta0: np.ndarray | None = None, clamp_mask: np.ndarray | None = None,
                 ledger: ThermoLedger | None = None):
        self.n = int(n)
        self.B = int(n_chains)
        self.T = float(T)
        self.dt = float(dt)
        self.rng = rng
        self.params = copy_params(params)
        self.zf = None                                   # soft Zeeman complex field (B, N)
        self.model = EnergyModel(self.params, self.zf)
        if theta0 is None:
            theta0 = rng.uniform(-np.pi, np.pi, size=(self.B, self.n))
        self.theta = wrap(np.array(theta0, dtype=float).reshape(self.B, self.n))
        self.free = np.ones((self.B, self.n))
        if clamp_mask is not None:
            self.set_clamp_mask(clamp_mask)
        self.ledger = ledger
        if ledger is not None:
            ledger.open(self.total_energy())
        # per-chain first-law accounts (same bookings as the ledger, not summed over chains)
        self.chain_U_ref = self.energies()
        self.chain_Q = np.zeros(self.B)
        self.chain_W_param = np.zeros(self.B)
        self.chain_W_clamp = np.zeros(self.B)

    # -- energy ---------------------------------------------------------------
    def energies(self, theta: np.ndarray | None = None) -> np.ndarray:
        return self.model.energy(self.theta if theta is None else theta)

    def total_energy(self) -> float:
        return float(np.sum(self.energies()))

    def chain_closure(self) -> np.ndarray:
        """Per-chain residual r_b = (U_b now - U_b ref) - (W_param_b + W_clamp_b - Q_b)."""
        dU = self.energies() - self.chain_U_ref
        return dU - (self.chain_W_param + self.chain_W_clamp - self.chain_Q)

    def _sync(self):
        if self.ledger is not None:
            self.ledger.observe_energy(self.total_energy())

    # -- operations that do work ---------------------------------------------
    def set_params(self, new_params: dict) -> np.ndarray:
        """Quench the parameters at fixed phases; books W_param. Returns per-chain work."""
        U_old = self.energies()
        self.params = copy_params(new_params)
        self.model = EnergyModel(self.params, self.zf)
        U_new = self.energies()
        W = U_new - U_old
        self.chain_W_param += W
        if self.ledger is not None:
            self.ledger.add_param_work(np.sum(W))
            self._sync()
        return W

    def inject(self, rows, cols, values) -> np.ndarray:
        """Set theta[rows, cols] = values (data injection into clamped coords); books W_clamp."""
        rows = np.atleast_1d(np.asarray(rows))
        cols = np.atleast_1d(np.asarray(cols))
        U_old = self.energies()
        th = self.theta.copy()
        th[np.ix_(rows, cols)] = wrap(np.broadcast_to(values, (len(rows), len(cols))))
        self.theta = th
        U_new = self.energies()
        W = U_new - U_old
        self.chain_W_clamp += W
        if self.ledger is not None:
            self.ledger.add_clamp_work(np.sum(W))
            self._sync()
        return W

    def set_zeeman(self, strength, targets) -> np.ndarray:
        """Soft clamp: field hz * exp(i x) on each (chain, coord). strength 0 disables.

        Changing the field or its targets at fixed phases is booked as W_clamp.
        """
        U_old = self.energies()
        hz = np.broadcast_to(np.asarray(strength, dtype=float), (self.B, self.n))
        xz = np.broadcast_to(np.asarray(targets, dtype=float), (self.B, self.n))
        zf = hz * np.exp(1j * xz)
        self.zf = None if not np.any(hz) else np.array(zf)
        self.model = EnergyModel(self.params, self.zf)
        W = self.energies() - U_old
        self.chain_W_clamp += W
        if self.ledger is not None:
            self.ledger.add_clamp_work(np.sum(W))
            self._sync()
        return W

    def set_clamp_mask(self, clamp_mask) -> None:
        """clamp_mask bool, (N,) or (B, N); True = clamped (held fixed). No energy change."""
        cm = np.broadcast_to(np.asarray(clamp_mask, dtype=bool), (self.B, self.n))
        self.free = (~cm).astype(float)

    # -- dynamics ------------------------------------------------------------
    def run(self, n_steps: int, n_meas: int = 0, on_measure=None, tag: str = "run",
            ito_control: bool = False, row_tags: dict | None = None) -> dict:
        """n_steps of Euler-Maruyama at FIXED parameters, Sekimoto midpoint heat.

        on_measure(z) is called with z = exp(i theta) after each of the LAST n_meas steps.
        Returns per-chain arrays: Q (heat into bath), closure = dU + Q (no work inside a run),
        and Q_ito if requested (left-point scoring, wrong on purpose; a control).
        row_tags {tag: rows} splits the booked heat by chain group (default: all under `tag`).
        """
        B, dt, T = self.B, self.dt, self.T
        model = self.model
        free = self.free
        theta = self.theta.copy()
        z = np.exp(1j * theta)
        U0 = model.energy_z(z)
        Q = np.zeros(B)
        Q_ito = np.zeros(B) if ito_control else None
        noise_scale = np.sqrt(2.0 * T * dt) if T > 0 else 0.0
        all_free = bool(np.all(free == 1.0))
        rng = self.rng
        for step in range(n_steps):
            g = model.grad_z(z)
            if all_free:
                dth = -g * dt
                if T > 0:
                    dth += noise_scale * rng.standard_normal((B, self.n))
            else:
                dth = -g * dt * free
                if T > 0:
                    dth += noise_scale * rng.standard_normal((B, self.n)) * free
            gmid = model.grad(theta + 0.5 * dth)
            Q -= np.sum(gmid * dth, axis=1)
            if ito_control:
                Q_ito -= np.sum(g * dth, axis=1)
            theta = theta + dth
            z = np.exp(1j * theta)
            if on_measure is not None and step >= n_steps - n_meas:
                on_measure(z)
        U1 = model.energy_z(z)
        self.theta = wrap(theta)
        out = {"Q": Q, "closure": (U1 - U0) + Q, "dU": U1 - U0}
        self.chain_Q += Q
        if ito_control:
            out["Q_ito"] = Q_ito
        if self.ledger is not None:
            if row_tags:
                for t, rows in row_tags.items():
                    self.ledger.add_heat(np.sum(Q[rows]), t)
            else:
                self.ledger.add_heat(np.sum(Q), tag)
            self.ledger.add_steps(n_steps, B, dt)
            self.ledger.observe_energy(float(np.sum(U1)))
        return out


# ---------------------------------------------------------------------------
# Coherence accumulator (the local information set of every bond)
# ---------------------------------------------------------------------------


class CoherenceAccumulator:
    """Running sums of bond coherence over chosen rows of z = exp(i phi).

    C_ij = < z_i conj(z_j) >  (Re = cos(phi_i - phi_j), Im = sin(phi_i - phi_j))
    m_i  = < z_i >            (bias statistic: coherence with the reference oscillators)
    C2_ij = < w_i conj(w_j) >, w = z^2 (only if second harmonic is on)
    Optionally keeps per-row sums (for standard errors across independent chains).
    """

    def __init__(self, rows, n: int, second_harmonic: bool = False, per_row: bool = False):
        self.rows = np.asarray(rows)
        self.n = n
        self.sh = second_harmonic
        self.per_row = per_row
        self.C = np.zeros((n, n), dtype=complex)
        self.m = np.zeros(n, dtype=complex)
        self.C2 = np.zeros((n, n), dtype=complex) if second_harmonic else None
        self.count = 0              # number of (row, step) samples
        self.steps = 0
        if per_row:
            R = len(self.rows)
            self.C_rows = np.zeros((R, n, n), dtype=complex)
            self.m_rows = np.zeros((R, n), dtype=complex)

    def __call__(self, z: np.ndarray) -> None:
        zr = z[self.rows]
        self.C += zr.T @ np.conj(zr)
        self.m += zr.sum(0)
        if self.sh:
            w = zr * zr
            self.C2 += w.T @ np.conj(w)
        if self.per_row:
            self.C_rows += zr[:, :, None] * np.conj(zr[:, None, :])
            self.m_rows += zr
        self.count += len(self.rows)
        self.steps += 1

    def means(self) -> dict:
        c = max(self.count, 1)
        out = {"C": self.C / c, "m": self.m / c}
        if self.sh:
            out["C2"] = self.C2 / c
        if self.per_row:
            s = max(self.steps, 1)
            out["C_rows"] = self.C_rows / s
            out["m_rows"] = self.m_rows / s
        return out
