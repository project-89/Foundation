"""Arm C: the NON-PERIODIC twin. A Gaussian Boltzmann machine on R^D with the same local
contrast rule, Langevin sampling, heat ledger and parameter budget as A1.

EMBEDDING (why it is the fair twin). The oscillator energy of body.py is exactly bilinear in the
unit vectors u_i = (cos phi_i, sin phi_i):
    K_ij cos(phi_i - phi_j) + L_ij sin(phi_i - phi_j) = u_i^T [[K, -L], [L, K]]_ij u_j,
    Re(conj(h_i) e^{i phi_i}) = (Re h_i, Im h_i) . u_i.
So A1 is a bilinear ("Boltzmann machine") energy on the product of circles |u_i| = 1. The twin
keeps the data embedding exactly (visible coord i -> units (2i, 2i+1) = (cos x_i, sin x_i)) and
the bilinear form, and removes ONLY the periodic/compact constraint: the state is s in R^D, the
circle constraint is replaced by the quadratic confinement that makes a bilinear energy
normalisable,
    E(s) = 1/2 s^T P s - b^T s,   P = diag(d) - W   (W symmetric, zero diagonal),
    D = 2 n_vis + H,  H real-valued hidden units.
Each visible pair gets a general 2x2 coupling block (4 numbers; A1's is the constrained
rotation-scaling block, 2 numbers), so the twin's coupling family CONTAINS A1's bilinear form.
What it cannot do is what the circle does: a Gaussian is unimodal and its conditionals are
linear-Gaussian, while the circle constraint makes the oscillator's conditionals von Mises-like
and its marginals multimodal. That is exactly the "is periodicity doing work?" question.
A structural fact to keep in mind when reading results (not a bug): the visible marginal of a
Gaussian BM is Gaussian whatever H is, so hidden units add parameters but no capacity beyond a
full visible covariance.

PARAMETERS AND BUDGET. W (D(D-1)/2), b (D), and d on the 2 n_vis visible units; the hidden
diagonal is FIXED at d_hid = 1 (gauge: a hidden unit's scale is not identifiable, only
W_vh W_vh^T / d_h enters the visible marginal). Count = D(D-1)/2 + D + 2 n_vis. H is chosen so
the count is the closest to A1's count for the same (n_hid, coupling, bias, second_harmonic)
config (computed with body.n_param_count, so it follows A1 if A1 changes); cfg `n_hid` is
therefore the OSCILLATOR-equivalent size, `n_hid_real` overrides H. At the stage-1 grid
(complex, bias): n_hid 6/12/24 -> A1 156/342/930 params, twin H 4/13/30 -> 148/337/915
(-5.1% / -1.5% / -1.6%).

RULE (the same local contrast law, same sign conventions as A1: a parameter theta whose energy
term is -theta * phi(s) moves by eta(<phi>_clamped - <phi>_free) - eta lam theta):
    dW_ab = eta (<s_a s_b>_c - <s_a s_b>_f) - eta lam W_ab
    db_a  = eta (<s_a>_c     - <s_a>_f)     - eta lam b_a
    dd_a  = -(eta/2)(<s_a^2>_c - <s_a^2>_f)                 (visible units; no decay: decay of a
                                                             precision toward 0 is destabilising)
"clamped": visible units held at (cos x, sin x), hidden units thermalise (conditioning on data,
so this is the exact KL gradient for the Gaussian family too); "free": all units evolve.
Schedule identical to A1_replica: R clamped replicas + R persistent free chains, per sample
inject, n_burn + n_meas Euler-Maruyama steps at T, dt; statistics over the last n_meas steps;
update='window' or 'ema' as in A1.

SAFETY PROJECTION (non-local, like A1's clip; counted and reported): a Gaussian is normalisable
only if P is positive definite, and Euler-Maruyama is stable only if dt * lambda_max(P) < 2. The
local rule does not guarantee either. After each update: d_vis is clipped to [pd_floor, d_max],
and if lambda_min(P) < pd_floor or dt * lambda_max(P) > stiff_max, W is shrunk by the largest
factor alpha in [0, 1] that restores both (the feasible alpha set is an interval containing 0
because lambda_min / lambda_max of diag(d) - alpha W are concave / convex in alpha; bisection).
thermo() reports n_proj (how often it bound) and the extreme eigenvalues seen.

HEAT. GaussianBody below is the R^D analogue of body.PhaseBody (same booking contract: Sekimoto
midpoint heat per step, W_param at fixed state, W_clamp at data injection, per-chain accounts,
directly measured dU). It cannot reuse PhaseBody because PhaseBody's state is an angle (it
wraps, and its energy model is the oscillator's). For a quadratic E the midpoint rule is
EXACT: E(s + ds) - E(s) = grad E(s + ds/2) . ds, so the closure residual is zero to rounding
(test: tests/test_osc_baselines.py).

PREDICT. The shared protocol (sampling.PREDICT_PROTOCOL: 16 chains per item, 200 burn + 200
sampled Euler-Maruyama steps at the arm's T and dt, record every 10) with observed coords held at
(cos cue, sin cue). The model's prediction for a target coord is the distribution of the ANGLE
atan2(s_{2t+1}, s_{2t}) of its sampled embedding:
  estimator='rao_blackwell' (default, as for every energy arm): at each record, the exact 1-D
      conditional density of the target angle given every other unit. The conditional of the
      2-D target embedding is Gaussian N(mu, T P_tt^{-1}); the density of its angle is the
      (general, anisotropic) PROJECTED NORMAL, in closed form (projected_normal_logpdf):
        p(theta) = sqrt(det A)/(2 pi) exp(-mu^T A mu / 2) (1/a) [1 + k Phi(k)/phi(k)],
        A = P_tt / T, e = (cos theta, sin theta), a = e^T A e, k = e^T A mu / sqrt(a).
      No winding sum is needed: the angle of a point in R^2 is already on the circle.
  estimator='histogram': the literal "sample, map back with atan2, histogram" (cross-check).
  predict_mode='exact': no sampling; the target embedding's exact Gaussian posterior predictive
      (all other free units marginalised) pushed through the projected normal (cross-check).
Chains start from an exact draw of the model's conditional given the cue (init_predict=
'conditional', default): the Gaussian allows this in closed form, so soft modes (small
lambda_min(P)) cannot leave the 200-step burn-in unconverged. init_predict='naive' starts target
units on the unit circle at uniform angles and hidden units at N(0, 1), as the oscillator
protocol does. The RB and histogram estimators, the exact predictive and both inits are compared
in the tests. Predict-time sampling is never booked into the ledger.
"""

from __future__ import annotations

import numpy as np
from scipy.linalg import solve_discrete_lyapunov
from scipy.special import erfcx, log_ndtr, logsumexp

from ..api import Learner, ThermoLedger
from ..body import init_params, n_param_count
from ..metrics import wrap
from ..sampling import bin_grid, histogram_probs, protocol

LOG2PI = np.log(2.0 * np.pi)


# ---------------------------------------------------------------------------
# Budget
# ---------------------------------------------------------------------------


def a1_param_count(n_vis: int, n_hid: int, coupling: str = "complex", bias: bool = True,
                   second_harmonic: bool = False) -> int:
    p = init_params(n_vis + n_hid, np.random.default_rng(0), coupling=coupling, bias=bias,
                    second_harmonic=second_harmonic, init_scale=0.0)
    return n_param_count(p)


def gauss_param_count(n_vis: int, H: int) -> int:
    D = 2 * n_vis + H
    return D * (D - 1) // 2 + D + 2 * n_vis


def budget_hidden(n_vis: int, target: int, H_max: int = 1000) -> int:
    """Real hidden-unit count H >= 1 whose parameter count is closest to `target`."""
    Hs = np.arange(1, H_max)
    counts = np.array([gauss_param_count(n_vis, int(h)) for h in Hs])
    return int(Hs[np.argmin(np.abs(counts - target))])


# ---------------------------------------------------------------------------
# Projected normal (angle of a 2-D Gaussian)
# ---------------------------------------------------------------------------


def _log_g(k: np.ndarray) -> np.ndarray:
    """log(1 + k Phi(k)/phi(k)), stable for all real k."""
    k = np.asarray(k, dtype=float)
    out = np.empty_like(k)
    pos = k >= 0
    kp = k[pos]
    with np.errstate(divide="ignore"):
        log_t = np.log(np.maximum(kp, 1e-300)) + log_ndtr(kp) + 0.5 * kp * kp + 0.5 * LOG2PI
    out[pos] = np.logaddexp(0.0, np.where(kp > 0, log_t, -np.inf))
    neg = ~pos
    x = -k[neg]                                    # x > 0; g = 1 - x R(x), R = Mills ratio
    small = x <= 40.0
    g = np.empty_like(x)
    xs = x[small]
    g[small] = 1.0 - xs * np.sqrt(np.pi / 2.0) * erfcx(xs / np.sqrt(2.0))
    xl = x[~small]
    y = 1.0 / (xl * xl)
    g[~small] = y * (1.0 - 3.0 * y + 15.0 * y ** 2 - 105.0 * y ** 3 + 945.0 * y ** 4)
    out[neg] = np.log(np.maximum(g, 1e-300))
    return out


def projected_normal_logpdf(grid: np.ndarray, mu: np.ndarray, A: np.ndarray) -> np.ndarray:
    """log density on the circle of the angle of X ~ N(mu, A^{-1}) in R^2.

    grid (G,) angles; mu (B, 2); A (2, 2) precision shared by all rows, or (B, 2, 2).
    Returns (B, G)."""
    mu = np.atleast_2d(mu)
    e = np.stack([np.cos(grid), np.sin(grid)], axis=1)                     # (G, 2)
    if A.ndim == 2:
        a = np.einsum("gi,ij,gj->g", e, A, e)[None, :]                    # (1, G)
        Amu = mu @ A                                                       # (B, 2)
        logdet = np.log(np.linalg.det(A))
    else:
        a = np.einsum("gi,bij,gj->bg", e, A, e)
        Amu = np.einsum("bij,bj->bi", A, mu)
        logdet = np.log(np.linalg.det(A))[:, None]
    c = Amu @ e.T                                                          # (B, G)
    q = np.sum(Amu * mu, axis=1)[:, None]
    k = c / np.sqrt(a)
    return -LOG2PI + 0.5 * logdet - 0.5 * q - np.log(a) + _log_g(k)


def _bin_probs_from_logp(lp: np.ndarray, n_bins: int, gpb: int) -> np.ndarray:
    lp = lp - logsumexp(lp, axis=1, keepdims=True)
    return np.exp(lp).reshape(lp.shape[0], n_bins, gpb).sum(-1)


# ---------------------------------------------------------------------------
# The Gaussian body (R^D analogue of body.PhaseBody)
# ---------------------------------------------------------------------------


def precision(params: dict) -> np.ndarray:
    return np.diag(params["d"]) - params["W"]


def copy_gparams(p: dict) -> dict:
    return {k: np.array(v, copy=True) for k, v in p.items()}


class GaussianBody:
    """B chains in R^D, energy E = 1/2 s^T P s - b^T s, per-(chain, unit) clamp mask, ledger.

    Same booking contract as body.PhaseBody: run() books Sekimoto midpoint heat; set_params()
    books W_param at fixed state; inject() books W_clamp; after every operation the directly
    measured total energy is reported to the ledger; per-chain accounts in chain_closure()."""

    def __init__(self, D: int, n_chains: int, T: float, dt: float, params: dict, rng,
                 s0=None, clamp_mask=None, ledger: ThermoLedger | None = None):
        self.D, self.B, self.T, self.dt, self.rng = int(D), int(n_chains), float(T), float(dt), rng
        self.params = copy_gparams(params)
        self._set_P()
        self.s = (rng.standard_normal((self.B, self.D)) if s0 is None
                  else np.array(s0, dtype=float).reshape(self.B, self.D))
        self.free = np.ones((self.B, self.D))
        if clamp_mask is not None:
            self.set_clamp_mask(clamp_mask)
        self.ledger = ledger
        if ledger is not None:
            ledger.open(self.total_energy())
        self.chain_U_ref = self.energies()
        self.chain_Q = np.zeros(self.B)
        self.chain_W_param = np.zeros(self.B)
        self.chain_W_clamp = np.zeros(self.B)

    def _set_P(self):
        self.P = precision(self.params)
        self.b = self.params["b"]

    def energies(self, s=None) -> np.ndarray:
        s = self.s if s is None else s
        return 0.5 * np.sum((s @ self.P) * s, axis=1) - s @ self.b

    def grad(self, s) -> np.ndarray:
        return s @ self.P - self.b

    def total_energy(self) -> float:
        return float(np.sum(self.energies()))

    def chain_closure(self) -> np.ndarray:
        dU = self.energies() - self.chain_U_ref
        return dU - (self.chain_W_param + self.chain_W_clamp - self.chain_Q)

    def _sync(self):
        if self.ledger is not None:
            self.ledger.observe_energy(self.total_energy())

    def set_params(self, new_params: dict) -> np.ndarray:
        U_old = self.energies()
        self.params = copy_gparams(new_params)
        self._set_P()
        W = self.energies() - U_old
        self.chain_W_param += W
        if self.ledger is not None:
            self.ledger.add_param_work(np.sum(W))
            self._sync()
        return W

    def inject(self, rows, cols, values) -> np.ndarray:
        rows = np.atleast_1d(np.asarray(rows))
        cols = np.atleast_1d(np.asarray(cols))
        U_old = self.energies()
        s = self.s.copy()
        s[np.ix_(rows, cols)] = np.broadcast_to(values, (len(rows), len(cols)))
        self.s = s
        W = self.energies() - U_old
        self.chain_W_clamp += W
        if self.ledger is not None:
            self.ledger.add_clamp_work(np.sum(W))
            self._sync()
        return W

    def set_clamp_mask(self, clamp_mask) -> None:
        cm = np.broadcast_to(np.asarray(clamp_mask, dtype=bool), (self.B, self.D))
        self.free = (~cm).astype(float)

    def run(self, n_steps: int, n_meas: int = 0, on_measure=None, tag: str = "run",
            row_tags: dict | None = None) -> dict:
        B, dt, T = self.B, self.dt, self.T
        free = self.free
        s = self.s.copy()
        U0 = self.energies(s)
        Q = np.zeros(B)
        noise = np.sqrt(2.0 * T * dt) if T > 0 else 0.0
        for step in range(n_steps):
            g = s @ self.P - self.b
            ds = free * (-g * dt + noise * self.rng.standard_normal((B, self.D)))
            gmid = (s + 0.5 * ds) @ self.P - self.b
            Q -= np.sum(gmid * ds, axis=1)
            s = s + ds
            if on_measure is not None and step >= n_steps - n_meas:
                on_measure(s)
        self.s = s
        U1 = self.energies(s)
        self.chain_Q += Q
        if self.ledger is not None:
            if row_tags:
                for t, rows in row_tags.items():
                    self.ledger.add_heat(np.sum(Q[rows]), t)
            else:
                self.ledger.add_heat(np.sum(Q), tag)
            self.ledger.add_steps(n_steps, B, dt)
            self.ledger.observe_energy(float(np.sum(U1)))
        return {"Q": Q, "closure": (U1 - U0) + Q, "dU": U1 - U0}


class MomentAccumulator:
    """Running sums of s s^T and s over chosen rows (the Gaussian sufficient statistics)."""

    def __init__(self, rows, D: int):
        self.rows = np.asarray(rows)
        self.S = np.zeros((D, D))
        self.m = np.zeros(D)
        self.count = 0

    def __call__(self, s: np.ndarray) -> None:
        sr = s[self.rows]
        self.S += sr.T @ sr
        self.m += sr.sum(0)
        self.count += len(self.rows)

    def means(self) -> dict:
        c = max(self.count, 1)
        return {"S": self.S / c, "m": self.m / c}


# ---------------------------------------------------------------------------
# The learner
# ---------------------------------------------------------------------------

GAUSS_DEFAULTS = {
    "n_hid": 12,                  # OSCILLATOR-equivalent size (budget match to A1 with this n_hid)
    "n_hid_real": None,           # override the real hidden-unit count H
    "coupling": "complex",        # A1 config used ONLY for the budget computation
    "bias": True,
    "second_harmonic": False,
    "T": 1.0,
    "dt": 0.02,
    "eta": 0.02,
    "lam": 1e-3,
    "init_scale": 0.1,            # W ~ N(0, init_scale^2) off-diagonal (then PD-projected)
    "d_vis0": 2.0,                # initial visible precision: E|u|^2 = 2T/d = 1 (unit-circle data)
    "d_hid": 1.0,                 # fixed hidden precision (gauge)
    "pd_floor": 0.05,             # lambda_min(P) >= pd_floor
    "d_max": 25.0,                # visible precision cap (dt * d <= 0.5)
    "stiff_max": 1.0,             # dt * lambda_max(P) <= stiff_max
    "R": 32,
    "n_burn": 25,
    "n_meas": 25,
    "update": "window",
    "ema_alpha": 0.1,
    "clip": 10.0,
    "predict_proto": None,
    "predict_mode": "langevin",   # or 'exact' / 'exact_em' (cross-checks)
    "init_predict": "conditional",  # or 'naive'
}


def _pd_project(W: np.ndarray, d: np.ndarray, floor: float, lam_cap: float):
    """Largest alpha in [0,1] with lambda_min(diag d - alpha W) >= floor and
    lambda_max <= lam_cap. Returns (alpha * W, alpha, lam_min, lam_max) of the result."""
    def ok(alpha):
        ev = np.linalg.eigvalsh(np.diag(d) - alpha * W)
        return ev[0] >= floor and ev[-1] <= lam_cap, ev

    good, ev = ok(1.0)
    if good:
        return W, 1.0, ev[0], ev[-1]
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if ok(mid)[0]:
            lo = mid
        else:
            hi = mid
    ev = np.linalg.eigvalsh(np.diag(d) - lo * W)
    return lo * W, lo, ev[0], ev[-1]


class CGaussianTwin(Learner):
    name = "C_gaussian_twin"
    defaults = dict(GAUSS_DEFAULTS)

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        super().__init__(n_vis, cfg, seed)
        c = self.cfg
        self.T, self.dt = float(c["T"]), float(c["dt"])
        self.a1_budget = a1_param_count(self.n_vis, int(c["n_hid"]), c["coupling"], bool(c["bias"]),
                                        bool(c["second_harmonic"]))
        self.H = int(c["n_hid_real"]) if c["n_hid_real"] is not None else budget_hidden(
            self.n_vis, self.a1_budget)
        self.nv2 = 2 * self.n_vis
        self.D = self.nv2 + self.H
        self.vis_units = np.arange(self.nv2)
        D = self.D
        W = np.triu(float(c["init_scale"]) * self.rng.standard_normal((D, D)), 1)
        W = W + W.T
        d = np.concatenate([np.full(self.nv2, float(c["d_vis0"])), np.full(self.H, float(c["d_hid"]))])
        self.lam_cap = float(c["stiff_max"]) / self.dt
        W, alpha, lmin, lmax = _pd_project(W, d, float(c["pd_floor"]), self.lam_cap)
        self.init_shrink = alpha
        self.params = {"W": W, "b": np.zeros(D), "d": d}
        self.params0 = copy_gparams(self.params)
        self.n_proj = 0
        self.min_alpha = 1.0
        self.lam_min_seen, self.lam_max_seen = lmin, lmax
        self.n_dclip = 0
        R = int(c["R"])
        self.R = R
        self.clamp_rows = np.arange(R)
        self.free_rows = np.arange(R, 2 * R)
        cm = np.zeros((2 * R, D), dtype=bool)
        cm[:R, : self.nv2] = True
        body_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 7]))
        s0 = body_rng.standard_normal((2 * R, D)) / np.sqrt(d)[None, :]
        self.ledger = ThermoLedger(self.T, n_chains=2 * R, dt=self.dt)
        self.body = GaussianBody(D, 2 * R, self.T, self.dt, self.params, body_rng, s0=s0,
                                 clamp_mask=cm, ledger=self.ledger)
        self._ema_c = None
        self._ema_f = None

    # ------------------------------------------------------------------ embedding
    @staticmethod
    def embed(x: np.ndarray) -> np.ndarray:
        """(..., n_vis) angles -> (..., 2 n_vis) interleaved (cos, sin)."""
        x = np.asarray(x, dtype=float)
        out = np.empty(x.shape[:-1] + (2 * x.shape[-1],))
        out[..., 0::2] = np.cos(x)
        out[..., 1::2] = np.sin(x)
        return out

    # ------------------------------------------------------------------ learning
    def observe(self, x: np.ndarray) -> None:
        x = wrap(np.asarray(x, dtype=float).reshape(self.n_vis))
        u = self.embed(x)
        c = self.cfg
        self.body.inject(self.clamp_rows, self.vis_units, np.broadcast_to(u, (self.R, self.nv2)))
        acc_c = MomentAccumulator(self.clamp_rows, self.D)
        acc_f = MomentAccumulator(self.free_rows, self.D)

        def meas(s):
            acc_c(s)
            acc_f(s)

        n_meas = int(c["n_meas"])
        self.body.run(int(c["n_burn"]) + n_meas, n_meas, meas,
                      row_tags={"clamped": self.clamp_rows, "free": self.free_rows})
        self._update(acc_c.means(), acc_f.means())
        self.n_seen += 1

    def _update(self, sc: dict, sf: dict) -> None:
        c = self.cfg
        if c["update"] == "ema":
            a = float(c["ema_alpha"])
            if self._ema_c is None:
                self._ema_c = {k: v.copy() for k, v in sc.items()}
                self._ema_f = {k: v.copy() for k, v in sf.items()}
            else:
                for k in sc:
                    self._ema_c[k] = (1 - a) * self._ema_c[k] + a * sc[k]
                    self._ema_f[k] = (1 - a) * self._ema_f[k] + a * sf[k]
            sc, sf = self._ema_c, self._ema_f
        eta, lam, clip = float(c["eta"]), float(c["lam"]), c["clip"]
        p = copy_gparams(self.body.params)
        dS = sc["S"] - sf["S"]
        dS = 0.5 * (dS + dS.T)
        self.last_grad = dS
        W = p["W"] + eta * dS - eta * lam * p["W"]
        np.fill_diagonal(W, 0.0)
        b = p["b"] + eta * (sc["m"] - sf["m"]) - eta * lam * p["b"]
        d = p["d"].copy()
        d[: self.nv2] = d[: self.nv2] - 0.5 * eta * np.diag(dS)[: self.nv2]
        lo, hi = float(c["pd_floor"]), float(c["d_max"])
        if np.any(d[: self.nv2] < lo) or np.any(d[: self.nv2] > hi):
            self.n_dclip += 1
        d[: self.nv2] = np.clip(d[: self.nv2], lo, hi)
        if clip:
            np.clip(W, -clip, clip, out=W)
            np.clip(b, -clip, clip, out=b)
        W, alpha, lmin, lmax = _pd_project(W, d, float(c["pd_floor"]), self.lam_cap)
        if alpha < 1.0:
            self.n_proj += 1
            self.min_alpha = min(self.min_alpha, alpha)
        self.lam_min_seen = min(self.lam_min_seen, lmin)
        self.lam_max_seen = max(self.lam_max_seen, lmax)
        p["W"], p["b"], p["d"] = W, b, d
        self.body.set_params(p)
        self.params = self.body.params

    # ------------------------------------------------------------------ inference
    def _split(self, cue_mask):
        cue_mask = np.asarray(cue_mask, dtype=bool)
        obs = np.flatnonzero(cue_mask)
        tgt = np.flatnonzero(~cue_mask)
        obs_u = np.sort(np.concatenate([2 * obs, 2 * obs + 1])).astype(int)
        free_u = np.setdiff1d(np.arange(self.D), obs_u)
        return obs, tgt, obs_u, free_u

    def _conditional(self, params, s_obs: np.ndarray, obs_u, free_u):
        """Exact Gaussian conditional of the free units given observed values: (mean (m, F), P_ff)."""
        P = precision(params)
        Pff = P[np.ix_(free_u, free_u)]
        Pfo = P[np.ix_(free_u, obs_u)]
        rhs = params["b"][free_u][None, :] - s_obs @ Pfo.T
        mean = np.linalg.solve(Pff, rhs.T).T
        return mean, Pff

    def predict(self, cue: np.ndarray, cue_mask: np.ndarray, n_bins: int, rng) -> np.ndarray:
        return self.predict_with_params(self.body.params, cue, cue_mask, n_bins, rng)

    def predict_with_params(self, params: dict, cue, cue_mask, n_bins: int, rng) -> np.ndarray:
        mode = self.cfg["predict_mode"]
        if mode in ("exact", "exact_em"):
            return self._predict_exact(params, cue, cue_mask, n_bins, em=(mode == "exact_em"))
        if mode != "langevin":
            raise ValueError(f"unknown predict_mode {mode}")
        return self._predict_langevin(params, cue, cue_mask, n_bins, rng)

    def _predict_exact(self, params, cue, cue_mask, n_bins, em=False, gpb=None) -> np.ndarray:
        pr = protocol(self.cfg.get("predict_proto"))
        gpb = int(pr["grid_per_bin"]) if gpb is None else gpb
        grid = bin_grid(n_bins, gpb)
        cue = np.atleast_2d(np.asarray(cue, dtype=float))
        obs, tgt, obs_u, free_u = self._split(cue_mask)
        s_obs = self.embed(cue[:, obs]).reshape(len(cue), -1)          # units 2i, 2i+1 in order
        mean, Pff = self._conditional(params, s_obs, obs_u, free_u)
        if em:
            A_d = np.eye(len(free_u)) - self.dt * Pff
            cov = solve_discrete_lyapunov(A_d, 2.0 * self.T * self.dt * np.eye(len(free_u)))
        else:
            cov = self.T * np.linalg.inv(Pff)
        out = np.empty((len(cue), len(tgt), n_bins))
        pos = {u: k for k, u in enumerate(free_u)}
        for k, t in enumerate(tgt):
            ix = [pos[2 * t], pos[2 * t + 1]]
            A = np.linalg.inv(cov[np.ix_(ix, ix)])
            A = 0.5 * (A + A.T)
            lp = projected_normal_logpdf(grid, mean[:, ix], A)
            out[:, k] = _bin_probs_from_logp(lp, n_bins, gpb)
        return out / out.sum(-1, keepdims=True)

    def _predict_langevin(self, params, cue, cue_mask, n_bins, rng) -> np.ndarray:
        pr = protocol(self.cfg.get("predict_proto"))
        cue = np.atleast_2d(np.asarray(cue, dtype=float))
        m = len(cue)
        obs, tgt, obs_u, free_u = self._split(cue_mask)
        n_t = len(tgt)
        nc = int(pr["n_chains"])
        n_burn, n_samp, thin = int(pr["n_burn"]), int(pr["n_samp"]), int(pr["thin"])
        rb = pr["estimator"] == "rao_blackwell"
        gpb = int(pr["grid_per_bin"])
        grid = bin_grid(n_bins, gpb)
        P = precision(params)
        bvec = params["b"]
        T, dt = self.T, self.dt
        noise = np.sqrt(2.0 * T * dt)
        tu = [np.array([2 * t, 2 * t + 1]) for t in tgt]
        Ptt = [P[np.ix_(u, u)] for u in tu]
        Ptt_inv = [np.linalg.inv(a) for a in Ptt]
        A_tt = [a / T for a in Ptt]
        s_obs_all = self.embed(cue[:, obs]).reshape(m, -1)
        if self.cfg["init_predict"] == "conditional":
            mean_all, Pff = self._conditional(params, s_obs_all, obs_u, free_u)
            Lc = np.linalg.cholesky(T * np.linalg.inv(Pff))
        items_per_batch = max(1, int(pr["max_batch"]) // nc)
        acc = np.zeros((m, n_t, n_bins))
        hist = [] if not rb else None
        n_rec = 0
        for i0 in range(0, m, items_per_batch):
            i1 = min(m, i0 + items_per_batch)
            mb = i1 - i0
            B = mb * nc
            s = np.zeros((B, self.D))
            s[:, obs_u] = np.repeat(s_obs_all[i0:i1], nc, axis=0)
            if self.cfg["init_predict"] == "conditional":
                mu = np.repeat(mean_all[i0:i1], nc, axis=0)
                s[:, free_u] = mu + rng.standard_normal((B, len(free_u))) @ Lc.T
            else:
                ang = rng.uniform(-np.pi, np.pi, size=(B, n_t))
                for k, u in enumerate(tu):
                    s[:, u[0]] = np.cos(ang[:, k])
                    s[:, u[1]] = np.sin(ang[:, k])
                hid = np.arange(self.nv2, self.D)
                s[:, hid] = rng.standard_normal((B, len(hid))) / np.sqrt(params["d"][hid])[None, :]
            free = np.zeros((B, self.D))
            free[:, free_u] = 1.0
            samples = []
            n_rec = 0
            for step in range(n_burn + n_samp):
                g = s @ P - bvec
                s = s + free * (-g * dt + noise * rng.standard_normal((B, self.D)))
                if step >= n_burn and (step - n_burn) % thin == thin - 1:
                    n_rec += 1
                    if rb:
                        for k, u in enumerate(tu):
                            # field on the target pair from all other units: r = (P s)_u - P_uu s_u
                            r = s @ P[:, u] - s[:, u] @ Ptt[k]
                            mu_t = (bvec[u][None, :] - r) @ Ptt_inv[k].T
                            lp = projected_normal_logpdf(grid, mu_t, A_tt[k])
                            pb = _bin_probs_from_logp(lp, n_bins, gpb)
                            acc[i0:i1, k] += pb.reshape(mb, nc, n_bins).sum(1)
                    else:
                        ang = np.stack([np.arctan2(s[:, u[1]], s[:, u[0]]) for u in tu], axis=1)
                        samples.append(ang.reshape(mb, nc, n_t))
            if not rb:
                hist.append(np.stack(samples, axis=2).reshape(mb, -1, n_t))
        if rb:
            probs = acc / (nc * n_rec)
            return probs / probs.sum(-1, keepdims=True)
        return histogram_probs(np.concatenate(hist, axis=0), n_bins, float(pr["laplace"]))

    # ------------------------------------------------------------------ accounting
    def thermo(self) -> dict:
        self.ledger.observe_energy(self.body.total_energy())
        d = self.ledger.as_dict()
        d["n_samples_observed"] = self.n_seen
        rc = self.body.chain_closure()
        d["closure_chain_mean_abs"] = float(np.mean(np.abs(rc)))
        d["closure_chain_max_abs"] = float(np.max(np.abs(rc)))
        d["n_pd_projections"] = self.n_proj
        d["min_shrink_alpha"] = self.min_alpha
        d["init_shrink_alpha"] = self.init_shrink
        d["n_dvis_clips"] = self.n_dclip
        d["lambda_min_P_seen"] = float(self.lam_min_seen)
        d["lambda_max_P_seen"] = float(self.lam_max_seen)
        d["H_real"] = self.H
        return d

    def n_params(self) -> int:
        return gauss_param_count(self.n_vis, self.H)

    def memory_bytes(self) -> int:
        return 8 * self.n_params()

    def state_bytes(self) -> int:
        return 8 * self.body.s.size

    @classmethod
    def hp_space(cls) -> list[dict]:
        out = []
        for eta in (0.005, 0.01, 0.02, 0.04):
            for lam in (1e-4, 1e-3, 1e-2):
                for n_hid in (6, 12, 24):
                    for init_scale in (0.1, 0.5):
                        out.append({"eta": eta, "lam": lam, "n_hid": n_hid,
                                    "init_scale": init_scale})
        return out


__all__ = ["CGaussianTwin", "GaussianBody", "projected_normal_logpdf", "a1_param_count",
           "gauss_param_count", "budget_hidden"]
