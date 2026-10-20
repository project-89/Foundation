#!/usr/bin/env python3
"""Debug the isolation mechanism."""

import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minimal_scaffold import build
from w1.organism_w1 import init_state, langevin, decode, pair_moments, project, L

def main():
    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)
    org = scaffold.organism

    # Cue 0
    rng = np.random.default_rng(1)
    cue = rng.uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    cue_b = np.atleast_2d(cue)
    mask_b = np.atleast_2d(mask)
    target = scaffold.codes[0]  # want action=0
    target_b = np.atleast_2d(target)

    # Assign register
    reg = scaffold.find_or_assign_register(cue, mask)
    scaffold._current_register = reg
    mu_extra = scaffold.engage(reg)

    print(f"Register: {reg}")
    print(f"Engaged units: {scaffold._registers()[reg]}")

    # Get C before
    C_before = org.C.copy()

    # Manually do what reward() does, with instrumentation
    phys = org.phys
    nudge = scaffold.nu

    # Step 1: Nudged settle
    w0 = init_state(org.rng, 1, org.N)
    _, samples = langevin(
        w0, org, org.rng, phys.query_steps, cue_b, mask_b, target_b, nudge,
        burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
        mu_extra=mu_extra
    )

    # Step 2: Compute moments
    M_clamped = pair_moments(samples)
    w_ref = np.abs(samples.mean(axis=0)) * np.exp(1j * org.rng.uniform(0, 2*np.pi, (samples.shape[1], org.N)))
    M_free = pair_moments(w_ref[None, :, :])

    dC_full = scaffold.eta * (M_clamped - M_free)

    print(f"\ndC stats:")
    print(f"  |dC|.mean: {np.abs(dC_full).mean():.6f}")
    print(f"  |dC|.max: {np.abs(dC_full).max():.6f}")

    # Check what would be applied with isolation
    regs = scaffold._registers()
    engaged_units = regs[reg]
    input_units = np.arange(16)
    output_units = np.arange(16, 32)

    # What gets applied
    dC_intra = dC_full[np.ix_(engaged_units, engaged_units)]
    dC_input_to_eng = dC_full[np.ix_(input_units, engaged_units)]
    dC_eng_to_input = dC_full[np.ix_(engaged_units, input_units)]
    dC_output_to_eng = dC_full[np.ix_(output_units, engaged_units)]
    dC_eng_to_output = dC_full[np.ix_(engaged_units, output_units)]

    print(f"\nWhat gets applied (isolated):")
    print(f"  |dC_intra|.mean: {np.abs(dC_intra).mean():.6f}")
    print(f"  |dC_input→eng|.mean: {np.abs(dC_input_to_eng).mean():.6f}")
    print(f"  |dC_eng→input|.mean: {np.abs(dC_eng_to_input).mean():.6f}")
    print(f"  |dC_output→eng|.mean: {np.abs(dC_output_to_eng).mean():.6f}")
    print(f"  |dC_eng→output|.mean: {np.abs(dC_eng_to_output).mean():.6f}")

    # What's NOT applied (thrown away)
    # Cross-register
    other_units = np.concatenate([regs[m] for m in range(len(regs)) if m != reg])
    dC_cross = dC_full[np.ix_(engaged_units, other_units)]
    dC_cross_rev = dC_full[np.ix_(other_units, engaged_units)]

    # Input-output direct
    dC_io = dC_full[np.ix_(input_units, output_units)]
    dC_oi = dC_full[np.ix_(output_units, input_units)]

    print(f"\nWhat's thrown away:")
    print(f"  |dC_cross|.mean: {np.abs(dC_cross).mean():.6f}")
    print(f"  |dC_cross_rev|.mean: {np.abs(dC_cross_rev).mean():.6f}")
    print(f"  |dC_input→output|.mean: {np.abs(dC_io).mean():.6f}")
    print(f"  |dC_output→input|.mean: {np.abs(dC_oi).mean():.6f}")

    # What fraction of the update is applied vs thrown away?
    total_applied = (np.abs(dC_intra).sum() + np.abs(dC_input_to_eng).sum() +
                     np.abs(dC_eng_to_input).sum() + np.abs(dC_output_to_eng).sum() +
                     np.abs(dC_eng_to_output).sum())
    total_thrown = (np.abs(dC_cross).sum() + np.abs(dC_cross_rev).sum() +
                    np.abs(dC_io).sum() + np.abs(dC_oi).sum())

    print(f"\nFraction applied: {total_applied / (total_applied + total_thrown):.1%}")

    # Actually apply without isolation and see what happens
    print("\n" + "="*60)
    print("Comparing: with isolation vs without")
    print("="*60)

    # With isolation (current behavior)
    org.C = C_before.copy()
    scaffold.reward(cue, mask, target, True)
    C_with_iso = org.C.copy()

    # Without isolation
    org.C = C_before.copy()
    w0 = init_state(org.rng, 1, org.N)
    _, samples = langevin(
        w0, org, org.rng, phys.query_steps, cue_b, mask_b, target_b, nudge,
        burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
        mu_extra=mu_extra
    )
    M_clamped = pair_moments(samples)
    w_ref = np.abs(samples.mean(axis=0)) * np.exp(1j * org.rng.uniform(0, 2*np.pi, (samples.shape[1], org.N)))
    M_free = pair_moments(w_ref[None, :, :])
    dC = scaffold.eta * (M_clamped - M_free)
    org.C = project(C_before + dC, org.mask, org.body.hermitian, phys.entry_cap)
    C_without_iso = org.C.copy()

    # Compare by testing decode
    for label, C in [("with isolation", C_with_iso), ("without isolation", C_without_iso)]:
        org.C = C
        w0 = init_state(org.rng, 1, org.N)
        w_test, _ = langevin(
            w0, org, org.rng, phys.query_steps, cue_b, mask_b,
            burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride,
            mu_extra=mu_extra
        )
        th = np.angle(w_test[:, L])
        scores = np.abs(np.mean(np.exp(1j * (th[:, None, :] - scaffold.codes[None, :, :])), axis=2))
        print(f"\n{label}:")
        print(f"  Score 0: {scores[0, 0]:.4f}")
        print(f"  Score 1: {scores[0, 1]:.4f}")
        print(f"  Action: {np.argmax(scores[0])}")

if __name__ == "__main__":
    main()
