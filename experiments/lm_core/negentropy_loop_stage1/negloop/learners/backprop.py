"""Arm D: the digital competitor, an MLP denoiser trained ONLINE by backprop.

INPUT   encode_cue: (cos, sin) of the observed coords (zero at masked coords) plus the
        observed-mask bits, 3 * n_vis numbers.
NET     tanh MLP (widths cfg['hidden']), one softmax head over n_bins per coord that can be a
        target under the training mask distribution (MaskSampler.head_coords: the task's target
        coords in mask_mode 'task', every coord otherwise).
TRAIN   self-supervised masking of each incoming sample, ONE pass, sample by sample: for each
        observe(x) draw n_masks_per_sample observed-masks from the MaskSampler (same
        distribution as the test protocol, see masking.py), build the input from x at the
        observed coords (optionally corrupted with VonMises(input_noise_kappa) noise, a
        denoising regulariser), target = bin of the clean x at the masked coords, loss = cross
        entropy on the masked heads, one Adam step on the mean. No replay buffer: each step
        uses only the current sample, so memory is the parameters (+ Adam state, reported
        separately by optimizer_state_bytes()).
PREDICT softmax of the heads of the cue's target coords (a coord with no head raises).

Parameter count at the default hidden=[6], 2 heads, n_vis 6, 16 bins:
18*6 + 6 + 6*32 + 32 = 338, against 342 for A1 at its default n_hid 12. hp_space widths
{[6], [12], [18], [8, 8]} give 338 / 644 / 950 / 512 parameters, spanning A1's hp range
(156 / 342 / 930 at n_hid 6 / 12 / 24).

hp_space input_noise_kappa in {None, 8.0}: 8.0 equals the tasks' cue noise kappa_cue (task
knowledge offered to the competitor; the energy arms clamp cues without a noise model). Measured
on T1 val it did not help (0.450 vs 0.438 at lr 3e-3).

thermo() is None: a digital arm has no physical ledger.
"""

from __future__ import annotations

import numpy as np

from ..api import Learner
from ..metrics import to_bin, wrap
from .masking import MaskSampler, add_vm_noise
from .mlp import MLP, Adam, encode_cue

D_DEFAULTS = {
    "hidden": [6],
    "lr": 1e-2,                    # val T1 seed 0, 3000 samples: 1e-3 0.323, 3e-3 0.438, 1e-2 0.471, 3e-2 0.421
    "wd": 0.0,
    "b1": 0.9,
    "b2": 0.999,
    "input_noise_kappa": None,     # VonMises concentration of training-input corruption (None: off)
    "n_masks_per_sample": 1,       # masks of the CURRENT sample per step (not replay)
    "n_bins": 16,
    "target_idx": None,            # runner passes task['target_idx'] (see masking.py)
    "mask_mode": None,
    "n_mask": None,
    "p_task": 0.5,
}


class DBackprop(Learner):
    name = "D_backprop"
    defaults = dict(D_DEFAULTS)

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        super().__init__(n_vis, cfg, seed)
        c = self.cfg
        self.n_bins = int(c["n_bins"])
        mask_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 21]))
        self.masker = MaskSampler(self.n_vis, c, mask_rng)
        self.heads = self.masker.head_coords()
        self.head_of = {int(t): k for k, t in enumerate(self.heads)}
        init_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 22]))
        self.net = MLP(3 * self.n_vis, c["hidden"], len(self.heads), self.n_bins, init_rng)
        self.opt = Adam(self.net.params, c["lr"], c["b1"], c["b2"], wd=c["wd"])
        self.noise_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 23]))
        self.last_loss = None

    def _batch(self, x: np.ndarray, k: int):
        rows, obs_rows = [], []
        for _ in range(k):
            obs = self.masker.sample()
            rows.append(add_vm_noise(x, obs, self.cfg["input_noise_kappa"], self.noise_rng))
            obs_rows.append(obs)
        X_ang = np.stack(rows)
        obs = np.stack(obs_rows)
        X = encode_cue(X_ang, obs)
        Y = np.broadcast_to(to_bin(x[self.heads], self.n_bins), (k, len(self.heads)))
        M = (~obs[:, self.heads]).astype(float)
        return X, Y, M

    def observe(self, x: np.ndarray) -> None:
        x = wrap(np.asarray(x, dtype=float).reshape(self.n_vis))
        X, Y, M = self._batch(x, int(self.cfg["n_masks_per_sample"]))
        loss, grads = self.net.loss_grad(X, Y, M)
        self.opt.step(self.net.params, grads)
        self.last_loss = loss
        self.n_seen += 1

    def predict(self, cue: np.ndarray, cue_mask: np.ndarray, n_bins: int, rng) -> np.ndarray:
        if int(n_bins) != self.n_bins:
            raise ValueError(f"{self.name} was trained with n_bins={self.n_bins}, asked for {n_bins}")
        cue_mask = np.asarray(cue_mask, dtype=bool)
        tgt = self.target_indices(cue_mask)
        missing = [int(t) for t in tgt if int(t) not in self.head_of]
        if missing:
            raise ValueError(f"{self.name}: no trained head for target coords {missing} "
                             f"(heads {self.heads.tolist()}, mask_mode {self.masker.mode!r})")
        X = encode_cue(np.atleast_2d(cue), cue_mask)
        P = self.net.probs(X)
        P = P[:, [self.head_of[int(t)] for t in tgt], :]
        return P / P.sum(-1, keepdims=True)

    def n_params(self) -> int:
        return self.net.n_params()

    def optimizer_state_bytes(self) -> int:
        """Adam first/second moments (working memory of the learning rule, not counted in
        memory_bytes, like A1's chain states)."""
        return self.opt.state_bytes()

    @classmethod
    def hp_space(cls) -> list[dict]:
        out = []
        for hidden in ([6], [12], [18], [8, 8]):
            for lr in (3e-3, 1e-2, 3e-2):
                for wd in (0.0, 1e-4):
                    for kin in (None, 8.0):
                        out.append({"hidden": list(hidden), "lr": lr, "wd": wd,
                                    "input_noise_kappa": kin})
        return out
