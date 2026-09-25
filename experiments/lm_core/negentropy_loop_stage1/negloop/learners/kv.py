"""Arm F: the strongest memory null. Kernel-weighted nearest neighbours over stored samples.

MEMORY  stores whole stream samples x (n_vis angles). Up to `capacity` samples; beyond it
        eviction='reservoir' (Algorithm R: sample n replaces a uniform slot with probability
        capacity / n, so the memory is a uniform sample of the stream so far) or 'fifo' (the
        most recent `capacity` samples). store_dtype 'uint8' quantises each angle to 256 levels
        on the circle (max error pi/256 = 0.012 rad, 45x below the VonMises(4) noise sd) so a
        sample costs n_vis bytes; 'uint16' / 'float32' / 'float64' are available.
PREDICT for a cue with observed coords O:
          S_n   = sum_{i in O} cos(cue_i - x_{n,i})          (circular similarity, observed only)
          w_n  ∝ exp(kappa_obs * S_n), restricted to the top-k by S_n (k None: all)
          p(b) = sum_n w_n P_bin(b | x_{n,t}, kappa_tgt)    (VonMises kernel density of the
                 neighbours' target angles, integrated exactly over each bin; kappa_tgt None:
                 the neighbours' own bins, a weighted histogram)
          Laplace: p <- (n_eff p + alpha) / (n_eff + n_bins alpha),  n_eff = 1 / sum_n w_n^2
        The weight exp(kappa_obs * S) is a von Mises likelihood of the cue given a stored sample,
        so kappa_obs is the noise-aware matching width (cue noise + pattern noise).
BANDWIDTH bandwidth='auto' (default) selects (kappa_obs, k, kappa_tgt, alpha) from a grid by
        PREQUENTIAL scoring on the stream itself: before a sample is stored, it is masked by the
        same MaskSampler as D (optionally corrupted with VonMises(cue_noise_kappa) cue noise),
        every candidate predicts its masked coords from the current memory, and the candidate's
        exponentially discounted (auto_decay) sum of log2 p(true bin) is updated. predict()
        uses the current best candidate. Only past stream data is used; no val or test data.
        bandwidth='fixed' uses cfg kappa_obs / k / kappa_tgt / alpha.

memory_bytes() = stored samples (n_stored * n_vis * itemsize) + the auto-selection score table
(8 bytes per candidate). n_params() = number of stored angles. thermo() is None.

capacity is NOT in hp_space: it is a memory-matching constraint the runner sets (a larger
capacity always wins on val). hp_space cue_noise_kappa in {None, 8.0}: 8.0 equals the tasks'
kappa_cue (noise-aware matching, task knowledge offered to the null).
"""

from __future__ import annotations

import numpy as np
from scipy.special import ive

from ..api import Learner
from ..metrics import PROB_FLOOR, bin_centers, to_bin, wrap
from .masking import MaskSampler, add_vm_noise

TWO_PI = 2.0 * np.pi

KV_DEFAULTS = {
    "capacity": 4096,
    "eviction": "reservoir",
    "store_dtype": "uint8",
    "bandwidth": "auto",
    "kappa_obs": 2.0,             # fixed mode, and auto mode before auto_min_stored samples
    "k": None,
    "kappa_tgt": 8.0,
    "alpha": 1.0,
    "kappa_obs_grid": [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0],
    "k_grid": [None, 256, 64, 16],
    "kappa_tgt_grid": [2.0, 4.0, 8.0, 16.0, None],
    "alpha_grid": [0.25, 1.0, 4.0],
    "auto_decay": 0.998,          # prequential score discount per sample (horizon ~ 500)
    "auto_min_stored": 20,
    "cue_noise_kappa": None,      # VonMises cue noise added to prequential cues (None: clean)
    "n_bins": 16,
    "target_idx": None,
    "mask_mode": None,
    "n_mask": None,
    "p_task": 0.5,
}

_DTYPES = {"uint8": (np.uint8, 256), "uint16": (np.uint16, 65536),
           "float32": (np.float32, None), "float64": (np.float64, None)}

_TABLE_CACHE: dict = {}
TABLE_SIZE = 8192
N_HARM = 400


def vm_bin_table(kappa: float, n_bins: int) -> np.ndarray:
    """G(d) on the grid d_j = -pi + 2 pi j / TABLE_SIZE: probability that a VonMises(x, kappa)
    angle falls in the bin of width 2 pi / n_bins centred at c, with d = x - c.

        G(d) = w / 2pi + (2 / pi) sum_k A_k(kappa) cos(k d) sin(k w / 2) / k,  w = 2 pi / n_bins.
    """
    key = (float(kappa), int(n_bins))
    if key not in _TABLE_CACHE:
        w = TWO_PI / n_bins
        k = np.arange(1, N_HARM + 1)
        A = ive(k, kappa) / ive(0, kappa)
        d = -np.pi + TWO_PI * np.arange(TABLE_SIZE) / TABLE_SIZE
        coef = A * np.sin(k * w / 2.0) / k
        G = w / TWO_PI + (2.0 / np.pi) * (np.cos(np.outer(d, k)) @ coef)
        _TABLE_CACHE[key] = np.maximum(G, 0.0)
    return _TABLE_CACHE[key]


def vm_bin_prob(d: np.ndarray, kappa: float | None, n_bins: int) -> np.ndarray:
    """P(bin | stored angle) with d = stored angle - bin centre (any shape)."""
    if kappa is None:
        raise ValueError("kappa None (one-hot) is handled by onehot_bins")
    d = wrap(d)
    tab = vm_bin_table(kappa, n_bins)
    u = (d + np.pi) / TWO_PI * TABLE_SIZE
    i0 = np.floor(u).astype(np.int64)
    fr = u - i0
    i0 %= TABLE_SIZE
    return tab[i0] * (1.0 - fr) + tab[(i0 + 1) % TABLE_SIZE] * fr


def onehot_bins(x: np.ndarray, n_bins: int) -> np.ndarray:
    """(n,) angles -> (n, n_bins) one-hot of metrics.to_bin (kappa_tgt None: weighted histogram)."""
    out = np.zeros((len(x), n_bins))
    out[np.arange(len(x)), to_bin(x, n_bins)] = 1.0
    return out


def reservoir_slot(n_seen: int, capacity: int, rng) -> int | None:
    """Algorithm R. n_seen counts the new sample (1-based). Returns the slot to write or None."""
    if n_seen <= capacity:
        return n_seen - 1
    j = int(rng.integers(0, n_seen))
    return j if j < capacity else None


class FKV(Learner):
    name = "F_kv"
    defaults = dict(KV_DEFAULTS)

    def __init__(self, n_vis: int, cfg: dict, seed: int):
        super().__init__(n_vis, cfg, seed)
        c = self.cfg
        self.capacity = int(c["capacity"])
        if c["store_dtype"] not in _DTYPES:
            raise ValueError(f"unknown store_dtype {c['store_dtype']!r}")
        self.dtype, self.levels = _DTYPES[c["store_dtype"]]
        self.mem = np.zeros((self.capacity, self.n_vis), dtype=self.dtype)
        self.n_stored = 0
        self.n_bins = int(c["n_bins"])
        self.evict_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 41]))
        self.masker = MaskSampler(self.n_vis, c, np.random.default_rng(
            np.random.SeedSequence([self.seed, 42])))
        self.noise_rng = np.random.default_rng(np.random.SeedSequence([self.seed, 43]))
        self.auto = c["bandwidth"] == "auto"
        if c["bandwidth"] not in ("auto", "fixed"):
            raise ValueError(f"unknown bandwidth mode {c['bandwidth']!r}")
        self.ko_grid = [float(v) for v in c["kappa_obs_grid"]]
        self.k_grid = list(c["k_grid"])
        self.kt_grid = [None if v is None else float(v) for v in c["kappa_tgt_grid"]]
        self.a_grid = [float(v) for v in c["alpha_grid"]]
        shape = (len(self.ko_grid), len(self.k_grid), len(self.kt_grid), len(self.a_grid))
        self.score = np.zeros(shape)
        self.n_scored = 0

    # ------------------------------------------------------------------ storage
    def _encode(self, x: np.ndarray) -> np.ndarray:
        if self.levels is None:
            return x.astype(self.dtype)
        q = np.floor((wrap(x) + np.pi) / TWO_PI * self.levels + 0.5).astype(np.int64) % self.levels
        return q.astype(self.dtype)

    def stored(self) -> np.ndarray:
        """Stored samples as float angles, (n_stored, n_vis)."""
        raw = self.mem[: self.n_stored]
        if self.levels is None:
            return raw.astype(float)
        return wrap(raw.astype(float) * (TWO_PI / self.levels) - np.pi)

    def _store(self, x: np.ndarray) -> None:
        n = self.n_seen + 1
        if self.cfg["eviction"] == "fifo":
            slot = (n - 1) % self.capacity
        elif self.cfg["eviction"] == "reservoir":
            slot = reservoir_slot(n, self.capacity, self.evict_rng)
        else:
            raise ValueError(f"unknown eviction {self.cfg['eviction']!r}")
        if slot is not None:
            self.mem[slot] = self._encode(x)
            if slot == self.n_stored:          # slots fill in order until the memory is full
                self.n_stored += 1

    # ------------------------------------------------------------------ bandwidth choice
    def current_choice(self) -> dict:
        c = self.cfg
        if self.auto and self.n_scored > 0:
            i, j, l, a = np.unravel_index(int(np.argmax(self.score)), self.score.shape)
            return {"kappa_obs": self.ko_grid[i], "k": self.k_grid[j],
                    "kappa_tgt": self.kt_grid[l], "alpha": self.a_grid[a]}
        return {"kappa_obs": float(c["kappa_obs"]), "k": c["k"],
                "kappa_tgt": None if c["kappa_tgt"] is None else float(c["kappa_tgt"]),
                "alpha": float(c["alpha"])}

    def _prequential(self, x: np.ndarray) -> None:
        X = self.stored()
        n = X.shape[0]
        obs = self.masker.sample()
        cue = add_vm_noise(x, obs, self.cfg["cue_noise_kappa"], self.noise_rng)
        oi = np.flatnonzero(obs)
        S = np.cos(cue[oi][None, :] - X[:, oi]).sum(1)                      # (n,)
        order = np.argsort(-S, kind="stable")
        Ss = S[order]
        lw = np.outer(self.ko_grid, Ss - Ss[0])                               # (Go, n)
        w = np.exp(lw)
        cw = np.cumsum(w, axis=1)
        cw2 = np.cumsum(w * w, axis=1)
        kidx = np.array([n - 1 if k is None else min(int(k), n) - 1 for k in self.k_grid])
        Wk = cw[:, kidx]                                                      # (Go, Gk)
        neff = Wk ** 2 / cw2[:, kidx]
        centers = bin_centers(self.n_bins)
        ll = np.zeros(self.score.shape)
        tgt = np.flatnonzero(~obs)
        for t in tgt:
            b = int(to_bin(x[t], self.n_bins))
            xt = X[order, t]
            hit = (to_bin(xt, self.n_bins) == b).astype(float)
            V = np.stack([hit if kt is None else vm_bin_prob(xt - centers[b], kt, self.n_bins)
                          for kt in self.kt_grid], axis=1)                                 # (n, Gt)
            num = np.cumsum(w[:, :, None] * V[None, :, :], axis=1)[:, kidx, :]            # (Go, Gk, Gt)
            p = num / Wk[:, :, None]
            a = np.asarray(self.a_grid)
            ne = neff[:, :, None, None]
            ps = (ne * p[..., None] + a) / (ne + self.n_bins * a)                          # (Go,Gk,Gt,Ga)
            ll += np.log2(np.maximum(ps, PROB_FLOOR))
        self.score = float(self.cfg["auto_decay"]) * self.score + ll / len(tgt)
        self.n_scored += 1

    # ------------------------------------------------------------------ contract
    def observe(self, x: np.ndarray) -> None:
        x = wrap(np.asarray(x, dtype=float).reshape(self.n_vis))
        if self.auto and self.n_stored >= int(self.cfg["auto_min_stored"]):
            self._prequential(x)
        self._store(x)
        self.n_seen += 1

    def predict_with(self, cue, cue_mask, n_bins: int, kappa_obs: float, k, kappa_tgt,
                     alpha: float) -> np.ndarray:
        cue = np.atleast_2d(np.asarray(cue, dtype=float))
        cue_mask = np.asarray(cue_mask, dtype=bool)
        m = cue.shape[0]
        tgt = self.target_indices(cue_mask)
        if self.n_stored == 0:
            return np.full((m, len(tgt), n_bins), 1.0 / n_bins)
        X = self.stored()
        n = X.shape[0]
        oi = np.flatnonzero(cue_mask)
        cc = np.where(cue_mask, cue, 0.0)[:, oi]
        S = np.cos(cc) @ np.cos(X[:, oi]).T + np.sin(cc) @ np.sin(X[:, oi]).T     # (m, n)
        lw = kappa_obs * (S - S.max(1, keepdims=True))
        if k is not None and int(k) < n:
            thr = np.partition(S, n - int(k), axis=1)[:, n - int(k)][:, None]
            lw = np.where(S >= thr, lw, -np.inf)
        w = np.exp(lw)
        w /= w.sum(1, keepdims=True)
        neff = 1.0 / np.sum(w * w, axis=1)
        centers = bin_centers(n_bins)
        out = np.empty((m, len(tgt), n_bins))
        for j, t in enumerate(tgt):
            if kappa_tgt is None:
                tab = onehot_bins(X[:, t], n_bins)
            else:
                tab = vm_bin_prob(X[:, t][:, None] - centers[None, :], kappa_tgt, n_bins)  # (n, n_bins)
                tab /= tab.sum(1, keepdims=True)
            p = w @ tab
            out[:, j] = (neff[:, None] * p + alpha) / (neff[:, None] + n_bins * alpha)
        return out / out.sum(-1, keepdims=True)

    def predict(self, cue: np.ndarray, cue_mask: np.ndarray, n_bins: int, rng) -> np.ndarray:
        ch = self.current_choice()
        return self.predict_with(cue, cue_mask, int(n_bins), ch["kappa_obs"], ch["k"],
                                 ch["kappa_tgt"], ch["alpha"])

    def n_params(self) -> int:
        return max(1, self.n_stored * self.n_vis)

    def memory_bytes(self) -> int:
        b = self.n_stored * self.n_vis * np.dtype(self.dtype).itemsize
        if self.auto:
            b += 8 * self.score.size
        return max(1, int(b))

    @classmethod
    def hp_space(cls) -> list[dict]:
        out = []
        for cn in (None, 8.0):
            for ev in ("reservoir", "fifo"):
                for dec in (0.99, 0.998, 1.0):
                    out.append({"cue_noise_kappa": cn, "eviction": ev, "auto_decay": dec})
        return out
