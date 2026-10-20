#!/usr/bin/env python3
"""Test suite for minimal scaffold: does the physics alone learn?

Tests:
1. Single cue - basic learning
2. Multi-cue - distinct components for different cues
3. Capacity - how many cues before breakdown
4. Revision - relearn after rule change
5. Similar cues - separation at ρ=0.8

Each test reports what the PHYSICS learned, not what scaffold decided.
"""

import numpy as np
import sys, os
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minimal_scaffold import MinimalScaffold, build, episode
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
    """Test 5: Can the physics separate similar cues (ρ=0.8)?"""
    if verbose:
        print("\n" + "="*60)
        print(f"TEST 5: Similar Cues (ρ={rho})")
        print("="*60)

    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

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
            return (1.0 if action == correct else 0.0, target)
        return fn

    # Train
    results = {0: [], 1: []}
    for ep in range(100):
        cue_idx = ep % 2
        action, reward, _ = episode(scaffold, cues[cue_idx], masks[cue_idx], reward_fn(cue_idx))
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
