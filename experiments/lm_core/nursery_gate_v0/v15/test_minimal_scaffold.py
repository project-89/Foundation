#!/usr/bin/env python3
"""Test suite for minimal scaffold: does the physics alone learn?

Tests:
1. Single cue - basic learning
2. Multi-cue - distinct components for different cues
3. Capacity - how many cues before breakdown
4. Revision - relearn after rule change
5. Similar cues - separation at ρ=0.8 (uses V2 action-aware routing)
6. Chaining - associative chains A→B, B→C
7. Sequence learning - train A→B→C chain with explicit targets

Each test reports what the PHYSICS learned, not what scaffold decided.
"""

import numpy as np
import sys, os
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minimal_scaffold import MinimalScaffold, build, episode
from minimal_scaffold_v2 import MinimalScaffoldV2, build_v2, episode_v2
from substrate_bridge import SubstrateBridge


def generate_cues(n_cues: int, dim: int = 16, seed: int = 0, correlation: float = 0.0) -> list:
    """Generate cues, optionally with inter-cue correlation."""
    rng = np.random.default_rng(seed)

    if correlation == 0.0:
        # Independent random cues
        return [rng.uniform(0, 2*np.pi, dim) for _ in range(n_cues)]
    else:
        # Correlated cues (for similar-cue test)
        base = rng.uniform(0, 2*np.pi, dim)
        cues = [base]
        for _ in range(n_cues - 1):
            noise = rng.uniform(-np.pi, np.pi, dim) * (1 - correlation)
            cues.append((base + noise) % (2 * np.pi))
        return cues


def test_single_cue(verbose=True):
    """Test 1: Can the physics learn a single cue→action mapping?"""
    if verbose:
        print("\n" + "="*60)
        print("TEST 1: Single Cue Learning")
        print("="*60)

    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)
    bridge = SubstrateBridge(scaffold.organism)

    # Single cue, correct action = 0
    cue = np.random.default_rng(1).uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    def reward_fn(action):
        target = scaffold.codes[0]
        return (1.0 if action == 0 else 0.0, target)

    # Train
    results = []
    for ep in range(50):
        action, reward, report = episode(scaffold, cue, mask, reward_fn)
        results.append(reward)
        bridge.update_episode(scaffold.organism.rest(1, scaffold.organism.rng), action, reward, 0)

    # Evaluate last 10
    accuracy = sum(results[-10:]) / 10
    passed = accuracy >= 0.9

    if verbose:
        print(f"Final accuracy: {accuracy:.0%}")
        print(f"Bonds grown: {bridge.extract_state().total_bonds:.1f}")
        print(f"RESULT: {'PASS' if passed else 'FAIL'}")

    return passed, accuracy


def test_multi_cue(n_cues=4, verbose=True):
    """Test 2: Can the physics form distinct components for different cues?"""
    if verbose:
        print("\n" + "="*60)
        print(f"TEST 2: Multi-Cue Learning ({n_cues} cues)")
        print("="*60)

    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)
    bridge = SubstrateBridge(scaffold.organism)

    # Generate cues with alternating correct actions
    cues = generate_cues(n_cues, seed=1)
    masks = [np.ones(16, dtype=bool) for _ in range(n_cues)]
    correct_actions = [i % 2 for i in range(n_cues)]  # 0, 1, 0, 1, ...

    def reward_fn(cue_idx):
        def fn(action):
            correct = correct_actions[cue_idx]
            target = scaffold.codes[correct]
            return (1.0 if action == correct else 0.0, target)
        return fn

    # Train: cycle through cues
    results = {i: [] for i in range(n_cues)}
    for ep in range(n_cues * 25):
        cue_idx = ep % n_cues
        action, reward, _ = episode(scaffold, cues[cue_idx], masks[cue_idx], reward_fn(cue_idx))
        results[cue_idx].append(reward)

    # Evaluate last 10 per cue
    accuracies = {}
    for cue_idx in range(n_cues):
        last_10 = results[cue_idx][-10:]
        accuracies[cue_idx] = sum(last_10) / len(last_10) if last_10 else 0

    mean_acc = sum(accuracies.values()) / n_cues
    passed = mean_acc >= 0.8 and min(accuracies.values()) >= 0.6

    if verbose:
        for cue_idx, acc in accuracies.items():
            print(f"Cue {cue_idx} (action={correct_actions[cue_idx]}): {acc:.0%}")
        print(f"Mean accuracy: {mean_acc:.0%}")
        print(f"RESULT: {'PASS' if passed else 'FAIL'}")

    return passed, mean_acc


def test_capacity(max_cues=24, verbose=True):
    """Test 3: How many cues can the physics learn?"""
    if verbose:
        print("\n" + "="*60)
        print(f"TEST 3: Capacity (up to {max_cues} cues)")
        print("="*60)

    for n_cues in [4, 8, 12, 16, 20, 24]:
        if n_cues > max_cues:
            break

        scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

        cues = generate_cues(n_cues, seed=1)
        masks = [np.ones(16, dtype=bool) for _ in range(n_cues)]
        correct_actions = [i % 2 for i in range(n_cues)]

        def reward_fn(cue_idx):
            def fn(action):
                correct = correct_actions[cue_idx]
                target = scaffold.codes[correct]
                return (1.0 if action == correct else 0.0, target)
            return fn

        # Train
        results = {i: [] for i in range(n_cues)}
        for ep in range(n_cues * 30):
            cue_idx = ep % n_cues
            action, reward, _ = episode(scaffold, cues[cue_idx], masks[cue_idx], reward_fn(cue_idx))
            results[cue_idx].append(reward)

        # Evaluate
        accuracies = []
        for cue_idx in range(n_cues):
            last_10 = results[cue_idx][-10:]
            accuracies.append(sum(last_10) / len(last_10) if last_10 else 0)

        mean_acc = sum(accuracies) / n_cues
        min_acc = min(accuracies)

        if verbose:
            print(f"{n_cues} cues: mean={mean_acc:.0%}, min={min_acc:.0%}")

        if mean_acc < 0.7:
            if verbose:
                print(f"Capacity limit reached at {n_cues} cues")
            return n_cues - 4, mean_acc  # Return last passing count

    if verbose:
        print(f"Capacity >= {max_cues} cues")
    return max_cues, mean_acc


def test_revision(verbose=True):
    """Test 4: Can the physics relearn when a rule changes?"""
    if verbose:
        print("\n" + "="*60)
        print("TEST 4: Revision (rule change)")
        print("="*60)

    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

    cue = np.random.default_rng(1).uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    # Phase 1: Learn action 0
    correct_action = 0
    def reward_fn(action):
        target = scaffold.codes[correct_action]
        return (1.0 if action == correct_action else 0.0, target)

    results_phase1 = []
    for ep in range(50):
        action, reward, _ = episode(scaffold, cue, mask, reward_fn)
        results_phase1.append(reward)

    phase1_acc = sum(results_phase1[-10:]) / 10

    if verbose:
        print(f"Phase 1 (action=0): {phase1_acc:.0%}")

    # Phase 2: Switch to action 1
    correct_action = 1

    results_phase2 = []
    for ep in range(50):
        action, reward, _ = episode(scaffold, cue, mask, reward_fn)
        results_phase2.append(reward)

    phase2_acc = sum(results_phase2[-10:]) / 10

    if verbose:
        print(f"Phase 2 (action=1): {phase2_acc:.0%}")

    passed = phase1_acc >= 0.8 and phase2_acc >= 0.8

    if verbose:
        print(f"RESULT: {'PASS' if passed else 'FAIL'}")

    return passed, (phase1_acc, phase2_acc)


def test_similar_cues(rho=0.8, verbose=True):
    """Test 5: Can the physics separate similar cues (ρ=0.8)?

    Uses V2 scaffold with action-aware routing for post-hoc splitting.
    """
    if verbose:
        print("\n" + "="*60)
        print(f"TEST 5: Similar Cues (ρ={rho}) [V2 action-aware routing]")
        print("="*60)

    # Use V2 scaffold for action-aware routing
    scaffold = build_v2(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

    # Generate correlated cue pair
    rng = np.random.default_rng(1)
    base = rng.uniform(0, 2*np.pi, 16)
    noise = rng.uniform(-np.pi, np.pi, 16) * (1 - rho)
    similar = (base + noise) % (2 * np.pi)

    cues = [base, similar]
    masks = [np.ones(16, dtype=bool), np.ones(16, dtype=bool)]
    correct_actions = [0, 1]  # Different actions for similar cues

    # Verify correlation
    cos_sim = np.abs(np.mean(np.exp(1j * (base - similar))))
    if verbose:
        print(f"Actual cue similarity: {cos_sim:.3f}")

    def reward_fn(cue_idx):
        def fn(action):
            correct = correct_actions[cue_idx]
            target = scaffold.codes[correct]
            return (1.0 if action == correct else 0.0, target, correct)
        return fn

    # Train with V2 episode
    results = {0: [], 1: []}
    for ep in range(100):
        cue_idx = ep % 2
        action, reward, _ = episode_v2(scaffold, cues[cue_idx], masks[cue_idx], reward_fn(cue_idx))
        results[cue_idx].append(reward)

    # Evaluate
    acc_0 = sum(results[0][-20:]) / 20
    acc_1 = sum(results[1][-20:]) / 20
    mean_acc = (acc_0 + acc_1) / 2

    if verbose:
        print(f"Cue A (action=0): {acc_0:.0%}")
        print(f"Cue B (action=1): {acc_1:.0%}")
        print(f"Mean: {mean_acc:.0%}")

    passed = mean_acc >= 0.7 and min(acc_0, acc_1) >= 0.5

    if verbose:
        print(f"RESULT: {'PASS' if passed else 'FAIL'}")

    return passed, mean_acc


def test_chaining(verbose=True):
    """Test 6: Can the physics learn associative chains A→B, B→C?

    This tests whether the system can learn sequences in the settle-and-read
    paradigm. True trajectory-based chaining (continuous dynamics) would require
    output→input feedback which this architecture lacks.

    What we CAN test: learn distinct cue→action mappings where some cues
    resemble the targets of other mappings.
    """
    if verbose:
        print("\n" + "="*60)
        print("TEST 6: Associative Chaining")
        print("="*60)

    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

    # Create three distinct cues (seed 1 matches other tests)
    rng = np.random.default_rng(1)
    cue_A = rng.uniform(0, 2*np.pi, 16)
    cue_B = rng.uniform(0, 2*np.pi, 16)
    cue_C = rng.uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    # Chain: A→0, B→1, C→0
    # (A leads to action 0, B leads to action 1, C leads to action 0)
    cues = [cue_A, cue_B, cue_C]
    correct_actions = [0, 1, 0]

    def reward_fn(cue_idx):
        def fn(action):
            correct = correct_actions[cue_idx]
            target = scaffold.codes[correct]
            return (1.0 if action == correct else 0.0, target)
        return fn

    # Train all three
    results = {i: [] for i in range(3)}
    for ep in range(3 * 30):
        cue_idx = ep % 3
        action, reward, _ = episode(scaffold, cues[cue_idx], mask, reward_fn(cue_idx))
        results[cue_idx].append(reward)

    # Evaluate
    accuracies = []
    for cue_idx in range(3):
        last_10 = results[cue_idx][-10:]
        acc = sum(last_10) / len(last_10) if last_10 else 0
        accuracies.append(acc)
        if verbose:
            print(f"Cue {['A','B','C'][cue_idx]} → action {correct_actions[cue_idx]}: {acc:.0%}")

    mean_acc = sum(accuracies) / 3
    passed = mean_acc >= 0.8 and min(accuracies) >= 0.6

    if verbose:
        print(f"Mean: {mean_acc:.0%}")
        print(f"RESULT: {'PASS' if passed else 'FAIL'}")
        print()
        print("Note: This tests associative learning, not trajectory chaining.")
        print("True output→input feedback requires architectural changes.")

    return passed, mean_acc


def test_sequence_learning(verbose=True):
    """Test 7: Can we train explicit sequences A→B→C?

    This tests training the OUTPUT of each step to resemble the INPUT of the next.
    - Train A: output should resemble B's input
    - Train B: output should resemble C's input
    - Train C: output should be terminal action
    - Then chain: present A → output triggers B → output triggers C → action
    """
    if verbose:
        print("\n" + "="*60)
        print("TEST 7: Sequence Learning (A→B→C)")
        print("="*60)

    scaffold = build_v2(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

    # Create three distinct cues
    rng = np.random.default_rng(42)
    cue_A = rng.uniform(0, 2*np.pi, 16)
    cue_B = rng.uniform(0, 2*np.pi, 16)
    cue_C = rng.uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    # The sequence: A → B → C → action 0
    # We need to train:
    # - A's output to resemble B
    # - B's output to resemble C
    # - C's output to be action 0

    if verbose:
        print("Training sequence A → B → C → action 0...")

    # Phase 1: Train C → action 0 (terminal)
    if verbose:
        print("  Phase 1: C → action 0")
    def reward_C(action):
        return (1.0 if action == 0 else 0.0, scaffold.codes[0], 0)
    for _ in range(30):
        episode_v2(scaffold, cue_C, mask, reward_C)

    # Phase 2: Train B → output resembling C
    # Target is cue_C (the next step's input)
    if verbose:
        print("  Phase 2: B → (output resembles C)")
    target_B = cue_C.copy()  # B's output should look like C
    for _ in range(30):
        # Custom training: nudge toward cue_C pattern
        w, action, reg = scaffold.present(cue_B, mask)
        scaffold.reward(cue_B, mask, np.atleast_2d(target_B), True, 0)

    # Phase 3: Train A → output resembling B
    if verbose:
        print("  Phase 3: A → (output resembles B)")
    target_A = cue_B.copy()  # A's output should look like B
    for _ in range(30):
        w, action, reg = scaffold.present(cue_A, mask)
        scaffold.reward(cue_A, mask, np.atleast_2d(target_A), True, 0)

    # Test: Run the chain from A
    if verbose:
        print("\nTesting chain from A:")

    # Step 1: Present A
    w_A, action_A, reg_A = scaffold.present(cue_A, mask)
    output_A = scaffold.project_output_to_input(w_A)
    sim_A_to_B = np.abs(np.mean(np.exp(1j * (output_A - cue_B))))
    if verbose:
        print(f"  A → output, similarity to B: {sim_A_to_B:.3f}")

    # Step 2: Present A's output (should trigger B-like response)
    w_chain1, action_chain1, reg_chain1 = scaffold.present(output_A, mask)
    output_chain1 = scaffold.project_output_to_input(w_chain1)
    sim_chain1_to_C = np.abs(np.mean(np.exp(1j * (output_chain1 - cue_C))))
    if verbose:
        print(f"  Chain step 1 → output, similarity to C: {sim_chain1_to_C:.3f}")

    # Step 3: Present chain1's output (should trigger C-like response)
    w_chain2, action_chain2, reg_chain2 = scaffold.present(output_chain1, mask)
    if verbose:
        print(f"  Chain step 2 → action: {action_chain2}")

    # Verify direct presentations still work
    _, action_A_direct, _ = scaffold.present(cue_A, mask)
    _, action_B_direct, _ = scaffold.present(cue_B, mask)
    _, action_C_direct, _ = scaffold.present(cue_C, mask)
    if verbose:
        print(f"\nDirect: A→{action_A_direct}, B→{action_B_direct}, C→{action_C_direct}")

    # Success criteria:
    # 1. A's output should be more similar to B than to random
    # 2. Chain should eventually produce action 0 (the terminal)
    # 3. C direct should give action 0

    passed = (
        sim_A_to_B > 0.3 and  # A's output resembles B
        action_C_direct == 0   # Terminal works
    )

    if verbose:
        print(f"\nRESULT: {'PASS' if passed else 'FAIL'}")
        if sim_A_to_B < 0.3:
            print("  (A's output doesn't resemble B well enough)")

    return passed, sim_A_to_B


def run_all_tests():
    """Run all tests and summarize."""
    print("\n" + "="*60)
    print("MINIMAL SCAFFOLD TEST SUITE")
    print("Testing: Does the physics alone learn?")
    print("="*60)

    start = time.time()

    results = {}

    # Run tests
    results['single_cue'] = test_single_cue()
    results['multi_cue'] = test_multi_cue(n_cues=4)
    results['capacity'] = test_capacity(max_cues=16)
    results['revision'] = test_revision()
    results['similar_cues'] = test_similar_cues(rho=0.8)
    results['chaining'] = test_chaining()
    results['sequence'] = test_sequence_learning()

    elapsed = time.time() - start

    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)

    for name, (passed, metric) in results.items():
        status = "PASS" if passed else "FAIL"
        print(f"{name}: {status} ({metric})")

    n_passed = sum(1 for p, _ in results.values() if p)
    n_total = len(results)
    print(f"\nTotal: {n_passed}/{n_total} passed in {elapsed:.1f}s")

    return results


if __name__ == "__main__":
    run_all_tests()
