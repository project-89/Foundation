# Normalized Residual Retraction V2 formal decision

Disposition: **COMPLETE**, at Rung 0 and only for the registered exact-discrete claim.

## Evidence consumed

- Corrected WorkSpec: `e7c2303d16dd212a59ff91af215156daba1b476b05ab54d1a80d078ad84f0070`
- Candidate: `7c92443b2944b1c42ac43062446c8faa6bb2891e63658603c2850d40f3c37075`
- Software Review: `1d3544a6b95366aee92648e8ff2ca8592b90c76b78e14ae0064af91d705d1ca1` (PASS)
- Source-stage dependency Decision: `d3f0a5d97a9e22ccfce927bfd9a185444389c38a0a4559efab4f530481fd1d63` (complete)
- Structural Lohe dependency Decision: `97185b468a6bfe5e079354463662967fbaaa505f072d162c50fc9d51e95b6f21` (complete)

The corrected authorization binds the complete 64-hex source SHA-256
`368b8dc669b46810c1c39fc4f5f122070b02c08bfe973118da39535791c9ff3c`
and exact size 9,226 bytes. The Candidate is a clean-main, receipt-only child of its declared
authority commit and binds the registered focused module build with exit code zero. The independent
Review binds the same source, receipt, Candidate ancestry, theorem surface, and absence of visible
proof escapes. This decision consumes that durable evidence and does not rerun Lean or broad CI.

The older malformed WorkSpec and its Candidate remain immutable historical objects. They are not
causal inputs to this decision and receive no credit.

## Credit granted

At those exact source bytes and the pinned Lean toolchain, the module establishes:

1. normalization is a sphere retraction on nonzero inputs;
2. normalized residual addition is definitionally the corresponding retraction-Euler step;
3. a unit base state plus a tangent increment cannot cancel the base point and its normalized update
   remains sphere-valued;
4. the geometric defect between the retraction update and ambient Euler update is bounded by
   `(1 / 2) * h^2 * ‖u‖^2`; and
5. the registered normalized-residual and generalized-directed-Lohe corollaries inherit only that
   exact discrete bound.

## Boundary retained

This decision grants no ODE local-truncation theorem, exact finite-time flow, continuous-depth
limit, generic LayerNorm or RMSNorm identification, trained-model approximation, empirical closure,
causal-intervention, integration, capability, or performance claim. It certifies a discrete
retraction identity and geometric defect bound, not that a transformer block exactly integrates a
continuous Lohe equation.
