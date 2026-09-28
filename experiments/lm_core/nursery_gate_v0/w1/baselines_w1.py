"""W1 versions of the Gate §5 digital comparison arms (reported, never part of pass/fail).

Both see exactly what the organism sees: the noisy masked cue, the action they took, and success or failure.
Neither is ever shown the rewarded action.

KVReward        exact FIFO store of experienced (observed cue, action, reward) at EQUAL MEMORY BYTES to the organism's
                plastic couplings. Policy: among the K_NN stored cues nearest the query (global-phase-invariant
                |<u, k>| on observed sites), each action scores its Beta(1,1) posterior mean success (s + 1)/(n + 2),
                so an untried action scores 0.5 (optimism is its exploration); the best-scoring action is taken,
                ties broken at random. Evaluation uses the same rule without storing.
ReservoirReward fixed random complex projection of the observed cue (as many features as the organism has hidden units:
                Re, Im, |h|, bias) with a softmax policy trained by REINFORCE with a running-mean baseline. Training
                samples from the policy; evaluation takes the argmax.
"""

from __future__ import annotations

import numpy as np

K_NN = 8


def observed(cue, mask):
    return np.where(mask, np.exp(1j * cue), 0.0)


class KVReward:
    name = "KV(equal-bytes)"
    native = False

    def __init__(self, capacity, frozen=False, seed=0):
        self.cap, self.frozen = int(capacity), frozen
        self.keys, self.acts, self.rews = [], [], []
        self.rng = np.random.default_rng(seed)
        self.log = []

    def _choose(self, u, rng):
        if not self.keys:
            return int(rng.integers(4))
        S = np.abs(np.array(self.keys) @ np.conj(u))
        nn = np.argsort(-S, kind="stable")[:K_NN]
        acts, rews = np.array(self.acts)[nn], np.array(self.rews)[nn]
        score = np.array([(rews[acts == a].sum() + 1.0) / ((acts == a).sum() + 2.0) for a in range(4)])
        best = np.flatnonzero(score == score.max())
        return int(rng.choice(best))

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        u = observed(cue, mask)[0]
        a = self._choose(u, self.rng)
        r = bool(reward_fn(a))
        if not self.frozen:
            self.keys.append(u); self.acts.append(a); self.rews.append(r)
            if len(self.keys) > self.cap:
                self.keys.pop(0); self.acts.pop(0); self.rews.pop(0)
        self.log.append((int(cue_idx), a, int(r)))
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        U = observed(cue, mask)
        return np.array([self._choose(u, rng) for u in U])

    def state(self):
        return {"entries": len(self.keys), "capacity": self.cap}


class ReservoirReward:
    name = "reservoir+policy"
    native = False

    def __init__(self, n_feat=32, lr=0.1, frozen=False, seed=0):
        r = np.random.default_rng(seed)
        self.W = (r.standard_normal((n_feat, 16)) + 1j * r.standard_normal((n_feat, 16))) / np.sqrt(32)
        self.R = np.zeros((4, 3 * n_feat + 1))
        self.lr, self.frozen = lr, frozen
        self.baseline = 0.25
        self.rng = np.random.default_rng(seed + 1)
        self.log = []

    def feats(self, cue, mask):
        h = observed(cue, mask) @ self.W.T
        return np.concatenate([h.real, h.imag, np.abs(h), np.ones((h.shape[0], 1))], axis=1)

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        x = self.feats(cue, mask)[0]
        z = self.R @ x
        p = np.exp(z - z.max()); p /= p.sum()
        a = int(self.rng.choice(4, p=p))
        r = bool(reward_fn(a))
        if not self.frozen:
            g = -p
            g[a] += 1.0
            self.R += self.lr * (float(r) - self.baseline) * np.outer(g, x)
            self.baseline += 0.01 * (float(r) - self.baseline)
        self.log.append((int(cue_idx), a, int(r)))
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        return np.argmax(self.feats(cue, mask) @ self.R.T, axis=1)

    def state(self):
        return {"readout_norm": float(np.linalg.norm(self.R)), "baseline": self.baseline}
