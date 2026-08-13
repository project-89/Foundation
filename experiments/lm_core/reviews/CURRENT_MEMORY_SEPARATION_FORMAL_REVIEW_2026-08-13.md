# Typed Current–Memory Separation — Fresh Formal Review (2026-08-13)

## Verdict

**PASS**, narrowly and creditlessly, for `LMFORMAL-0017` at source commit
`4d301dce4fe78f2a57f86db3f21f48e4d91c6b38`, submitted by event
`20260813T133619Z-LM-CORE-RIG-decision-f0cd206ea324` and handed off at exact tip
`61ff60651fbf83c3264c04c1d84c79e3966f4a04`.

The accepted object is a typed finite-product construction and explicit supplied-coordinate
positive control. It does not prove learned, retained, persistent, useful, stable, routed, or
task-relevant memory or current. It grants no runtime, integration, capability, promotion, or rung
credit.

## Custody and independence

- Author/integrator: `codex-sol`. Referee: `fresh-lm-core-software-referee`, the packet-assigned
  `built_rig_referee`, distinct from author and future adjudicator.
- Review began read-only at clean submitted tip `61ff606`. The source commit is its ancestor and
  creates only `Foundation/Rung0_Substrate/CurrentMemorySeparation.lean`; later candidate commits
  contain only submission/work-state and handoff records.
- Exact source: tree `7b112d32b9b3b119dcf9edfba9306be81938b0de`, blob
  `af5865eb4c4450ec94fd1a1b801e8bcc17fbb712`, 14,527 bytes, SHA-256
  `1e005792467be809eeff289751648859c31d26e50515e65ea585ea20ee8b12a1`.
- Canonical compact hashing of the copied formal-request substance independently reproduces
  `dcec4431b7ab0a70cc91ad9f803438f993db1896e0cc12e6369b7e35b516cb9c`.
- The fourteen sealed outputs are unique and equal exactly the fourteen theorems in the source.
  All-ref history finds their sole introduction at `4d301dc`; no duplicate was found.
- All five registered dependencies are complete with PASS. The exact source path is in packet
  scope, while `Foundation.lean` and generated views remain untouched.
- Tests used the verified complete non-main cache rooted at
  `/Users/parzival/.codex/worktrees/lm-formal-status-v2/.lake`, with exact manifest/toolchain bytes
  and 8,112 Mathlib oleans. Lake operations were serial; the main cache was not used.

## Mathematical audit

`ReciprocalMemory n` and `DirectedCurrent n` are different subtypes: the first carries the
pointwise symmetry invariant, the second antisymmetry. Swapping them fails elaboration. Their raw
matrix constructors visibly apply `symPart` and `antisymPart`; the matrix accessors recover those
projections exactly. A typed directed current's matrix is fixed by `antisymPart`.

`phaseOnlyCurrentField` reads only the stored `DirectedCurrent` into the direct phase velocity.
Its reciprocal-memory and directed-current velocities are definitionally zero, and phase velocity
is definitionally independent of reciprocal memory at fixed phase/current. The trajectory theorem
requires an explicit `HasDerivAt` premise for the phase path and lifts it with two constant supplied
coordinates. Its raw-matrix bridge reduces precisely to
`directNonreciprocalFlow (antisymPart Kcurrent)`.

The complete-memory and arbitrary pure-readout equalities quantify only the explicitly constructed
`phaseOnlyCurrentTrajectory`, which reuses one supplied memory coordinate definitionally. They are
not statements about arbitrary solutions and do not infer global constancy merely from a zero
velocity at one time.

`overlappingRankOneMemoryWrite` changes only reciprocal memory by `a • newCode`; phase and directed
current are preserved. Its detector exposes both load-bearing premises: nonzero overlap with the
selected prior code and nonzero encoding along the new reciprocal code. The proof uses
`plastic_write_displaces`. `not_every_nonzero_encoding_displaces_prior` specializes the existing
`segregated_escape` witness and correctly blocks arbitrary or orthogonal-write promotion.

## Kernel, metadata, and hostile checks

- Direct source compilation: **PASS**; the visible type-mismatch output is the expected embedded
  `#check_failure` control.
- Module build: **PASS**, 8,500/8,500 jobs.
- Axiom harness SHA-256
  `26f164b4c43ef993bd2d2bf9c887753ebbb79bb773619f21d5761b0f6b426e8d`: all fourteen outputs use
  exactly `propext`, `Classical.choice`, and `Quot.sound`; all six `NodeMeta` values are axiom-free.
- Six NodeMeta records are rung 0, `.proven`, tagged `LMFORMAL-0017`, and point to sealed outputs.
- `git diff --check 4d301dc^ 4d301dc`: **PASS**.

Independent hostile harness SHA-256
`12bce9c2a45ec61b40e5ff57c13f82ac2cc832981eb3e0ae6736907e2bab0d16` compiled successfully. Its
expected `#check_failure` diagnostics and positive counterexamples verify:

1. wrapper swapping is ill-typed;
2. arbitrary raw matrices cannot inhabit either wrapper while omitting its projection/invariant;
3. feeding reciprocal memory into phase destroys the correct definitional independence;
4. nonzero memory velocity destroys the zero-velocity theorem;
5. removing overlap is refuted by a nonzero encoding orthogonal to the prior code;
6. removing nonzero encoding is refuted by the zero write even with overlapping codes;
7. the accepted segregated witness refutes an all-write/orthogonal-write detector;
8. `t ↦ t²` has zero derivative at zero but is not globally constant, blocking the arbitrary-
   solution constancy overreach.

## Disposition

The fourteen sealed declarations are kernel-clean, non-duplicate, correctly typed, and honestly
scoped. A distinct trusted adjudicator may adjudicate `LMFORMAL-0017`. No generated-view integration
or broader Living Mind conclusion is authorized by this PASS.
