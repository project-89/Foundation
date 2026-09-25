"""Small numpy MLP with manual backprop and Adam (shared by D_backprop and the E readout).

Architecture: tanh hidden layers of widths `hidden` (hidden = [] is a linear model), then
n_heads independent softmax heads over n_bins:

    h_0 = X,   h_l = tanh(h_{l-1} W_l + b_l),   logits = h_L Wo + bo  -> (B, n_heads, n_bins)

Loss (mean over rows, summed over the heads a row is scored on):

    loss = -(1/B) sum_{r, k} M[r, k] * log softmax(logits[r, k])[Y[r, k]]

M is a 0/1 (or weight) matrix selecting which heads each row is trained on (the masked
coords of that row). Gradients are checked against central finite differences in
tests/test_digital_baselines.py.
"""

from __future__ import annotations

import numpy as np
from scipy.special import logsumexp


class MLP:
    def __init__(self, n_in: int, hidden, n_heads: int, n_bins: int, rng,
                 out_init_scale: float = 1.0):
        self.n_in = int(n_in)
        self.hidden = [int(h) for h in hidden]
        self.n_heads = int(n_heads)
        self.n_bins = int(n_bins)
        sizes = [self.n_in] + self.hidden
        self.params: list[np.ndarray] = []
        for a, b in zip(sizes[:-1], sizes[1:]):
            self.params.append(rng.standard_normal((a, b)) / np.sqrt(a))   # LeCun init for tanh
            self.params.append(np.zeros(b))
        a = sizes[-1]
        n_out = self.n_heads * self.n_bins
        self.params.append(out_init_scale * rng.standard_normal((a, n_out)) / np.sqrt(a))
        self.params.append(np.zeros(n_out))
        self.n_layers = len(self.hidden)

    # ------------------------------------------------------------------ forward
    def forward(self, X: np.ndarray):
        """Returns logits (B, n_heads, n_bins) and the list of activations [X, h_1, ..., h_L]."""
        acts = [X]
        h = X
        for l in range(self.n_layers):
            h = np.tanh(h @ self.params[2 * l] + self.params[2 * l + 1])
            acts.append(h)
        z = h @ self.params[-2] + self.params[-1]
        return z.reshape(X.shape[0], self.n_heads, self.n_bins), acts

    def log_probs(self, X: np.ndarray) -> np.ndarray:
        logits, _ = self.forward(X)
        return logits - logsumexp(logits, axis=-1, keepdims=True)

    def probs(self, X: np.ndarray) -> np.ndarray:
        return np.exp(self.log_probs(X))

    # ------------------------------------------------------------------ loss + backprop
    def loss_grad(self, X: np.ndarray, Y: np.ndarray, M: np.ndarray):
        """Loss (see module doc) and its gradient w.r.t. every parameter array (same order)."""
        B = X.shape[0]
        logits, acts = self.forward(X)
        logp = logits - logsumexp(logits, axis=-1, keepdims=True)
        Y = np.asarray(Y, dtype=np.int64)
        M = np.asarray(M, dtype=float)
        ll = np.take_along_axis(logp, Y[..., None], axis=-1)[..., 0]           # (B, n_heads)
        loss = -float(np.sum(M * ll)) / B
        d = np.exp(logp)
        np.put_along_axis(d, Y[..., None], np.take_along_axis(d, Y[..., None], -1) - 1.0, axis=-1)
        d *= (M / B)[..., None]
        dz = d.reshape(B, -1)
        grads: list[np.ndarray] = [None] * len(self.params)
        grads[-2] = acts[-1].T @ dz
        grads[-1] = dz.sum(0)
        dh = dz @ self.params[-2].T
        for l in reversed(range(self.n_layers)):
            dpre = dh * (1.0 - acts[l + 1] ** 2)
            grads[2 * l] = acts[l].T @ dpre
            grads[2 * l + 1] = dpre.sum(0)
            if l > 0:
                dh = dpre @ self.params[2 * l].T
        return loss, grads

    def loss(self, X, Y, M) -> float:
        logp = self.log_probs(X)
        ll = np.take_along_axis(logp, np.asarray(Y, dtype=np.int64)[..., None], axis=-1)[..., 0]
        return -float(np.sum(np.asarray(M, dtype=float) * ll)) / X.shape[0]

    # ------------------------------------------------------------------ bookkeeping
    def n_params(self) -> int:
        return int(sum(p.size for p in self.params))


class Adam:
    """Adam with optional L2 penalty wd * p added to the gradient (all parameters)."""

    def __init__(self, params: list[np.ndarray], lr: float, b1: float = 0.9, b2: float = 0.999,
                 eps: float = 1e-8, wd: float = 0.0):
        self.lr, self.b1, self.b2, self.eps, self.wd = float(lr), b1, b2, eps, float(wd)
        self.m = [np.zeros_like(p) for p in params]
        self.v = [np.zeros_like(p) for p in params]
        self.t = 0

    def step(self, params: list[np.ndarray], grads: list[np.ndarray]) -> None:
        self.t += 1
        c1 = 1.0 - self.b1 ** self.t
        c2 = 1.0 - self.b2 ** self.t
        for p, g, m, v in zip(params, grads, self.m, self.v):
            if self.wd:
                g = g + self.wd * p
            m *= self.b1
            m += (1.0 - self.b1) * g
            v *= self.b2
            v += (1.0 - self.b2) * g * g
            p -= self.lr * (m / c1) / (np.sqrt(v / c2) + self.eps)

    def state_bytes(self) -> int:
        return int(sum(8 * (m.size + v.size) for m, v in zip(self.m, self.v)))


def encode_cue(x: np.ndarray, obs: np.ndarray) -> np.ndarray:
    """(cos, sin) of observed coords, zero at masked coords, plus the observed-mask bits.

    x (B, n_vis) angles (values at masked coords are never read), obs bool (B, n_vis) or (n_vis,).
    Returns (B, 3 n_vis).
    """
    x = np.atleast_2d(np.asarray(x, dtype=float))
    obs = np.broadcast_to(np.asarray(obs, dtype=bool), x.shape)
    xs = np.where(obs, x, 0.0)
    c = np.where(obs, np.cos(xs), 0.0)
    s = np.where(obs, np.sin(xs), 0.0)
    return np.concatenate([c, s, obs.astype(float)], axis=1)
