"""Treatment family: the coherence-contrast rule acting on the body's own couplings.

RULE (every learned parameter obeys the same local law, on the slow clock):

    dK_ij = eta * ( <cos(phi_i - phi_j)>_clamped - <cos(phi_i - phi_j)>_free ) - eta*lam*K_ij
    dL_ij = eta * ( <sin(phi_i - phi_j)>_clamped - <sin(phi_i - phi_j)>_free ) - eta*lam*L_ij
    dh_i  = eta * ( <e^{i phi_i}>_clamped      - <e^{i phi_i}>_free      ) - eta*lam*h_i
    dJ_ij = eta * ( <cos 2(phi_i - phi_j)>_c   - <cos 2(phi_i - phi_j)>_f ) - eta*lam*J_ij (if on)

  L is the quarter-period-shifted bond (sin(a) = cos(a - pi/2)), h the bond to two clamped
  reference oscillators at 0 and pi/2 (see body.py); each is the SAME cos-coherence contrast on
  its own bond. With coupling='real' only K (and h, if bias=True) exist: the literal rule.
  "clamped" = visible coords held at the data sample, hidden coords thermalise; "free" = all
  coords evolve. With T absorbed into eta this is gradient descent on KL(world || model visible
  marginal), exactly (contrast_check.py; tests/test_gradient_check.py).

ARMS
  A1_onebody : ONE body (1 chain). Per sample: clamped window (visible held at x; n_burn_c
               steps, then n_meas_c measured steps), then free window (visible released;
               n_burn_f + n_meas_f), then the update. The free window starts from the data
               configuration, so its statistics are CD-k-like (biased toward the data) by
               construction: that is the price of one physical body.
  A1_replica : R persistent clamped replicas (hidden persist between samples) and R persistent
               free chains (persistent contrastive divergence), run as one batched body;
               per sample n_burn + n_meas steps; statistics over the last n_meas steps.
  B_precise  : same rule, R = 256 and longer windows: the near-exact-gradient reference.

update = 'window' (default): one update per sample from that sample's window means.
update = 'ema': exponential running averages (factor ema_alpha per sample) of the clamped
               and free statistics; the update uses the running averages (lower variance,
               lag ~ 1/ema_alpha samples).
"""

from __future__ import annotations

import numpy as np

from ..api import Learner, ThermoLedger
from ..body import (CoherenceAccumulator, PhaseBody, copy_params, init_params, n_param_count,
                    wrap)
from ..sampling import predict_oscillator

BASE_DEFAULTS = {
    "n_hid": 12,
    "T": 1.0,
    "dt": 0.02,
    "eta": 0.02,
    "lam": 1e-3,
    "init_scale": 0.1,
    "coupling": "complex",        # 'complex' (K + L) or 'real' (K only)
    "bias": True,
    "second_harmonic": False,
    "mode": "replica",
    "R": 32,
    "n_burn": 25,                 # replica mode, steps per sample before measuring
    "n_meas": 25,                 # replica mode, measured steps per sample
    "n_burn_c": 25, "n_meas_c": 25, "n_burn_f": 25, "n_meas_f": 25,   # onebody windows
    "update": "window",
    "ema_alpha": 0.1,
    "clip": 10.0,                 # |parameter| cap (safety only; inactive in normal runs)
    "predict_proto": None,        # overrides of sampling.PREDICT_PROTOCOL (keep None for runs)
}


def _hp_grid(extra: dict | None = None) -> list[dict]:
    out = []
    for eta in (0.005, 0.01, 0.02, 0.04):
        for lam in (1e-4, 1e-3, 1e-2):
            for n_hid in (6, 12, 24):
                for init_scale in (0.1, 0.5):
                    d = {"eta": eta, "lam": lam, "n_hid": n_hid, "init_scale": init_scale}
                    if extra:
                        d.update(extra)
                    out.append(d)
    return out


class ContrastLearner(Learner):
    name = "contrast"
    defaults = dict(BASE_DEFAULTS)

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        super().__init__(n_vis, cfg, seed)
        c = self.cfg
        self.n_hid = int(c["n_hid"])
        self.N = self.n_vis + self.n_hid
        self.T = float(c["T"])
        self.dt = float(c["dt"])
        self.vis = np.arange(self.n_vis)
        self.sh = bool(c["second_harmonic"])
        self.params = init_params(self.N, self.rng, coupling=c["coupling"], bias=bool(c["bias"]),
                                  second_harmonic=self.sh, init_scale=float(c["init_scale"]))
        self.params0 = copy_params(self.params)
        self.mode = c["mode"]
        body_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 7]))
        if self.mode == "replica":
            R = int(c["R"])
            self.R = R
            self.clamp_rows = np.arange(R)
            self.free_rows = np.arange(R, 2 * R)
            B = 2 * R
            cm = np.zeros((B, self.N), dtype=bool)
            cm[:R, : self.n_vis] = True
        elif self.mode == "onebody":
            self.R = 1
            B = 1
            cm = np.zeros((1, self.N), dtype=bool)
        else:
            raise ValueError(f"unknown mode {self.mode}")
        self.ledger = ThermoLedger(self.T, n_chains=B, dt=self.dt)
        self.body = PhaseBody(self.N, B, self.T, self.dt, self.params, body_rng,
                              clamp_mask=cm, ledger=self.ledger)
        self._ema_c = None
        self._ema_f = None
        self.last_grad = None          # last (clamped - free) statistics used for an update

    # ------------------------------------------------------------------ learning
    def observe(self, x: np.ndarray) -> None:
        x = wrap(np.asarray(x, dtype=float).reshape(self.n_vis))
        if self.mode == "replica":
            sc, sf = self._replica_window(np.broadcast_to(x, (self.R, self.n_vis)),
                                          int(self.cfg["n_burn"]), int(self.cfg["n_meas"]))
        else:
            sc, sf = self._onebody_windows(x)
        self._update(sc, sf)
        self.n_seen += 1

    def _replica_window(self, xs: np.ndarray, n_burn: int, n_meas: int, per_row: bool = False):
        """Inject per-replica data xs (R, n_vis) into the clamped replicas, run, and return
        (clamped stats, free stats) over the last n_meas steps."""
        self.body.inject(self.clamp_rows, self.vis, xs)
        acc_c = CoherenceAccumulator(self.clamp_rows, self.N, self.sh, per_row)
        acc_f = CoherenceAccumulator(self.free_rows, self.N, self.sh, per_row)

        def meas(z):
            acc_c(z)
            acc_f(z)

        self.body.run(n_burn + n_meas, n_meas, meas,
                      row_tags={"clamped": self.clamp_rows, "free": self.free_rows})
        return acc_c.means(), acc_f.means()

    def _onebody_windows(self, x: np.ndarray):
        c = self.cfg
        body = self.body
        cm = np.zeros((1, self.N), dtype=bool)
        cm[0, : self.n_vis] = True
        body.set_clamp_mask(cm)
        body.inject([0], self.vis, x[None, :])
        acc_c = CoherenceAccumulator([0], self.N, self.sh)
        body.run(int(c["n_burn_c"]) + int(c["n_meas_c"]), int(c["n_meas_c"]), acc_c, tag="clamped")
        body.set_clamp_mask(np.zeros((1, self.N), dtype=bool))
        acc_f = CoherenceAccumulator([0], self.N, self.sh)
        body.run(int(c["n_burn_f"]) + int(c["n_meas_f"]), int(c["n_meas_f"]), acc_f, tag="free")
        return acc_c.means(), acc_f.means()

    def contrast_estimate(self, xs: np.ndarray, n_burn: int, n_meas: int, per_row: bool = False):
        """Gradient statistics for per-replica data xs (R, n_vis) WITHOUT updating parameters.

        Same machinery as observe() in replica mode (used by the gradient check and the
        gradient-noise measurement). Returns (clamped stats, free stats)."""
        if self.mode != "replica":
            raise ValueError("contrast_estimate needs replica mode")
        return self._replica_window(wrap(np.asarray(xs, dtype=float)), n_burn, n_meas, per_row)

    @staticmethod
    def grad_vector(sc: dict, sf: dict, coupling: str, bias: bool) -> np.ndarray:
        """Flatten (clamped - free) statistics into the parameter-ordered ascent direction."""
        d = sc["C"] - sf["C"]
        n = d.shape[0]
        iu = np.triu_indices(n, 1)
        parts = [d.real[iu]]
        if coupling == "complex":
            parts.append(d.imag[iu])
        if bias:
            dm = sc["m"] - sf["m"]
            parts += [dm.real, dm.imag]
        return np.concatenate(parts)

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
        eta, lam = float(c["eta"]), float(c["lam"])
        clip = c["clip"]
        p = copy_params(self.body.params)
        dC = sc["C"] - sf["C"]
        self.last_grad = dC
        K = p["K"] + eta * dC.real - eta * lam * p["K"]
        K = 0.5 * (K + K.T)
        np.fill_diagonal(K, 0.0)
        p["K"] = K
        if p.get("L") is not None:
            L = p["L"] + eta * dC.imag - eta * lam * p["L"]
            L = 0.5 * (L - L.T)
            np.fill_diagonal(L, 0.0)
            p["L"] = L
        if p.get("h") is not None:
            p["h"] = p["h"] + eta * (sc["m"] - sf["m"]) - eta * lam * p["h"]
        if p.get("J") is not None:
            J = p["J"] + eta * (sc["C2"] - sf["C2"]).real - eta * lam * p["J"]
            J = 0.5 * (J + J.T)
            np.fill_diagonal(J, 0.0)
            p["J"] = J
        if clip:
            for k in ("K", "L", "J"):
                if p.get(k) is not None:
                    np.clip(p[k], -clip, clip, out=p[k])
            if p.get("h") is not None:
                mag = np.abs(p["h"])
                p["h"] = np.where(mag > clip, p["h"] * clip / np.maximum(mag, 1e-12), p["h"])
        self.body.set_params(p)
        self.params = self.body.params

    # ------------------------------------------------------------------ inference
    def predict(self, cue: np.ndarray, cue_mask: np.ndarray, n_bins: int, rng) -> np.ndarray:
        return predict_oscillator(self.body.params, self.n_vis, cue, cue_mask, n_bins, rng,
                                  self.T, self.dt, self.cfg.get("predict_proto"))

    def predict_with_params(self, params: dict, cue, cue_mask, n_bins, rng) -> np.ndarray:
        """Same protocol with other parameters (e.g. the frozen initial K)."""
        return predict_oscillator(params, self.n_vis, cue, cue_mask, n_bins, rng, self.T,
                                  self.dt, self.cfg.get("predict_proto"))

    # ------------------------------------------------------------------ accounting
    def thermo(self) -> dict:
        self.ledger.observe_energy(self.body.total_energy())
        d = self.ledger.as_dict()
        d["n_samples_observed"] = self.n_seen
        rc = self.body.chain_closure()
        d["closure_chain_mean_abs"] = float(np.mean(np.abs(rc)))
        d["closure_chain_max_abs"] = float(np.max(np.abs(rc)))
        return d

    def n_params(self) -> int:
        return n_param_count(self.body.params)

    def memory_bytes(self) -> int:
        """Learned parameters only (float64). Chain states: see state_bytes()."""
        return 8 * self.n_params()

    def state_bytes(self) -> int:
        return 8 * self.body.theta.size

    @classmethod
    def hp_space(cls) -> list[dict]:
        return _hp_grid()


class A1OneBody(ContrastLearner):
    name = "A1_onebody"
    defaults = dict(BASE_DEFAULTS, mode="onebody", R=1)


class A1Replica(ContrastLearner):
    name = "A1_replica"
    defaults = dict(BASE_DEFAULTS, mode="replica", R=32)


class BPrecise(ContrastLearner):
    name = "B_precise"
    defaults = dict(BASE_DEFAULTS, mode="replica", R=256, n_burn=50, n_meas=100)
