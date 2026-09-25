"""Self-supervised masking shared by the trained baselines (D, E readout, F bandwidth tuning).

Each incoming stream sample x is split into an observed part (the cue) and a masked part (the
targets) by a mask drawn from the same distribution as the evaluation protocol. world.py uses
ONE FIXED mask per task (T1/T2 targets (4, 5); T3 targets (2, 5)), so the matching training
distribution is that fixed mask. Learners are constructed without the task, so the runner must
pass it through cfg:

    cfg["target_idx"] = task["target_idx"].tolist()

mask_mode
  'task'   (default when target_idx is given): every training sample masks exactly target_idx.
           This is the test protocol's mask distribution (a point mass). It gives the arm an
           advantage the energy arms do not have: they learn the joint without knowing which
           coords will be queried.
  'random' (default when target_idx is None): a uniformly random subset of n_mask coords
           (n_mask = len(target_idx) if given, else 2). Same mask size as the test protocol; the
           test mask is in its support.
  'mixed'  : 'task' with probability p_task (default 0.5), otherwise 'random'.

sample() returns the OBSERVED mask (bool (n_vis,), True = observed), matching cue_mask.
head_coords() is the set of coords that can ever be targets under this distribution.
"""

from __future__ import annotations

import numpy as np


class MaskSampler:
    def __init__(self, n_vis: int, cfg: dict, rng):
        self.n_vis = int(n_vis)
        self.rng = rng
        tgt = cfg.get("target_idx")
        self.target_idx = None if tgt is None else np.sort(np.asarray(tgt, dtype=int))
        mode = cfg.get("mask_mode")
        if mode is None:
            mode = "task" if self.target_idx is not None else "random"
        if mode in ("task", "mixed") and self.target_idx is None:
            raise ValueError(f"mask_mode={mode!r} needs cfg['target_idx'] (pass task['target_idx'])")
        if mode not in ("task", "random", "mixed"):
            raise ValueError(f"unknown mask_mode {mode!r}")
        self.mode = mode
        n_mask = cfg.get("n_mask")
        if n_mask is None:
            n_mask = len(self.target_idx) if self.target_idx is not None else 2
        self.n_mask = int(n_mask)
        if not 1 <= self.n_mask < self.n_vis:
            raise ValueError(f"n_mask must be in [1, n_vis - 1], got {self.n_mask}")
        self.p_task = float(cfg.get("p_task", 0.5))

    def head_coords(self) -> np.ndarray:
        """Coords that can be masked (targets) under this distribution, increasing order."""
        if self.mode == "task":
            return self.target_idx.copy()
        return np.arange(self.n_vis)

    def sample(self) -> np.ndarray:
        """Observed mask, bool (n_vis,), True = observed."""
        obs = np.ones(self.n_vis, dtype=bool)
        use_task = self.mode == "task" or (self.mode == "mixed" and self.rng.random() < self.p_task)
        if use_task:
            obs[self.target_idx] = False
        else:
            obs[self.rng.choice(self.n_vis, size=self.n_mask, replace=False)] = False
        return obs


def add_vm_noise(x: np.ndarray, obs: np.ndarray, kappa, rng) -> np.ndarray:
    """Copy of x with VonMises(0, kappa) noise added at observed coords (kappa None: no noise)."""
    x = np.array(x, dtype=float, copy=True)
    if kappa is None:
        return x
    idx = np.flatnonzero(obs)
    x[idx] = x[idx] + rng.vonmises(0.0, float(kappa), size=len(idx))
    return (x + np.pi) % (2.0 * np.pi) - np.pi
