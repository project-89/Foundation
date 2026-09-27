"""Gate §5 comparison arms that are NOT the oscillator organism (reported, never part of pass/fail).

KVStore   the "KV organism": an exact store of experienced (observed cue, observed consequence) at EQUAL MEMORY
          BYTES to the organism's plastic couplings, oldest entry evicted when full. It answers with the outcome of
          the stored cue nearest to the query (global-phase-invariant correlation on observed sites).
Reservoir a fixed random complex projection of the observed cue (as many features as the organism has hidden
          units) with an online softmax readout trained once per episode on the observed consequence.
Both see exactly what the organism sees: the noisy masked cue and, after acting, the consequence. Neither gets
answer labels beyond that consequence.
"""
from __future__ import annotations

import numpy as np

from organism import decode


def observed(cue, mask):
    return np.where(mask, np.exp(1j * cue), 0.0)


class KVStore:
    name = "KV(equal-bytes)"
    native = False

    def __init__(self, capacity, shuffle=False, frozen=False, seed=0):
        self.cap, self.shuffle, self.frozen = int(capacity), shuffle, frozen
        self.keys, self.vals = [], []
        self.rng = np.random.default_rng(seed)
        self.log = []

    def episode(self, org, cue_idx, cue, mask, consequence, world):
        if self.frozen:
            return
        if self.shuffle:
            consequence = world.outcome_codes[self.rng.integers(len(world.outcome_codes))]
        y = int(decode(np.exp(1j * consequence[None, :]), world.outcome_codes)[0])
        self.keys.append(observed(cue, mask)[0]); self.vals.append(y)
        if len(self.keys) > self.cap:
            self.keys.pop(0); self.vals.pop(0)

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        U = observed(cue, mask)
        if not self.keys:
            return rng.integers(len(world.outcome_codes), size=U.shape[0])
        K = np.array(self.keys)
        S = np.abs(U @ np.conj(K).T)          # |<u, k>| : global-phase invariant match
        return np.array(self.vals)[np.argmax(S, axis=1)]

    def state(self):
        return {"entries": len(self.keys), "capacity": self.cap}


class Reservoir:
    name = "reservoir+readout"
    native = False

    def __init__(self, n_feat=32, lr=0.1, shuffle=False, frozen=False, seed=0):
        r = np.random.default_rng(seed)
        self.W = (r.standard_normal((n_feat, 16)) + 1j * r.standard_normal((n_feat, 16))) / np.sqrt(32)
        self.R = np.zeros((4, 3 * n_feat + 1))
        self.lr, self.shuffle, self.frozen = lr, shuffle, frozen
        self.rng = np.random.default_rng(seed + 1)
        self.log = []

    def feats(self, cue, mask):
        h = observed(cue, mask) @ self.W.T
        return np.concatenate([h.real, h.imag, np.abs(h), np.ones((h.shape[0], 1))], axis=1)

    def episode(self, org, cue_idx, cue, mask, consequence, world):
        if self.frozen:
            return
        if self.shuffle:
            consequence = world.outcome_codes[self.rng.integers(len(world.outcome_codes))]
        y = int(decode(np.exp(1j * consequence[None, :]), world.outcome_codes)[0])
        x = self.feats(cue, mask)[0]
        z = self.R @ x
        p = np.exp(z - z.max()); p /= p.sum()
        p[y] -= 1.0
        self.R -= self.lr * np.outer(p, x)

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        return np.argmax(self.feats(cue, mask) @ self.R.T, axis=1)

    def state(self):
        return {"readout_norm": float(np.linalg.norm(self.R))}
