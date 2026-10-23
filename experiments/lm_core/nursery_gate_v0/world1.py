"""World W1: action-contingent consequences, revision, chaining, a capacity ladder and compositional generalization.

W0 asked the organism to predict a revealed consequence pattern, and an exact store at equal bytes nearly solved it.
W1 restores the parts of the Gate (GATE_SCOPED_v0.md §2-§3) that a cache cannot pass trivially:

ACTIONS   MOUTH (the unchanged, global-phase-invariant decoder) reads one of 4 action codes from the output slot L.
          The world answers success or failure for (cue, action). The organism is never shown the correct action.
          A consequence may enter learning only as a reward gating a SYMMETRIC contrast (NullBroadcast.lean:107,135).
CODES     Action codes are Z4 Fourier patterns on L: the 16 output sites form 4 quarters q = 0..3 and
          code(a)_j = gamma_j + a * q(j) * pi/2. Distinct codes are exactly orthogonal under MOUTH (the decode score of
          a wrong code is 0), so they are as separable as the W0 random codes.
BANDIT    Sets of random-phase cues (as W0) with one rewarded action each: R2 learning, R4 cumulative learning
          (A then B), the R5 revision of one A rule, and the capacity ladder (|A| = 6, 12, 24).
FACTORS   Compositional cues: P splits into two halves (sites 0-7 carry factor f1, sites 8-15 carry f2), each half in
          4 pairs q = 0..3 with code(f)_k = alpha_k + f * q(k) * pi/2, the same Fourier structure as the actions.
          16 combinations; 10 train and 6 are held out (both marginals and every rewarded action covered in training).
            G1  action = f1              (a pairwise copy of half 1 generalizes; nearest-neighbour recall partly does)
            G2  action = (f1 + f2) mod 4 (phase ADDITION per quarter: exp(i theta_1) exp(i theta_2); no pairwise
                                          coupling, lookup, or linear readout of the cue phasors represents it)
CHAIN     R6 recombination: phase A' teaches cue x -> consequence pattern o(x) revealed on L (the W0 prediction task);
          phase B' teaches o presented AS A CUE on P -> rewarded action a(o). Test: present x, score a(o(x)).
          x -> a is never trained; success needs an internal path from the organism's own outcome state to action.

Truth (rules, codes) lives only here, never in organism state. Cue noise is W0's: von Mises kappa = 4, 1/3 masked.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field, replace

import numpy as np

N_ACTIONS = 4
N_SITES = int(os.environ.get("NURSERY_WIDTH", "16"))   # sites per layer (DESIGN 11.51 stage 2); 16 = W1
QUARTER = np.repeat(np.arange(4), N_SITES // 4)          # output site j -> quarter q(j)
PAIR = np.tile(np.repeat(np.arange(4), N_SITES // 8), 2)  # sensory site k -> pair index q(k) within its half


def fourier_codes(base: np.ndarray, q: np.ndarray) -> np.ndarray:
    """codes[v] = base + v * q * pi/2 (wrapped), v = 0..3."""
    return np.stack([(base + v * q * np.pi / 2 + np.pi) % (2 * np.pi) - np.pi for v in range(4)])


@dataclass(frozen=True)
class World1:
    cue_codes: np.ndarray            # (n_cues, 16) on P
    action_codes: np.ndarray         # (4, 16) on L, Fourier codes
    rule: dict                       # cue index -> rewarded action
    sets: dict                       # set name -> list of cue indices
    outcome: dict = field(default_factory=dict)   # chaining: cue index -> consequence pattern (16,) revealed on L
    kappa: float = 4.0
    mask_frac: float = 1.0 / 3.0

    def cues(self, which: str) -> list[int]:
        return list(self.sets[which])

    def present(self, cue: int, rng: np.random.Generator, n: int = 1):
        code = self.cue_codes[cue]
        noisy = (code[None, :] + rng.vonmises(0.0, self.kappa, size=(n, N_SITES)) + np.pi) % (2 * np.pi) - np.pi
        mask = np.ones((n, N_SITES), dtype=bool)
        k = int(round(self.mask_frac * N_SITES))
        for row in range(n):
            mask[row, rng.choice(N_SITES, size=k, replace=False)] = False
        return noisy, mask

    def reward(self, cue: int, action: int) -> bool:
        return int(action) == int(self.rule[cue])

    def consequence(self, cue: int) -> np.ndarray:
        return self.outcome[cue]

    def revise(self, cue: int, new_action: int) -> "World1":
        rule = dict(self.rule)
        rule[cue] = int(new_action)
        return replace(self, rule=rule)


def _actions(rng):
    return fourier_codes(rng.uniform(-np.pi, np.pi, N_SITES), QUARTER)


def _balanced(rng, n):
    a = np.array([i % N_ACTIONS for i in range(n)])
    return rng.permutation(a)


def make_bandit_world(seed: int, n_a: int = 6, n_b: int = 6, n_ladder_max: int = 24) -> World1:
    """Random-phase cues. A = the first n_a of a pool of n_ladder_max cues (so the ladder sizes are nested), B = n_b
    further cues. Rewarded actions are balanced within each set."""
    rng = np.random.default_rng([20260927, 1, seed])
    actions = _actions(rng)
    pool = rng.uniform(-np.pi, np.pi, size=(n_ladder_max + n_b, N_SITES))
    ra = _balanced(rng, n_ladder_max)
    rb = _balanced(rng, n_b)
    rule = {c: int(ra[c]) for c in range(n_ladder_max)}
    rule.update({n_ladder_max + i: int(rb[i]) for i in range(n_b)})
    sets = {"A": list(range(n_a)), "B": list(range(n_ladder_max, n_ladder_max + n_b))}
    for size in (6, 12, 24, 48, 96, 192, 384, 768):   # 48+ exist only in worlds with a larger pool (11.51, 11.54)
        if size <= n_ladder_max:
            sets[f"A{size}"] = list(range(size))
    return World1(cue_codes=pool, action_codes=actions, rule=rule, sets=sets)


def make_factor_world(seed: int, rule_name: str) -> World1:
    """Compositional cues (f1, f2) with cue index 4*f1 + f2. Sets: 'train' (10 combos) and 'test' (6 held out)."""
    rng = np.random.default_rng([20260927, 2, seed])
    actions = _actions(rng)
    alpha = rng.uniform(-np.pi, np.pi, N_SITES)
    half1 = fourier_codes(alpha[:N_SITES // 2], PAIR[:N_SITES // 2])      # (4, 8)
    half2 = fourier_codes(alpha[N_SITES // 2:], PAIR[N_SITES // 2:])
    codes = np.stack([np.concatenate([half1[f1], half2[f2]]) for f1 in range(4) for f2 in range(4)])
    act = (lambda f1, f2: f1) if rule_name == "G1" else (lambda f1, f2: (f1 + f2) % 4)
    rule = {4 * f1 + f2: int(act(f1, f2)) for f1 in range(4) for f2 in range(4)}
    split_rng = np.random.default_rng([20260927, 3, seed])  # the same split for G1 and G2 of a seed
    while True:
        train = sorted(split_rng.choice(16, size=10, replace=False).tolist())
        f1s = [c // 4 for c in train]
        f2s = [c % 4 for c in train]
        g1 = [c // 4 for c in train]
        g2 = [(c // 4 + c % 4) % 4 for c in train]
        if all(min(np.bincount(x, minlength=4)) >= 2 for x in (f1s, f2s, g1, g2)):
            break
    test = [c for c in range(16) if c not in train]
    return World1(cue_codes=codes, action_codes=actions, rule=rule, sets={"train": train, "test": test})


def make_chain_world(seed: int, n: int = 4) -> World1:
    """R6. Cues x_0..x_{n-1} (indices 0..n-1) and outcome states o_0..o_{n-1} (indices n..2n-1). Phase A' reveals
    o(x_i) = the phase pattern of cue o_i on the output slot; phase B' presents o_i as a cue and rewards a(o_i).
    The chained test presents x_i and scores a(o_i)."""
    rng = np.random.default_rng([20260927, 4, seed])
    actions = _actions(rng)
    xs = rng.uniform(-np.pi, np.pi, size=(n, N_SITES))
    os_ = rng.uniform(-np.pi, np.pi, size=(n, N_SITES))
    a = _balanced(rng, n)
    rule = {i: int(a[i]) for i in range(n)}                 # chained truth x_i -> a(o_i)
    rule.update({n + i: int(a[i]) for i in range(n)})       # B': o_i -> a(o_i)
    outcome = {i: os_[i] for i in range(n)}                 # A': x_i -> o_i revealed on L
    return World1(cue_codes=np.concatenate([xs, os_]), action_codes=actions, rule=rule,
                  sets={"x": list(range(n)), "o": list(range(n, 2 * n))}, outcome=outcome)
