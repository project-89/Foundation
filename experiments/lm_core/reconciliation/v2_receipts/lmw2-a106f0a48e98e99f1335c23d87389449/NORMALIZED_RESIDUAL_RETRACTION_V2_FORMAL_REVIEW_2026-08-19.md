# LMHYP-0023 corrected formal qualification — software review

Verdict: **PASS**, restricted to the registered Rung-0 claim ceiling.

## Exact evidence custody

- Work: `lmw2-a106f0a48e98e99f1335c23d87389449`
- WorkSpec: `e7c2303d16dd212a59ff91af215156daba1b476b05ab54d1a80d078ad84f0070`
- Candidate: `7c92443b2944b1c42ac43062446c8faa6bb2891e63658603c2850d40f3c37075`
- Candidate commit/tree: `d8b880761551313033efa550cf0ca2c6d91dea31` / `be9e67def5e9db2a77bbddb02c98918e37849aa8`
- Clean candidate parent: `680d741de9042adbcc1fdcd9ae452520613d9b02`
- Frozen source: `Foundation/Rung0_Substrate/NormalizedResidualRetraction.lean`
- Source SHA-256/bytes: `368b8dc669b46810c1c39fc4f5f122070b02c08bfe973118da39535791c9ff3c` / `9226`
- Focused receipt SHA-256/bytes: `8c2cbccbfc70402af187f8e2b99d0c44dee6b0503735581f3a0b1d0aae69c3ee` / `1722`
- Exact command: `lake --no-cache build Foundation.Rung0_Substrate.NormalizedResidualRetraction`
- Outcome: exit `0`, stderr `0` bytes, verified clean copy-on-write execution.

Mechanical source binding recomputed from the candidate authority commit matches the complete
64-hex digest and byte count in the corrected WorkSpec. The Candidate changes only the durable
focused receipt. Its clean-main seal binds its parent to the exact authority commit and tree.
`foundationctl lm-work-object-check` passed for the exact Candidate.

## Adversarial attacks

1. **WorkSpec/source substitution — resisted.** The corrected WorkSpec binds the full source
   digest and 9,226 bytes. The older malformed authorization and Candidate are not causal inputs
   and receive no credit.
2. **Receipt/COW substitution — resisted.** Registered argv, environment digest, authority
   commit/tree, sole changed path, receipt digest, exit code, and empty stderr agree.
3. **Unsound proof escape — resisted.** Complete frozen source inspection found no `sorry`,
   `admit`, new `axiom`, or `unsafe` declaration. Proofs elaborate through the pinned kernel.
4. **Claim inflation — resisted.** The module proves the exact discrete normalization identity,
   sphere-valuedness for tangent increments, and a quadratic geometric defect from the ambient
   Euler state. It does not compare the step with an exact ODE solution.

## Granted boundary

PASS supports only this exact-byte statement: normalization is a sphere retraction on nonzero
inputs; normalized residual addition is definitionally its retraction-Euler step; a tangent
increment at an inner-product unit state cannot cancel the base state and remains sphere-valued;
and the retraction-versus-ambient-Euler geometric defect is at most
`(1/2) * h^2 * ‖u‖^2`, including the named normalized-residual and generalized-directed-Lohe
corollaries.

No ODE local-truncation theorem, exact finite-time flow, continuum limit, generic LayerNorm
model, trained-model identification, empirical result, integration claim, or capability claim is
granted.
