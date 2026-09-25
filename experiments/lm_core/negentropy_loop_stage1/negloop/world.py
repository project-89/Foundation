"""Worlds and tasks T1 / T2 / T3.

GENERATIVE MODEL (one class covers all three tasks). The visible coords are split into blocks;
each block b has P_b prototype phase vectors. A world is a list of allowed block-prototype
combinations c = (a_1, ..., a_nb) with weights pi_c. A clean pattern is

    c ~ pi,   x_i = mu_{c,i} + e_i,   e_i ~ VonMises(0, kappa)   (independent across i)

T1: one block (all 6 coords), P = 4 prototypes, combos = each prototype, uniform.
T2: three T1-style worlds A, B, A' (A' = A with `n_revise` prototypes replaced).
T3: two blocks {0,1,2}, {3,4,5}, P = 4 per block; training uses a subset of combos, the test
    uses HELD-OUT combos (a random Latin transversal (a, sigma(a))).

CUES. From a fresh clean pattern x, observed coords get additional independent noise
    cue_i = x_i + VonMises(0, kappa_cue),  i observed;   cue_i = 0.0 at masked coords
(0.0 is written at masked coords so no arm can ever see a true target value). The targets are
the CLEAN x at masked coords. The mask is FIXED per task (identical for all arms and items):
    T1, T2: targets = coords (4, 5);   T3: targets = coords (2, 5) (one per block).

BAYES (exact). cue_i | c has density f(y - mu_ci) where f = VM(kappa) * VM(kappa_cue)
(circular convolution), evaluated exactly by its Fourier series
    f(y) = (1/2pi) [1 + 2 sum_n A_n(kappa) A_n(kappa_cue) cos(n y)],  A_n = I_n / I_0,
posterior w_c ∝ pi_c prod_obs f(cue_i - mu_ci), and each target's bin probability
    P(bin | c) = int_bin VM(t; mu_ct, kappa) dt,
integrated exactly by the Fourier series of the von Mises density. Truncation at n = 120
harmonics (error < 1e-20 for kappa <= 20).
"""

from __future__ import annotations

import numpy as np
from scipy.special import ive, logsumexp

from .metrics import bin_edges, empirical_prior, wrap

TWO_PI = 2.0 * np.pi
N_HARM = 120


def vm_A(kappa: float | None, n_harm: int = N_HARM) -> np.ndarray:
    """A_n(kappa) = I_n(kappa) / I_0(kappa), n = 1..n_harm. kappa None/inf -> no noise (A_n = 1)."""
    n = np.arange(1, n_harm + 1)
    if kappa is None or np.isinf(kappa):
        return np.ones(n_harm)
    return ive(n, kappa) / ive(0, kappa)


def fourier_logdensity(y, A: np.ndarray) -> np.ndarray:
    """log of (1/2pi)[1 + 2 sum_n A_n cos(n y)] (a circular density given its coefficients)."""
    y = np.asarray(y, dtype=float)
    n = np.arange(1, len(A) + 1)
    s = 1.0 + 2.0 * np.tensordot(np.cos(y[..., None] * n), A, axes=([-1], [0]))
    return np.log(np.maximum(s, 1e-300)) - np.log(TWO_PI)


def fourier_bin_probs(mu, A: np.ndarray, n_bins: int) -> np.ndarray:
    """P(bin k) for a circular density with mean direction mu and coefficients A. (..., n_bins)."""
    mu = np.asarray(mu, dtype=float)
    e = bin_edges(n_bins)
    n = np.arange(1, len(A) + 1)
    # antiderivative F(t) = t/2pi + (1/pi) sum_n A_n sin(n (t - mu)) / n
    d = e[None, :] - mu.reshape(-1, 1)                              # (M, n_bins + 1)
    S = np.tensordot(np.sin(d[..., None] * n) / n, A, axes=([-1], [0]))
    F = e[None, :] / TWO_PI + S / np.pi
    P = np.diff(F, axis=1)
    P = np.maximum(P, 0.0)
    P /= P.sum(1, keepdims=True)
    return P.reshape(mu.shape + (n_bins,))


class PrototypeWorld:
    """Mixture of block-prototype phase patterns with von Mises noise (see module doc)."""

    def __init__(self, n_vis: int, blocks, protos, combos, weights=None, kappa: float = 4.0,
                 kappa_cue: float | None = 8.0, name: str = "world"):
        self.n_vis = int(n_vis)
        self.blocks = [np.asarray(b, dtype=int) for b in blocks]
        self.protos = [np.asarray(p, dtype=float) for p in protos]    # per block (P_b, |block|)
        self.combos = np.asarray(combos, dtype=int).reshape(-1, len(self.blocks))
        C = len(self.combos)
        w = np.ones(C) if weights is None else np.asarray(weights, dtype=float)
        self.weights = w / w.sum()
        self.kappa = float(kappa)
        self.kappa_cue = kappa_cue
        self.name = name
        mu = np.zeros((C, self.n_vis))
        for bi, blk in enumerate(self.blocks):
            mu[:, blk] = self.protos[bi][self.combos[:, bi]]
        self.mu = wrap(mu)                                             # (C, n_vis)
        self._A_x = vm_A(self.kappa)
        self._A_cue = self._A_x * vm_A(kappa_cue)
        self._binprob_cache = {}

    # -- sampling -------------------------------------------------------------
    def sample(self, n: int, rng, return_labels: bool = False):
        c = rng.choice(len(self.combos), size=n, p=self.weights)
        x = wrap(self.mu[c] + rng.vonmises(0.0, self.kappa, size=(n, self.n_vis)))
        return (x, c) if return_labels else x

    def make_cues(self, x, cue_mask, rng) -> np.ndarray:
        cue_mask = np.asarray(cue_mask, dtype=bool)
        x = np.asarray(x, dtype=float)
        cue = np.zeros_like(x)
        noise = (rng.vonmises(0.0, self.kappa_cue, size=x.shape)
                 if self.kappa_cue is not None else np.zeros_like(x))
        cue[:, cue_mask] = wrap(x[:, cue_mask] + noise[:, cue_mask])
        return cue

    # -- densities ------------------------------------------------------------
    def log_density(self, x) -> np.ndarray:
        """log q(x) of clean patterns, (M,)."""
        x = np.atleast_2d(x)
        lk = self.kappa * np.cos(x[:, None, :] - self.mu[None]) - np.log(TWO_PI * ive(0, self.kappa)) - self.kappa
        return logsumexp(np.log(self.weights)[None] + lk.sum(-1), axis=1)

    def cue_loglik(self, cue, cue_mask) -> np.ndarray:
        """log p(observed cue coords | combo), (m, C)."""
        cue_mask = np.asarray(cue_mask, dtype=bool)
        obs = np.flatnonzero(cue_mask)
        d = np.asarray(cue)[:, None, obs] - self.mu[None, :, obs]     # (m, C, n_obs)
        return fourier_logdensity(d, self._A_cue).sum(-1)

    def posterior(self, cue, cue_mask) -> np.ndarray:
        lp = np.log(self.weights)[None] + self.cue_loglik(cue, cue_mask)
        return np.exp(lp - logsumexp(lp, axis=1, keepdims=True))

    def target_binprobs(self, target_idx, n_bins: int) -> np.ndarray:
        """P(bin | combo) for each target coord, (C, n_target, n_bins)."""
        key = (tuple(int(t) for t in target_idx), n_bins)
        if key not in self._binprob_cache:
            mu_t = self.mu[:, np.asarray(target_idx)]
            self._binprob_cache[key] = fourier_bin_probs(mu_t, self._A_x, n_bins)
        return self._binprob_cache[key]

    def bayes_predict(self, cue, cue_mask, n_bins: int = 16) -> np.ndarray:
        """Exact posterior predictive bin probabilities, (m, n_target, n_bins)."""
        cue_mask = np.asarray(cue_mask, dtype=bool)
        tgt = np.flatnonzero(~cue_mask)
        w = self.posterior(cue, cue_mask)                              # (m, C)
        bp = self.target_binprobs(tgt, n_bins)                         # (C, n_t, n_bins)
        return np.einsum("mc,ctb->mtb", w, bp)


# ---------------------------------------------------------------------------
# Tasks
# ---------------------------------------------------------------------------

TASK_DEFAULTS = {
    "n_vis": 6,
    "n_bins": 16,
    "P": 4,
    "kappa": 4.0,
    "kappa_cue": 8.0,
    "n_train": 3000,
    "n_val": 300,
    "n_test": 600,
    # T2
    "n_revise": 2,
    # T3
    "n_transversals": 1,
}


def _rng(seed: int, k: int):
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(k)]))


def _eval_set(world, n, cue_mask, rng):
    x, lab = world.sample(n, rng, return_labels=True)
    cue = world.make_cues(x, cue_mask, rng)
    tgt = np.flatnonzero(~cue_mask)
    return (cue, cue_mask.copy(), x[:, tgt].copy()), lab


def _t1_world(n_vis, P, kappa, kappa_cue, rng, name, protos=None):
    if protos is None:
        protos = rng.uniform(-np.pi, np.pi, size=(P, n_vis))
    return PrototypeWorld(n_vis, [np.arange(n_vis)], [protos], np.arange(P)[:, None],
                          kappa=kappa, kappa_cue=kappa_cue, name=name)


def make_task(name: str, cfg: dict | None = None, seed: int = 0) -> dict:
    """Build task T1, T2 or T3. See module docstring and ARCHITECTURE.md for the key list."""
    c = dict(TASK_DEFAULTS)
    c.update(cfg or {})
    n_vis, n_bins, P = int(c["n_vis"]), int(c["n_bins"]), int(c["P"])
    kappa, kappa_cue = float(c["kappa"]), c["kappa_cue"]
    n_train, n_val, n_test = int(c["n_train"]), int(c["n_val"]), int(c["n_test"])
    r_world, r_train, r_val, r_test = (_rng(seed, k) for k in range(4))
    task = {"name": name, "cfg": c, "seed": seed, "n_vis": n_vis, "n_bins": n_bins}

    if name in ("T1", "T2"):
        tgt = np.array(c.get("target_idx", [n_vis - 2, n_vis - 1]))
    elif name == "T3":
        half = n_vis // 2
        tgt = np.array(c.get("target_idx", [half - 1, n_vis - 1]))
    else:
        raise ValueError(f"unknown task {name}")
    cue_mask = np.ones(n_vis, dtype=bool)
    cue_mask[tgt] = False
    task["target_idx"] = tgt
    task["cue_mask"] = cue_mask

    if name == "T1":
        world = _t1_world(n_vis, P, kappa, kappa_cue, r_world, "T1")
        stream, lab = world.sample(n_train, r_train, return_labels=True)
        task["train_stream"] = stream
        task["train_labels"] = lab
        task["val"], task["val_labels"] = _eval_set(world, n_val, cue_mask, r_val)
        task["test"], task["test_labels"] = _eval_set(world, n_test, cue_mask, r_test)
        task["prior"] = empirical_prior(stream, tgt, n_bins)
        task["world"] = world
        task["test_world"] = world
        task["worlds"] = {"T1": world}
        return task

    if name == "T2":
        A = _t1_world(n_vis, P, kappa, kappa_cue, r_world, "A")
        B = _t1_world(n_vis, P, kappa, kappa_cue, r_world, "B")
        protos_ap = A.protos[0].copy()
        revise = r_world.choice(P, size=int(c["n_revise"]), replace=False)
        protos_ap[revise] = r_world.uniform(-np.pi, np.pi, size=(len(revise), n_vis))
        Ap = _t1_world(n_vis, P, kappa, kappa_cue, r_world, "Aprime", protos=protos_ap)
        lens = [int(c.get("n_A", n_train // 3)), int(c.get("n_B", n_train // 3)),
                int(c.get("n_Aprime", n_train - 2 * (n_train // 3)))]
        worlds = {"A": A, "B": B, "Aprime": Ap}
        parts, labs, segs, start = [], [], [], 0
        for wname, L in zip(("A", "B", "Aprime"), lens):
            s, l = worlds[wname].sample(L, r_train, return_labels=True)
            parts.append(s)
            labs.append(l)
            segs.append({"name": wname, "start": start, "end": start + L})
            start += L
        stream = np.concatenate(parts)
        task["train_stream"] = stream
        task["train_labels"] = np.concatenate(labs)
        task["segments"] = segs
        task["worlds"] = worlds
        task["revised_prototypes"] = revise
        task["val_sets"], task["test_sets"], task["priors"] = {}, {}, {}
        for wname, seg in zip(("A", "B", "Aprime"), segs):
            task["val_sets"][wname], _ = _eval_set(worlds[wname], n_val, cue_mask, r_val)
            task["test_sets"][wname], _ = _eval_set(worlds[wname], n_test, cue_mask, r_test)
            task["priors"][wname] = empirical_prior(stream[seg["start"]:seg["end"]], tgt, n_bins)
        e = [s["end"] for s in segs]
        task["eval_points"] = [
            {"label": "A_after_A", "after_n": e[0], "world": "A"},
            {"label": "A_after_B", "after_n": e[1], "world": "A"},
            {"label": "B_after_B", "after_n": e[1], "world": "B"},
            {"label": "Aprime_after_Aprime", "after_n": e[2], "world": "Aprime"},
        ]
        task["val"] = task["val_sets"]["Aprime"]
        task["test"] = task["test_sets"]["Aprime"]
        task["prior"] = task["priors"]["Aprime"]
        task["world"] = Ap
        task["test_world"] = Ap
        return task

    # T3
    half = n_vis // 2
    blocks = [np.arange(half), np.arange(half, n_vis)]
    protos = [r_world.uniform(-np.pi, np.pi, size=(P, len(b))) for b in blocks]
    all_combos = np.array([(a, b) for a in range(P) for b in range(P)])
    held = set()
    for _ in range(int(c["n_transversals"])):
        while True:
            sigma = r_world.permutation(P)
            cand = {(a, int(sigma[a])) for a in range(P)}
            if not (cand & held):
                held |= cand
                break
    held_arr = np.array(sorted(held))
    train_arr = np.array([tuple(cb) for cb in all_combos if tuple(cb) not in held])
    w_train = PrototypeWorld(n_vis, blocks, protos, train_arr, kappa=kappa, kappa_cue=kappa_cue,
                             name="T3_train")
    w_held = PrototypeWorld(n_vis, blocks, protos, held_arr, kappa=kappa, kappa_cue=kappa_cue,
                            name="T3_heldout")
    w_fact = PrototypeWorld(n_vis, blocks, protos, all_combos, kappa=kappa, kappa_cue=kappa_cue,
                            name="T3_factorized")
    stream, lab = w_train.sample(n_train, r_train, return_labels=True)
    task["train_stream"] = stream
    task["train_labels"] = lab
    task["train_combos"] = train_arr
    task["heldout_combos"] = held_arr
    task["blocks"] = blocks
    task["val"], task["val_labels"] = _eval_set(w_train, n_val, cue_mask, r_val)
    task["val_heldout"], _ = _eval_set(w_held, n_val, cue_mask, r_val)
    task["test"], task["test_labels"] = _eval_set(w_held, n_test, cue_mask, r_test)
    task["prior"] = empirical_prior(stream, tgt, n_bins)
    task["world"] = w_held
    task["test_world"] = w_held
    task["compositional_world"] = w_fact
    task["worlds"] = {"train": w_train, "heldout": w_held, "factorized": w_fact}
    return task
