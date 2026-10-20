#!/usr/bin/env python3
"""Debug routing: why aren't different cues getting different outputs?"""

import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minimal_scaffold import MinimalScaffold, build, episode

def main():
    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

    # Generate 4 cues
    rng = np.random.default_rng(1)
    cues = [rng.uniform(0, 2*np.pi, 16) for _ in range(4)]
    masks = [np.ones(16, dtype=bool) for _ in range(4)]
    correct_actions = [0, 1, 0, 1]  # alternating

    print("="*60)
    print("DEBUG: Register Routing")
    print("="*60)

    # Present each cue and see which register it gets
    print("\nInitial presentation (no learning):")
    for i, (cue, mask) in enumerate(zip(cues, masks)):
        w_final, action, reg = scaffold.present(cue, mask)
        print(f"  Cue {i}: register={reg}, action={action}, correct={correct_actions[i]}")

    print(f"\nIdentity protos: {len(scaffold.identity_protos)}")

    # Check cue similarity
    print("\nCue similarities (should be low for different cues):")
    for i in range(len(cues)):
        for j in range(i+1, len(cues)):
            ui = scaffold._cue_to_unit(cues[i], masks[i])
            uj = scaffold._cue_to_unit(cues[j], masks[j])
            sim = abs(np.vdot(ui, uj))
            print(f"  Cue {i} vs Cue {j}: similarity={sim:.3f}")

    # Now train and see what happens
    print("\n" + "="*60)
    print("Training (25 episodes per cue)")
    print("="*60)

    def reward_fn(cue_idx):
        def fn(action):
            correct = correct_actions[cue_idx]
            target = scaffold.codes[correct]
            return (1.0 if action == correct else 0.0, target)
        return fn

    results = {i: [] for i in range(4)}
    for ep in range(100):
        cue_idx = ep % 4
        action, reward, report = episode(scaffold, cues[cue_idx], masks[cue_idx], reward_fn(cue_idx))
        results[cue_idx].append((action, reward, report['register']))

        if ep < 8:  # First 2 rounds
            print(f"  Ep {ep}: cue={cue_idx}, reg={report['register']}, action={action}, reward={reward:.0f}, correct={correct_actions[cue_idx]}")

    print(f"\nIdentity protos after training: {len(scaffold.identity_protos)}")
    for i, (proto, reg) in enumerate(scaffold.identity_protos):
        print(f"  Proto {i}: register={reg}")

    print("\nFinal accuracy per cue:")
    for cue_idx in range(4):
        last_10 = results[cue_idx][-10:]
        acc = sum(r[1] for r in last_10) / 10
        regs = [r[2] for r in last_10]
        print(f"  Cue {cue_idx}: accuracy={acc:.0%}, registers={set(regs)}, correct_action={correct_actions[cue_idx]}")

if __name__ == "__main__":
    main()
