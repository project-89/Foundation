#!/usr/bin/env python3
"""Debug multi-cue: why does single-cue work but multi-cue fail?"""

import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minimal_scaffold import build, episode
from w1.organism_w1 import init_state, langevin, L

def score_codes(scaffold, w):
    th = np.angle(w[:, L])
    scores = np.abs(np.mean(np.exp(1j * (th[:, None, :] - scaffold.codes[None, :, :])), axis=2))
    return scores

def main():
    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)
    org = scaffold.organism

    # 4 cues
    rng = np.random.default_rng(1)
    cues = [rng.uniform(0, 2*np.pi, 16) for _ in range(4)]
    masks = [np.ones(16, dtype=bool) for _ in range(4)]
    correct_actions = [0, 1, 0, 1]

    def reward_fn(cue_idx):
        def fn(action):
            correct = correct_actions[cue_idx]
            target = scaffold.codes[correct]
            return (1.0 if action == correct else 0.0, target)
        return fn

    print("="*60)
    print("Multi-cue debug: train cue 0 alone first")
    print("="*60)

    # Train ONLY cue 0 for 20 episodes
    print("\nTraining cue 0 alone (wants action=0):")
    for ep in range(20):
        action, reward, report = episode(scaffold, cues[0], masks[0], reward_fn(0), supersede_budget=5)
        if ep < 5 or reward == 1.0:
            print(f"  Ep {ep}: action={action}, reward={reward:.0f}, reg={report['register']}")

    # Check scores for cue 0
    w_final, action, reg = scaffold.present(cues[0], masks[0])
    scores = score_codes(scaffold, w_final)
    print(f"\nAfter 20 eps on cue 0: score0={scores[0,0]:.4f}, score1={scores[0,1]:.4f}, action={action}")

    print("\n" + "="*60)
    print("Now train cue 1 (wants action=1)")
    print("="*60)

    for ep in range(20):
        action, reward, report = episode(scaffold, cues[1], masks[1], reward_fn(1), supersede_budget=5)
        if ep < 5 or reward == 1.0:
            print(f"  Ep {ep}: action={action}, reward={reward:.0f}, reg={report['register']}")

    # Check scores for BOTH cues now
    print("\nAfter training cue 1:")

    w_0, a_0, r_0 = scaffold.present(cues[0], masks[0])
    scores_0 = score_codes(scaffold, w_0)
    print(f"  Cue 0: score0={scores_0[0,0]:.4f}, score1={scores_0[0,1]:.4f}, action={a_0}, reg={r_0}")

    w_1, a_1, r_1 = scaffold.present(cues[1], masks[1])
    scores_1 = score_codes(scaffold, w_1)
    print(f"  Cue 1: score0={scores_1[0,0]:.4f}, score1={scores_1[0,1]:.4f}, action={a_1}, reg={r_1}")

    print("\n" + "="*60)
    print("Re-test cue 0 (should still output action=0)")
    print("="*60)

    # Does cue 0 still work?
    for _ in range(5):
        action, reward, _ = episode(scaffold, cues[0], masks[0], reward_fn(0), supersede_budget=0)
        print(f"  Cue 0 test: action={action}, reward={reward:.0f}")

if __name__ == "__main__":
    main()
