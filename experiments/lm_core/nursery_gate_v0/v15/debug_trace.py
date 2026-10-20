#!/usr/bin/env python3
"""Trace one episode of learning to see what's happening."""

import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minimal_scaffold import build, MinimalScaffold
from w1.organism_w1 import init_state, langevin, decode, L

def score_codes(w, codes):
    """Compute score for each code."""
    th = np.angle(w[:, L])
    scores = np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2))
    return scores

def main():
    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)
    org = scaffold.organism

    # Cue 0 wants action=0 but starts at action=1
    rng = np.random.default_rng(1)
    cue = rng.uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    print("="*60)
    print("Tracing cue 0 (wants action=0, starts at action=1)")
    print("="*60)

    # Initial state
    cue_b = np.atleast_2d(cue)
    mask_b = np.atleast_2d(mask)

    # Assign register
    reg = scaffold.find_or_assign_register(cue, mask)
    scaffold._current_register = reg
    print(f"\nAssigned register: {reg}")

    # Initial settle
    mu_extra = scaffold.engage(reg)
    w0 = init_state(org.rng, 1, org.N)
    w_final, samples = langevin(
        w0, org, org.rng, org.phys.query_steps, cue_b, mask_b,
        burn_in=org.phys.ep_burn_in, samples=org.phys.ep_samples, stride=org.phys.ep_stride,
        mu_extra=mu_extra
    )

    scores = score_codes(w_final, scaffold.codes)
    action = np.argmax(scores[0])
    print(f"\nInitial settle:")
    print(f"  Score for code 0: {scores[0, 0]:.4f}")
    print(f"  Score for code 1: {scores[0, 1]:.4f}")
    print(f"  Decoded action: {action}")

    # Now do a reward write toward correct answer (action=0)
    target = scaffold.codes[0]  # correct
    print(f"\nDoing reward write toward action=0...")

    # Reward settle with nudge toward code 0
    nudge = scaffold.nu
    target_b = np.atleast_2d(target)

    with scaffold.isolate_write(reg):
        w0 = init_state(org.rng, 1, org.N)
        _, samples_r = langevin(
            w0, org, org.rng, org.phys.query_steps, cue_b, mask_b, target_b, nudge,
            burn_in=org.phys.ep_burn_in, samples=org.phys.ep_samples, stride=org.phys.ep_stride,
            mu_extra=mu_extra
        )

        # Check what the nudged settle looks like
        w_nudged = samples_r.mean(axis=0)
        scores_nudged = score_codes(w_nudged, scaffold.codes)
        print(f"\nNudged settle (during EP):")
        print(f"  Score for code 0: {scores_nudged[0, 0]:.4f}")
        print(f"  Score for code 1: {scores_nudged[0, 1]:.4f}")

    # Re-settle after write
    w0 = init_state(org.rng, 1, org.N)
    w_after, _ = langevin(
        w0, org, org.rng, org.phys.query_steps, cue_b, mask_b,
        burn_in=org.phys.ep_burn_in, samples=org.phys.ep_samples, stride=org.phys.ep_stride,
        mu_extra=mu_extra
    )

    scores_after = score_codes(w_after, scaffold.codes)
    action_after = np.argmax(scores_after[0])
    print(f"\nAfter reward write:")
    print(f"  Score for code 0: {scores_after[0, 0]:.4f}")
    print(f"  Score for code 1: {scores_after[0, 1]:.4f}")
    print(f"  Decoded action: {action_after}")

    # Do multiple writes
    print("\n" + "="*60)
    print("Doing 10 more reward writes...")
    print("="*60)

    for i in range(10):
        scaffold.reward(cue, mask, target, True)

        # Re-settle after each write
        w0 = init_state(org.rng, 1, org.N)
        w_check, _ = langevin(
            w0, org, org.rng, org.phys.query_steps, cue_b, mask_b,
            burn_in=org.phys.ep_burn_in, samples=org.phys.ep_samples, stride=org.phys.ep_stride,
            mu_extra=mu_extra
        )

        scores_check = score_codes(w_check, scaffold.codes)
        action_check = np.argmax(scores_check[0])
        print(f"  Write {i+1}: score0={scores_check[0,0]:.4f}, score1={scores_check[0,1]:.4f}, action={action_check}")

if __name__ == "__main__":
    main()
