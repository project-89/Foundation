#!/usr/bin/env python3
"""Debug: check code overlap with small register."""

import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minimal_scaffold import build

def main():
    scaffold = build(structure_seed=42, rng_seed=0, n_actions=2, modules=16)

    print("Full codes (16 elements each):")
    print(f"  codes[0]: {scaffold.codes[0][:4]}...")
    print(f"  codes[1]: {scaffold.codes[1][:4]}...")

    # Register has 2 units, so we compare to first 2 elements
    n_reg = 2
    print(f"\nRegister codes (first {n_reg} elements):")
    print(f"  codes[0][:2]: {scaffold.codes[0][:n_reg]}")
    print(f"  codes[1][:2]: {scaffold.codes[1][:n_reg]}")

    # Check similarity
    diff = scaffold.codes[0][:n_reg] - scaffold.codes[1][:n_reg]
    coh = np.abs(np.mean(np.exp(1j * diff)))
    print(f"\nSimilarity of first 2 elements: {coh:.3f}")
    print("  (1.0 = identical, 0.0 = orthogonal)")

    # A random 2-phase vector will score how well against each code?
    rng = np.random.default_rng(42)
    rand_phases = rng.uniform(0, 2*np.pi, n_reg)

    for a in range(2):
        template = scaffold.codes[a][:n_reg]
        diff = rand_phases - template
        score = np.abs(np.mean(np.exp(1j * diff)))
        print(f"\nRandom phases vs code[{a}][:2]: score={score:.3f}")

if __name__ == "__main__":
    main()
