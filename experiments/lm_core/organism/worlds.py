"""
THE WORLDS
==========

The organism never sees "the truth". It sees a cue, it acts, and a world tells it only whether the action was
right. This file builds those worlds: the cues, the four possible actions, and the hidden rule that says which
action is rewarded for which cue. The truth (rules, codes) lives only here, never inside the organism.

It is a port of experiments/lm_core/nursery_gate_v0/world1.py ("W1"), with one change: the width (how many units
the sensory layer and the mouth have) is a parameter, default 16, instead of being read from the NURSERY_WIDTH
environment variable when the file is imported. Every random stream is the same as in world1.py, so for the same
seed and width a world built here equals world1's world exactly (tests/test_harness_twin.py checks this at widths
16 and 64).


WHAT A CUE AND AN ACTION ARE
----------------------------

Both are phase patterns, one phase (an angle in radians) per unit, `width` units long:

    cue     a pattern on the SENSORY layer. The organism sees a noisy copy: every presentation adds von Mises noise
            (concentration kappa = 4, roughly 0.5 radians of jitter) and hides a third of the units (the "mask":
            masked-out units carry no cue).
    action  a pattern on the MOUTH. There are 4 actions. They are "Fourier" codes: the mouth is split into 4
            quarters q = 0..3, and action a is the base pattern gamma plus a * q * pi/2 on each unit of quarter q.
            Two different actions are therefore exactly orthogonal under the mouth's decoder, so no action is
            easier to confuse with another than any other.


THE THREE KINDS OF WORLD
------------------------

make_bandit_world   random cues, one rewarded action each. This is the world of "learn a first set A of cues",
                    "then a second set B and keep A", "one cue's rule changes" (World1.revise), and the capacity
                    ladder (A6 < A12 < A24 < ... are nested: each is the first n cues of one pool).
make_factor_world   compositional cues. A cue is a pair (f1, f2) of two factors with 4 values each: the first half
                    of the sensory units carries f1, the second half f2, each as a Fourier code like the actions.
                    16 combinations, 10 used for training and 6 held out. Two rules:
                      G1  action = f1                  (a copy of one half)
                      G2  action = (f1 + f2) mod 4     (phase addition: a lookup table cannot represent it)
                    Tests whether the organism generalizes to combinations it never saw.
make_chain_world    a two-step chain. Phase A' shows cue x_i and then REVEALS an outcome pattern o_i on the mouth
                    (no action, no reward). Phase B' presents o_i itself as a cue and rewards the action a_i.
                    The test presents x_i and asks for a_i, which was never trained directly: the organism has to
                    use its own answer-pattern as the next cue.
similar_world       a bandit world plus a set S of cues that are close copies of set A's cues (similarity rho,
                    default 0.8) but with a different rewarded action: a test of whether similar cues overwrite
                    each other.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace

import numpy as np

N_ACTIONS = 4
DEFAULT_WIDTH = 16


def _quarter_of_site(width: int) -> np.ndarray:
    """Which quarter q = 0..3 of the mouth each of the `width` sites belongs to."""
    return np.repeat(np.arange(4), width // 4)


def _pair_of_site(width: int) -> np.ndarray:
    """Which pair q = 0..3 (within its half) each sensory site belongs to: each half of the layer is divided into 4
    pairs, the same Fourier structure the actions have on the mouth."""
    return np.tile(np.repeat(np.arange(4), width // 8), 2)


def fourier_codes(base: np.ndarray, quarter: np.ndarray) -> np.ndarray:
    """codes[v] = base + v * quarter * pi/2 (wrapped to -pi..pi), for v = 0..3. Shape (4, len(base))."""
    return np.stack([(base + v * quarter * np.pi / 2 + np.pi) % (2 * np.pi) - np.pi for v in range(4)])


@dataclass(frozen=True)
class World1:
    cue_codes: np.ndarray            # (n_cues, width): each cue's clean phase pattern on the sensory layer
    action_codes: np.ndarray         # (4, width): the actions' phase patterns on the mouth
    rule: dict                       # cue index -> the rewarded action
    sets: dict                       # set name -> list of cue indices ("A", "B", "A12", "train", "test", "x", "o", ...)
    outcome: dict = field(default_factory=dict)   # chain worlds: cue index -> the outcome pattern revealed on the mouth
    kappa: float = 4.0               # cue noise: von Mises concentration (higher = less noise)
    mask_frac: float = 1.0 / 3.0     # the share of sensory units hidden in each presentation
    context_rule: dict = field(default_factory=dict)  # context worlds: (previous cue, cue) -> the rewarded action

    @property
    def width(self) -> int:
        return self.cue_codes.shape[1]

    def cues(self, which: str) -> list[int]:
        return list(self.sets[which])

    def present(self, cue: int, rng: np.random.Generator, n: int = 1):
        """n noisy presentations of one cue. Returns (phases, mask), both of shape (n, width): the cue's phases plus
        noise, and which units are visible (True = visible). The draws come from `rng`, in this order: all the noise
        for the n presentations, then each presentation's mask (so the stream matches world1.py exactly)."""
        code = self.cue_codes[cue]
        noisy = (code[None, :] + rng.vonmises(0.0, self.kappa, size=(n, self.width)) + np.pi) % (2 * np.pi) - np.pi
        mask = np.ones((n, self.width), dtype=bool)
        hidden = int(round(self.mask_frac * self.width))
        for row in range(n):
            mask[row, rng.choice(self.width, size=hidden, replace=False)] = False
        return noisy, mask

    def reward(self, cue: int, action: int) -> bool:
        return int(action) == int(self.rule[cue])

    def reward_after(self, previous: int, cue: int, action: int) -> bool:
        """Context worlds: the reward for `action` on `cue` when `previous` came just before it (context_rule; a cue
        without a context rule is rewarded by its plain rule)."""
        key = (int(previous), int(cue))
        return int(action) == int(self.context_rule[key] if key in self.context_rule else self.rule[cue])

    def consequence(self, cue: int) -> np.ndarray:
        """Chain worlds: the outcome pattern revealed on the mouth after this cue."""
        return self.outcome[cue]

    def revise(self, cue: int, new_action: int) -> "World1":
        """The same world with one cue's rewarded action changed."""
        rule = dict(self.rule)
        rule[cue] = int(new_action)
        return replace(self, rule=rule)


def _actions(rng, width):
    return fourier_codes(rng.uniform(-np.pi, np.pi, width), _quarter_of_site(width))


def _balanced(rng, n):
    """n rewarded actions, as evenly spread over the 4 actions as possible, in random order."""
    a = np.array([i % N_ACTIONS for i in range(n)])
    return rng.permutation(a)


def make_bandit_world(seed: int, n_a: int = 6, n_b: int = 6, n_ladder_max: int = 24,
                      width: int = DEFAULT_WIDTH) -> World1:
    """Random-phase cues. A = the first n_a of a pool of n_ladder_max cues (so the ladder sizes are nested), B = n_b
    further cues. Rewarded actions are balanced within each set. Sets: "A", "B", and "A<n>" for n = 6, 12, 24, ...
    up to the pool size (sizes of 48 and more exist only in worlds built with a larger pool)."""
    rng = np.random.default_rng([20260927, 1, seed])
    actions = _actions(rng, width)
    pool = rng.uniform(-np.pi, np.pi, size=(n_ladder_max + n_b, width))
    rewarded_a = _balanced(rng, n_ladder_max)
    rewarded_b = _balanced(rng, n_b)
    rule = {c: int(rewarded_a[c]) for c in range(n_ladder_max)}
    rule.update({n_ladder_max + i: int(rewarded_b[i]) for i in range(n_b)})
    sets = {"A": list(range(n_a)), "B": list(range(n_ladder_max, n_ladder_max + n_b))}
    for size in (6, 12, 24, 48, 96, 192, 384, 768):
        if size <= n_ladder_max:
            sets[f"A{size}"] = list(range(size))
    return World1(cue_codes=pool, action_codes=actions, rule=rule, sets=sets)


def make_context_world(seed: int, width: int = DEFAULT_WIDTH) -> World1:
    """Stage 2's test (DESIGN 11.97): four random-phase cues P, Q (the contexts) and X, Y (the targets), shown in pairs
    (P or Q, then X or Y). P -> action 0, Q -> 1; the targets' action is an XOR on the pair: X after P -> 2, X after Q
    -> 3, Y after P -> 3, Y after Q -> 2, so neither the cue nor the context alone predicts it. Sets: "context" [P, Q],
    "target" [X, Y]; cue indices P, Q, X, Y = 0, 1, 2, 3."""
    rng = np.random.default_rng([20261026, 318, seed])
    actions = _actions(rng, width)
    pool = rng.uniform(-np.pi, np.pi, size=(4, width))
    P, Q, X, Y = 0, 1, 2, 3
    rule = {P: 0, Q: 1, X: 2, Y: 3}                      # the targets' plain rule is unused (context_rule decides)
    context_rule = {(P, X): 2, (Q, X): 3, (P, Y): 3, (Q, Y): 2}
    return World1(cue_codes=pool, action_codes=actions, rule=rule, sets={"context": [P, Q], "target": [X, Y]},
                  context_rule=context_rule)


def make_context_world_k(seed: int, contexts: int, targets: int = 2, width: int = DEFAULT_WIDTH) -> World1:
    """Stage 2 at scale (DESIGN 11.106): K context cues (indices 0..K-1, context cue k -> action k mod 4) and T target
    cues (indices K..K+T-1), shown in pairs (a context, then a target). Each target's action depends on the context
    through its own random permutation of the four actions: target t after context k -> perm_t[k mod 4]. So for K <= 4
    every context wants a different action for each target, for K > 4 contexts share actions in groups, and neither the
    cue nor the context alone predicts the action (the permutations differ between targets). Sets: "context" (0..K-1),
    "target" (K..K+T-1). K = 2, T = 2 is not make_context_world (a different draw)."""
    rng = np.random.default_rng([20261027, 326, seed, contexts, targets])
    actions = _actions(rng, width)
    pool = rng.uniform(-np.pi, np.pi, size=(contexts + targets, width))
    rule = {k: k % N_ACTIONS for k in range(contexts)}
    context_rule = {}
    for t in range(targets):
        perm = rng.permutation(N_ACTIONS)
        rule[contexts + t] = int(perm[0])                   # unused: the context rule decides
        for k in range(contexts):
            context_rule[(k, contexts + t)] = int(perm[k % N_ACTIONS])
    return World1(cue_codes=pool, action_codes=actions, rule=rule,
                  sets={"context": list(range(contexts)), "target": list(range(contexts, contexts + targets))},
                  context_rule=context_rule)


def make_factor_world(seed: int, rule_name: str, width: int = DEFAULT_WIDTH) -> World1:
    """Compositional cues (f1, f2), cue index 4*f1 + f2. Sets: "train" (10 combinations) and "test" (6 held out).
    The split is drawn so that every value of f1, f2 and of both rules' actions is trained at least twice, and it is
    the same split for G1 and G2 of one seed."""
    rng = np.random.default_rng([20260927, 2, seed])
    actions = _actions(rng, width)
    alpha = rng.uniform(-np.pi, np.pi, width)
    pair = _pair_of_site(width)
    half = width // 2
    half1 = fourier_codes(alpha[:half], pair[:half])
    half2 = fourier_codes(alpha[half:], pair[half:])
    codes = np.stack([np.concatenate([half1[f1], half2[f2]]) for f1 in range(4) for f2 in range(4)])
    act = (lambda f1, f2: f1) if rule_name == "G1" else (lambda f1, f2: (f1 + f2) % 4)
    rule = {4 * f1 + f2: int(act(f1, f2)) for f1 in range(4) for f2 in range(4)}
    split_rng = np.random.default_rng([20260927, 3, seed])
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


def make_chain_world(seed: int, n: int = 4, width: int = DEFAULT_WIDTH) -> World1:
    """The two-step chain. Cues x_0..x_{n-1} are cue indices 0..n-1 (set "x"); outcome states o_0..o_{n-1} are cue
    indices n..2n-1 (set "o"). Phase A' reveals outcome(x_i) = the pattern of cue o_i on the mouth; phase B' presents
    o_i as a cue and rewards a(o_i). The chained test presents x_i and scores a(o_i), which rule[i] holds."""
    rng = np.random.default_rng([20260927, 4, seed])
    actions = _actions(rng, width)
    xs = rng.uniform(-np.pi, np.pi, size=(n, width))
    outcomes = rng.uniform(-np.pi, np.pi, size=(n, width))
    a = _balanced(rng, n)
    rule = {i: int(a[i]) for i in range(n)}                 # the chained truth: x_i -> a(o_i)
    rule.update({n + i: int(a[i]) for i in range(n)})       # phase B': o_i -> a(o_i)
    outcome = {i: outcomes[i] for i in range(n)}            # phase A': x_i -> o_i revealed on the mouth
    return World1(cue_codes=np.concatenate([xs, outcomes]), action_codes=actions, rule=rule,
                  sets={"x": list(range(n)), "o": list(range(n, 2 * n))}, outcome=outcome)


# ---------------------------------------------------------------------------------------------------------------------
# SIMILAR CUES
# ---------------------------------------------------------------------------------------------------------------------
def _bessel_ratio(x: float) -> float:
    """I_1(x) / I_0(x), the ratio of modified Bessel functions: the mean resultant length of von Mises noise with
    concentration x (1 = no noise, 0 = uniform). Computed with Gauss's continued fraction, which is stable for all
    x >= 0 (pure numpy/math: this project has no scipy). Same arithmetic as v15's scipy_free_bessel.iv_ratio(1, x)."""
    if x == 0.0:
        return 0.0
    depth = int(60 + 4 * x)
    t = 2.0 * depth
    for m in range(depth - 1, 0, -1):
        t = 2.0 * m + x * x / t
    return x / t


def kappa_for(rho: float) -> float:
    """The von Mises concentration whose mean resultant length is rho (bisection)."""
    lo, hi = 1e-3, 200.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if _bessel_ratio(mid) < rho else (lo, mid)
    return 0.5 * (lo + hi)


def similar_world(seed: int, rho: float = 0.8, width: int = DEFAULT_WIDTH) -> World1:
    """A bandit world plus a set "S": S_i is cue A_i perturbed until the two resemble each other at mean resultant
    length rho, with a different rewarded action. Learning S after A tests whether similar cues overwrite."""
    w = make_bandit_world(seed, width=width)
    rng = np.random.default_rng([20261013, 7, seed, int(round(rho * 1000))])
    kappa = kappa_for(rho)
    a_cues, base = w.cues("A"), w.cue_codes.shape[0]
    new = np.stack([(w.cue_codes[c] + rng.vonmises(0.0, kappa, size=width) + np.pi) % (2 * np.pi) - np.pi
                    for c in a_cues])
    rule = dict(w.rule)
    for i, c in enumerate(a_cues):
        rule[base + i] = int((w.rule[c] + 1 + (i % 3)) % 4)
    sets = dict(w.sets)
    sets["S"] = list(range(base, base + len(a_cues)))
    return replace(w, cue_codes=np.concatenate([w.cue_codes, new]), rule=rule, sets=sets)
