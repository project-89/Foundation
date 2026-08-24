# Normalization-flow obstruction formal software review

Verdict: **PASS**

This review is deliberately narrow. It audits Candidate
`c352146ec39acb58653cf4249aa8dd222b845745a70e0914af136bb0439bc398`
for WorkSpec
`a76534c8b3af41bafd57e8eeb5bba5c6d65d36788b9f5e0a072ee0ef5ed11605`.
It does not rerun Lean and does not promote `LMHYP-0028` scientifically.

## Custody and receipt identity

- The Candidate recomputes to its declared object digest and binds clean-main
  parent `99e14c1314e0dca2fbc1fbf2f4a15d8961067388`, tree
  `438cace75dfb5d99367bda5ab0676275fa540319`.
- Its sole candidate change is the authorized focused receipt. Candidate commit
  `ddcb338644ad963a40a591b7a2dc9f29f0ea1240`, tree
  `bf19920d0a78c578dba02b032dcb7d168f7b174e` has exactly that one added path.
- The focused receipt is exactly 1,715 bytes with SHA-256
  `cb161a697ad37880471b84e06875326b262b877a7fb66987c2cbf089c15bc21a`.
  It binds the registered command, exact WorkSpec, authority commit/tree,
  environment `4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`,
  exit code 0, 127 stdout bytes, and zero stderr bytes.
- The full immutable runtime receipt is
  `edb7ad648fc88a1b1d5befb11ee39a0ac7ebcd90c4531505ab5c11210003588d`.
  Its copy-on-write cache status is `verified_copy_on_write`, with source and
  isolated worktree cache verification both reporting 8,492 targets current and
  8,113 Mathlib artifacts verified.
- The exact reviewed Lean source is 5,370 bytes with SHA-256
  `aa3e86178954706951c5d76de2879db68971c1492ff05a8ad5fc3dc48ac3a1b4`.
  Its source-stage predecessor was separately completed by Decision
  `8772ec12a2207a312cbc87555af40ec822d1561f269a31aabfac535509e75c75`.

## Theorem audit

The source contains no `sorry`, `admit`, new `axiom`, `unsafe`, or effectful
escape. The declarations establish exactly the registered boundary:

1. `flowTime_injective` obtains injectivity from the homeomorphism attached to
   an actual two-sided `Flow` time slice.
2. `not_injective_comp_of_not_injective_right` and
   `not_injective_of_factorsThrough` prove that explicit factorization through a
   non-injective normalization makes the complete block non-injective.
3. `noninjectiveBlock_ne_flowTime` separates a genuinely non-injective ambient
   block from every time slice of that actual `Flow`.
4. `normalizationFactoredBlock_ne_flowTime` composes those results under the
   explicit no-restoring-bypass premise.

The proof does **not** infer block noninjectivity merely because normalization
appears somewhere in a residual block. It does not infer a global two-sided flow
from local Lipschitz regularity alone. It does not identify any ordinary or
trained transformer with the abstract block. It leaves quotient-manifold,
differential-algebraic, hybrid/reset, and genuinely discrete representations
open. No transformer-to-Lohe or scientific hypothesis promotion follows from
this PASS.

The Candidate therefore satisfies the WorkSpec's Rung-0 engineering claim and
is suitable for a distinct decision-maker's guarded completion.
