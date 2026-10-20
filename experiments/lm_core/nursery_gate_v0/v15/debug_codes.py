#!/usr/bin/env python3
"""Debug: are the output codes asymmetric?"""

import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minimal_scaffold import build
from w1.organism_w1 import init_state, langevin, decode

def main():
    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)
    org = scaffold.organism

    print("Output codes:")
    print(f"  codes[0]: mean phase = {np.angle(np.exp(1j * scaffold.codes[0])).mean():.3f}")
    print(f"  codes[1]: mean phase = {np.angle(np.exp(1j * scaffold.codes[1])).mean():.3f}")

    # Check if the codes are meaningfully different
    diff = np.abs(scaffold.codes[0] - scaffold.codes[1])
    print(f"  mean |difference|: {diff.mean():.3f}")

    # Check decode - which code does the initial state match?
    cue = np.random.default_rng(1).uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)

    print("\nInitial settle (no learning):")
    w0 = init_state(org.rng, 1, org.N)
    w_final, _ = langevin(w0, org, org.rng, 500, cue[None,:], mask[None,:])

    # Output phases
    out_phases = np.angle(w_final[0, 32:48])  # output units (first module of hidden)
    print(f"  Output phases: {out_phases[:4]}...")

    # Which code matches better?
    from w1.organism_w1 import L
    action = decode(w_final[:, L], scaffold.codes)[0]
    print(f"  Decoded action: {action}")

    # Score each code
    scores = np.zeros(2)
    for a in range(2):
        code_z = np.exp(1j * scaffold.codes[a])
        out_z = np.exp(1j * np.angle(w_final[0, L]))
        scores[a] = np.abs(np.vdot(code_z, out_z / len(code_z)))
    print(f"  Code scores: {scores}")

    # What is the default output state (no cue)?
    print("\nDefault settle (no cue):")
    w0 = init_state(org.rng, 1, org.N)
    w_rest = org.rest(1, org.rng)
    out_phases_rest = np.angle(w_rest[0, L])

    scores_rest = np.zeros(2)
    for a in range(2):
        code_z = np.exp(1j * scaffold.codes[a])
        out_z = np.exp(1j * out_phases_rest)
        scores_rest[a] = np.abs(np.vdot(code_z, out_z / len(code_z)))
    print(f"  Default code scores: {scores_rest}")
    print(f"  Default action: {np.argmax(scores_rest)}")

if __name__ == "__main__":
    main()
