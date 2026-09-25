"""Arms E: a FIXED random oscillator body (reservoir) + a linear softmax readout trained online.

BODY    the architect's PhaseBody (body.py): N = n_vis + n_hid oscillators, overdamped Langevin at
        T = 1, dt, energy E = -sum K_ij cos(phi_i - phi_j) [- sum L_ij sin(phi_i - phi_j)].
        Couplings are drawn once and NEVER change (no bias field; the clamped cue breaks the
        rotation symmetry):
          visible-hidden : g_in  * D / sqrt(n_vis)
          hidden-hidden  : g_rec * D / sqrt(n_hid)   (symmetric, zero diagonal)
          visible-visible: 0     (the visible layer is the ear; the reservoir is the hidden layer)
        D = |N(0,1)| for E_reservoir_pos (all couplings >= 0, ferromagnetic), N(0,1) for
        E_reservoir_signed. coupling='complex' (signed arm only) also draws an antisymmetric L
        with the same scales (random phase lags).
DRIVE   the cue is clamped: observed visible coords are held at the cue values (hard clamp, as in
        A1), masked visible coords run free (their cue values are never read), hidden coords
        thermalise.
FEATURES the settled hidden phases: <cos phi_h>, <sin phi_h> averaged over R chains and the last
        n_meas of n_burn + n_meas steps (the conditional mean of e^{i phi_h} given the cue, an
        estimate), 2 * n_hid numbers; include_input=True appends encode_cue (3 * n_vis).
READOUT linear softmax per target coord (mlp.MLP with hidden = []), trained online by Adam on
        cross entropy with the same self-supervised masking as D (masking.py).

observe(x): draw a training mask, set the clamp mask (no work), inject x at the observed coords
into the R persistent chains (W_clamp booked), run n_burn + n_meas steps (Sekimoto heat booked),
read features, one readout step. The chains persist between samples, as in A1_replica.
predict(): fresh chains (hidden and masked coords uniform), n_burn_predict + n_meas steps, the
same feature estimator; predict-time dissipation is never booked (same as every energy arm).

TRAIN/PREDICT FEATURE MISMATCH (measured, T1 seed 0, 200 clean samples, same cue both ways):
the persistent chains relax slowly from the previous sample's state. RMS difference between
train-protocol and predict-protocol features, against 0.086 (pos) / 0.145 (signed) for two
independent predict runs (pure estimator noise):
    n_burn  50: 0.263 / 0.192      n_burn 150: 0.122 / 0.160      n_burn 300: 0.093 / 0.153
Default n_burn = n_burn_predict = 150. T1 val bits for n_burn 50 / 150 / 300 were
0.275 / 0.285 / 0.285 (pos) and 0.321 / 0.346 / 0.362 (signed), all within about 1 SE (0.05).

thermo() returns the reservoir body's ledger for observe() (the reservoir dissipates too: the
heat is almost entirely data-injection work relaxing into the bath, since W_param = 0 exactly).
Compare it with the frozen-K and A1 ledgers at equal chain count R (heat scales with chains).

n_params() counts the LEARNED readout only; n_fixed_params() the fixed couplings; memory_bytes()
= 8 * (learned + fixed), both are stored.
"""

from __future__ import annotations

import numpy as np

from ..api import Learner, ThermoLedger
from ..body import EnergyModel, PhaseBody, wrap
from ..metrics import to_bin
from .masking import MaskSampler, add_vm_noise
from .mlp import MLP, Adam, encode_cue

E_DEFAULTS = {
    "n_hid": 12,
    "T": 1.0,
    "dt": 0.02,
    "g_in": 3.0,
    "g_rec": 1.0,
    "coupling": "real",           # 'real' (K only) or 'complex' (K and L; signed arm only)
    "R": 16,                      # chains (parallel copies of the reservoir) per item
    "n_burn": 150,                # training: persistent chains, burn after each injection
    "n_meas": 50,
    "n_burn_predict": 150,        # predict: fresh chains from uniform init, same burn length
    "max_batch": 12000,           # chains per numpy batch at predict (memory only)
    "include_input": False,
    "lr": 1e-2,
    "wd": 0.0,
    "input_noise_kappa": None,
    "n_bins": 16,
    "target_idx": None,
    "mask_mode": None,
    "n_mask": None,
    "p_task": 0.5,
}


def reservoir_params(n_vis: int, n_hid: int, sign: str, g_in: float, g_rec: float,
                     coupling: str, rng) -> dict:
    N = n_vis + n_hid

    def draw(shape):
        z = rng.standard_normal(shape)
        return np.abs(z) if sign == "pos" else z

    def block(sym: bool):
        A = np.zeros((N, N))
        A[:n_vis, n_vis:] = g_in * draw((n_vis, n_hid)) / np.sqrt(n_vis)
        A[n_vis:, n_vis:] = np.triu(g_rec * draw((n_hid, n_hid)) / np.sqrt(n_hid), 1)
        A = np.triu(A, 1)
        return A + A.T if sym else A - A.T

    p = {"K": block(True), "L": None, "J": None, "h": None}
    if coupling == "complex":
        if sign == "pos":
            raise ValueError("coupling='complex' is defined for the signed reservoir only")
        p["L"] = block(False)
    return p


class ReservoirLearner(Learner):
    name = "E_reservoir"
    defaults = dict(E_DEFAULTS)
    sign = "signed"

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        super().__init__(n_vis, cfg, seed)
        c = self.cfg
        self.n_hid = int(c["n_hid"])
        self.N = self.n_vis + self.n_hid
        self.T, self.dt = float(c["T"]), float(c["dt"])
        self.R = int(c["R"])
        self.n_bins = int(c["n_bins"])
        k_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 31]))
        self.params = reservoir_params(self.n_vis, self.n_hid, self.sign, float(c["g_in"]),
                                       float(c["g_rec"]), c["coupling"], k_rng)
        self.model = EnergyModel(self.params)
        mask_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 32]))
        self.masker = MaskSampler(self.n_vis, c, mask_rng)
        self.heads = self.masker.head_coords()
        self.head_of = {int(t): k for k, t in enumerate(self.heads)}
        self.n_feat = 2 * self.n_hid + (3 * self.n_vis if c["include_input"] else 0)
        init_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 33]))
        self.readout = MLP(self.n_feat, [], len(self.heads), self.n_bins, init_rng)
        self.opt = Adam(self.readout.params, c["lr"], wd=c["wd"])
        self.noise_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 34]))
        body_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 35]))
        self.ledger = ThermoLedger(self.T, n_chains=self.R, dt=self.dt)
        self.body = PhaseBody(self.N, self.R, self.T, self.dt, self.params, body_rng,
                              clamp_mask=np.zeros((self.R, self.N), dtype=bool), ledger=self.ledger)
        self.last_loss = None

    # ------------------------------------------------------------------ features
    def _features(self, zmean_hid: np.ndarray, cue: np.ndarray, obs: np.ndarray) -> np.ndarray:
        f = [zmean_hid.real, zmean_hid.imag]
        if self.cfg["include_input"]:
            f.append(encode_cue(cue, obs))
        return np.concatenate(f, axis=1)

    def train_features(self, x_in: np.ndarray, obs: np.ndarray) -> np.ndarray:
        """Drive the persistent (ledgered) reservoir with x_in at the observed coords; (1, n_feat)."""
        body = self.body
        cm = np.zeros((self.R, self.N), dtype=bool)
        cm[:, : self.n_vis] = obs
        body.set_clamp_mask(cm)
        obs_idx = np.flatnonzero(obs)
        body.inject(np.arange(self.R), obs_idx, x_in[obs_idx][None, :])
        acc = np.zeros(self.n_hid, dtype=complex)
        nv = self.n_vis

        def meas(z):
            np.add(acc, z[:, nv:].sum(0), out=acc)

        n_meas = int(self.cfg["n_meas"])
        body.run(int(self.cfg["n_burn"]) + n_meas, n_meas, meas, tag="reservoir")
        zmean = (acc / (self.R * n_meas))[None, :]
        return self._features(zmean, x_in[None, :], obs[None, :])

    def predict_features(self, cue: np.ndarray, cue_mask: np.ndarray, rng) -> np.ndarray:
        """Fresh chains per item (no ledger), same estimator; (m, n_feat)."""
        cue = np.atleast_2d(np.asarray(cue, dtype=float))
        cue_mask = np.asarray(cue_mask, dtype=bool)
        m = cue.shape[0]
        R, N, nv = self.R, self.N, self.n_vis
        obs_idx = np.flatnonzero(cue_mask)
        n_burn, n_meas = int(self.cfg["n_burn_predict"]), int(self.cfg["n_meas"])
        noise = np.sqrt(2.0 * self.T * self.dt)
        per = max(1, int(self.cfg["max_batch"]) // R)
        out = np.zeros((m, self.n_hid), dtype=complex)
        for i0 in range(0, m, per):
            i1 = min(m, i0 + per)
            B = (i1 - i0) * R
            theta = rng.uniform(-np.pi, np.pi, size=(B, N))
            theta[:, obs_idx] = np.repeat(cue[i0:i1][:, obs_idx], R, axis=0)
            free = np.ones((B, N))
            free[:, obs_idx] = 0.0
            z = np.exp(1j * theta)
            acc = np.zeros((B, self.n_hid), dtype=complex)
            for step in range(n_burn + n_meas):
                g = self.model.grad_z(z)
                theta = theta + free * (-g * self.dt + noise * rng.standard_normal((B, N)))
                z = np.exp(1j * theta)
                if step >= n_burn:
                    acc += z[:, nv:]
            out[i0:i1] = acc.reshape(i1 - i0, R, self.n_hid).mean(1) / n_meas
        return self._features(out, cue, np.broadcast_to(cue_mask, cue.shape))

    # ------------------------------------------------------------------ contract
    def observe(self, x: np.ndarray) -> None:
        x = wrap(np.asarray(x, dtype=float).reshape(self.n_vis))
        obs = self.masker.sample()
        x_in = add_vm_noise(x, obs, self.cfg["input_noise_kappa"], self.noise_rng)
        F = self.train_features(x_in, obs)
        Y = to_bin(x[self.heads], self.n_bins)[None, :]
        M = (~obs[self.heads]).astype(float)[None, :]
        loss, grads = self.readout.loss_grad(F, Y, M)
        self.opt.step(self.readout.params, grads)
        self.last_loss = loss
        self.n_seen += 1

    def predict(self, cue: np.ndarray, cue_mask: np.ndarray, n_bins: int, rng) -> np.ndarray:
        if int(n_bins) != self.n_bins:
            raise ValueError(f"{self.name} was trained with n_bins={self.n_bins}, asked for {n_bins}")
        cue_mask = np.asarray(cue_mask, dtype=bool)
        tgt = self.target_indices(cue_mask)
        missing = [int(t) for t in tgt if int(t) not in self.head_of]
        if missing:
            raise ValueError(f"{self.name}: no trained head for target coords {missing}")
        F = self.predict_features(cue, cue_mask, rng)
        P = self.readout.probs(F)[:, [self.head_of[int(t)] for t in tgt], :]
        return P / P.sum(-1, keepdims=True)

    def thermo(self) -> dict:
        self.ledger.observe_energy(self.body.total_energy())
        d = self.ledger.as_dict()
        d["n_samples_observed"] = self.n_seen
        rc = self.body.chain_closure()
        d["closure_chain_mean_abs"] = float(np.mean(np.abs(rc)))
        d["closure_chain_max_abs"] = float(np.max(np.abs(rc)))
        return d

    def n_params(self) -> int:
        return self.readout.n_params()

    def n_fixed_params(self) -> int:
        nv, nh = self.n_vis, self.n_hid
        per = nv * nh + nh * (nh - 1) // 2
        return per * (2 if self.params.get("L") is not None else 1)

    def memory_bytes(self) -> int:
        return 8 * (self.n_params() + self.n_fixed_params())

    def state_bytes(self) -> int:
        return 8 * self.body.theta.size

    @classmethod
    def hp_space(cls) -> list[dict]:
        out = []
        for n_hid in (6, 12, 24):
            for g_in in (1.5, 3.0):
                for g_rec in (0.5, 1.0):
                    for lr in (1e-3, 3e-3, 1e-2):
                        for inc in (False, True):
                            out.append({"n_hid": n_hid, "g_in": g_in, "g_rec": g_rec, "lr": lr,
                                        "include_input": inc})
        return out


class EReservoirPos(ReservoirLearner):
    name = "E_reservoir_pos"
    sign = "pos"
    defaults = dict(E_DEFAULTS)


class EReservoirSigned(ReservoirLearner):
    name = "E_reservoir_signed"
    sign = "signed"
    defaults = dict(E_DEFAULTS)
