"""Shared API contract for every arm of the negentropy-loop stage-1 prototype.

CONTRACT (do not change signatures; adding fields/helpers is allowed):

  class Learner:
      name: str
      def __init__(self, n_vis: int, cfg: dict, seed: int)
      def observe(self, x: np.ndarray) -> None
          ONE sample, shape (n_vis,), called sequentially along the stream. No access to
          future data. No replay buffer unless the arm is explicitly a memory arm (KV).
      def predict(self, cue, cue_mask, n_bins, rng) -> np.ndarray
          cue (m, n_vis) angles; values at coords where cue_mask is False MUST be ignored
          (the task generator writes 0.0 there, never the true value).
          cue_mask bool (n_vis,), True = observed.
          returns (m, n_target, n_bins) probabilities over binned angles of the coords where
          cue_mask is False, in increasing coord order; every row sums to 1.
      def thermo(self) -> dict | None
          oscillator / energy-based arms: ThermoLedger.as_dict() accumulated during observe()
          only (never predict-time sampling). Digital arms: None.
      def n_params(self) -> int
      def memory_bytes(self) -> int
      @classmethod hp_space(cls) -> list[dict]
          the arm's hyperparameter candidates; the runner draws the SAME number of candidates
          for every arm (symmetric selection budget).

  class ThermoLedger:
      Q_bath    heat INTO the bath (k_B = 1), Sekimoto midpoint (Stratonovich) rule
      W_param   work from parameter (coupling) changes at fixed phases:  U_new - U_old
      W_clamp   work from clamp / data-injection jumps at fixed parameters: U_after - U_before
      dU_total  U(now) - U(reference), measured DIRECTLY from the state, not telescoped
      steps     Langevin steps taken by the body (per chain)
      closure residual r = dU_total - (W_param + W_clamp - Q_bath)   (first law: dU = W - Q)
      as_dict() also gives dS_med = Q_bath / T.

Angles everywhere are floats wrapped to [-pi, pi).
"""

from __future__ import annotations

import copy
import sys

import numpy as np


# ---------------------------------------------------------------------------
# Thermodynamic ledger
# ---------------------------------------------------------------------------


class ThermoLedger:
    """First-law ledger for one physical apparatus (all chains of one body summed).

    Conventions (identical to foundation-main experiments/ep_kuramoto/sigma_dot_instrument.py):
      * overdamped Langevin, unit mobility, k_B = 1;
      * Q > 0 means heat dissipated INTO the bath, dQ_n = -gradU(midpoint) . dtheta_n;
      * work is done only between Langevin steps, at fixed phases (instantaneous quenches);
      * first law dU = W - Q, so the closure residual is r = dU - (W_param + W_clamp - Q).

    dU_total is NOT accumulated from the booked terms: the body reports the actual total
    energy of its state after every operation (`observe_energy`), and dU_total is
    U_now - U_ref. A state change that bypassed the booking channels therefore shows up as
    a closure violation instead of silently disappearing.

    Totals are sums over every chain the apparatus runs (R replicas dissipate R times the
    heat of one); `n_chains` is recorded so per-chain numbers can be recovered.
    """

    def __init__(self, T: float, n_chains: int = 1, dt: float | None = None):
        self.T = float(T)
        self.n_chains = int(n_chains)
        self.dt = dt
        self.Q_bath = 0.0
        self.W_param = 0.0
        self.W_clamp = 0.0
        self.steps = 0              # Langevin steps of the body (each advances all chains)
        self.chain_steps = 0        # sum over chains of steps (cost counter)
        self.sim_time = 0.0         # sum over segments of steps * dt (per chain)
        self.n_param_updates = 0
        self.n_clamp_events = 0
        self.Q_by_tag: dict[str, float] = {}
        self.W_param_abs = 0.0      # sum of |W_param| increments (scale of the work flux)
        self.W_clamp_abs = 0.0
        self.U_ref: float | None = None
        self.U_now: float | None = None

    # -- booking ------------------------------------------------------------
    def open(self, U0: float) -> None:
        """Set the energy reference (total energy of the apparatus at ledger start)."""
        self.U_ref = float(U0)
        self.U_now = float(U0)

    def add_heat(self, Q: float, tag: str = "run") -> None:
        Q = float(Q)
        self.Q_bath += Q
        self.Q_by_tag[tag] = self.Q_by_tag.get(tag, 0.0) + Q

    def add_param_work(self, W: float) -> None:
        W = float(W)
        self.W_param += W
        self.W_param_abs += abs(W)
        self.n_param_updates += 1

    def add_clamp_work(self, W: float) -> None:
        W = float(W)
        self.W_clamp += W
        self.W_clamp_abs += abs(W)
        self.n_clamp_events += 1

    def add_steps(self, n_steps: int, n_chains: int, dt: float) -> None:
        self.steps += int(n_steps)
        self.chain_steps += int(n_steps) * int(n_chains)
        self.sim_time += float(n_steps) * float(dt)

    def observe_energy(self, U_total: float) -> None:
        """Record the directly measured total energy of the apparatus now."""
        if self.U_ref is None:
            self.open(U_total)
        self.U_now = float(U_total)

    # -- readout ------------------------------------------------------------
    @property
    def dU_total(self) -> float:
        if self.U_ref is None:
            return 0.0
        return float(self.U_now - self.U_ref)

    @property
    def closure_residual(self) -> float:
        return self.dU_total - (self.W_param + self.W_clamp - self.Q_bath)

    def as_dict(self) -> dict:
        d = {
            "T": self.T,
            "n_chains": self.n_chains,
            "dt": self.dt,
            "Q_bath": self.Q_bath,
            "W_param": self.W_param,
            "W_clamp": self.W_clamp,
            "dU_total": self.dU_total,
            "closure_residual": self.closure_residual,
            "dS_med": self.Q_bath / self.T if self.T > 0 else float("nan"),
            "steps": self.steps,
            "chain_steps": self.chain_steps,
            "sim_time": self.sim_time,
            "n_param_updates": self.n_param_updates,
            "n_clamp_events": self.n_clamp_events,
            "W_param_abs": self.W_param_abs,
            "W_clamp_abs": self.W_clamp_abs,
            "Q_by_tag": dict(self.Q_by_tag),
        }
        # scale-free closure diagnostic: residual relative to the total booked energy flux
        flux = abs(self.Q_bath) + self.W_param_abs + self.W_clamp_abs
        d["closure_rel"] = abs(d["closure_residual"]) / flux if flux > 0 else 0.0
        return d

    def snapshot(self) -> dict:
        return copy.deepcopy(self.as_dict())


def ledger_delta(after: dict, before: dict) -> dict:
    """Difference of two ledger dicts (e.g. snapshots at T2 segment boundaries).

    Additive fields are subtracted; T / n_chains / dt are carried from `after`.
    """
    out = {}
    for k, v in after.items():
        if k in ("T", "n_chains", "dt", "closure_rel"):
            out[k] = v
        elif k == "Q_by_tag":
            tags = set(v) | set(before.get(k, {}))
            out[k] = {t: v.get(t, 0.0) - before.get(k, {}).get(t, 0.0) for t in tags}
        elif isinstance(v, (int, float)) and k in before:
            out[k] = v - before[k]
        else:
            out[k] = v
    return out


# ---------------------------------------------------------------------------
# Learner base class
# ---------------------------------------------------------------------------


class Learner:
    """Base class; every arm subclasses it.

    Subclasses set `name`, optionally a class-level `defaults` dict (merged under cfg),
    and implement observe / predict / n_params / hp_space (thermo and memory_bytes have
    defaults).
    """

    name: str = "base"
    defaults: dict = {}

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        self.n_vis = int(n_vis)
        merged = dict(self.defaults)
        merged.update(cfg or {})
        self.cfg = merged
        self.seed = int(seed)
        self.rng = np.random.default_rng(self.seed)
        self.n_seen = 0

    # -- the contract -------------------------------------------------------
    def observe(self, x: np.ndarray) -> None:
        raise NotImplementedError

    def predict(self, cue: np.ndarray, cue_mask: np.ndarray, n_bins: int, rng) -> np.ndarray:
        raise NotImplementedError

    def thermo(self) -> dict | None:
        return None

    def n_params(self) -> int:
        raise NotImplementedError

    def memory_bytes(self) -> int:
        """Default: learned parameters stored as float64."""
        return 8 * int(self.n_params())

    @classmethod
    def hp_space(cls) -> list[dict]:
        return [{}]

    # -- helpers shared by arms ---------------------------------------------
    @staticmethod
    def target_indices(cue_mask: np.ndarray) -> np.ndarray:
        """Coords to predict (cue_mask False), increasing order."""
        return np.flatnonzero(~np.asarray(cue_mask, dtype=bool))

    def observe_stream(self, stream: np.ndarray) -> None:
        """Convenience: feed samples one at a time, in order."""
        for x in stream:
            self.observe(np.asarray(x, dtype=float))


def check_predict_output(probs: np.ndarray, m: int, n_target: int, n_bins: int,
                         atol: float = 1e-6) -> None:
    """Contract check used by tests and the runner."""
    probs = np.asarray(probs)
    if probs.shape != (m, n_target, n_bins):
        raise ValueError(f"predict returned shape {probs.shape}, expected {(m, n_target, n_bins)}")
    if not np.all(np.isfinite(probs)) or np.any(probs < 0):
        raise ValueError("predict returned non-finite or negative probabilities")
    s = probs.sum(-1)
    if not np.allclose(s, 1.0, atol=atol):
        raise ValueError(f"predict rows do not sum to 1 (max dev {np.max(np.abs(s - 1)):.2e})")


def log(msg: str) -> None:
    print(msg, file=sys.stdout, flush=True)
