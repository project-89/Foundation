#!/usr/bin/env python3
"""Live demo: run training with live streaming to Substrate Lab.

Usage:
    1. Open substrate_lab.html in your browser
    2. Run this script: python3 live_demo.py
    3. Watch the substrate learn in real-time!
"""

import numpy as np
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minimal_scaffold import MinimalScaffold, build
from substrate_bridge import SubstrateBridge, get_server, live_run


def main():
    print("=" * 60)
    print("SUBSTRATE LAB - LIVE DEMO")
    print("=" * 60)
    print()
    print("1. Open substrate_lab.html in your browser")
    print("2. The Lab will auto-connect to ws://localhost:8765")
    print("3. Training will start in 3 seconds...")
    print()

    import time
    time.sleep(3)

    # Build minimal scaffold organism
    print("Building substrate...")
    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16, triad=True)
    bridge = SubstrateBridge(scaffold.organism)

    # Start server (auto-connects Lab when opened)
    server = get_server(port=8765)
    server.set_bridge(bridge)

    # Generate 4 different cues
    rng = np.random.default_rng(1)
    n_cues = 4
    cues = [rng.uniform(0, 2*np.pi, 16) for _ in range(n_cues)]
    masks = [np.ones(16, dtype=bool) for _ in range(n_cues)]

    # Each cue has a correct action
    correct_actions = [0, 1, 0, 1]  # cue 0->action 0, cue 1->action 1, etc.

    def reward_fn(cue_idx, action):
        correct = correct_actions[cue_idx]
        reward = 1.0 if action == correct else 0.0
        target = scaffold.codes[correct]
        return reward, target

    print(f"\nTraining on {n_cues} cues...")
    print("Watch the substrate learn different cues to different actions!")
    print()

    # Run training with live streaming
    results = live_run(scaffold, bridge, cues, masks, reward_fn, episodes=100, server=server)

    # Summary
    print("\n" + "=" * 60)
    print("TRAINING COMPLETE")
    print("=" * 60)

    # Accuracy per cue
    for cue_idx in range(n_cues):
        cue_results = [r for r in results if r['cue'] == cue_idx]
        if cue_results:
            last_10 = cue_results[-10:] if len(cue_results) >= 10 else cue_results
            acc = sum(r['reward'] for r in last_10) / len(last_10)
            print(f"Cue {cue_idx}: final accuracy = {acc:.0%}")

    print("\nServer still running - refresh the Lab to see final state")
    print("Press Ctrl+C to stop")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping...")
        server.stop()


if __name__ == "__main__":
    main()
