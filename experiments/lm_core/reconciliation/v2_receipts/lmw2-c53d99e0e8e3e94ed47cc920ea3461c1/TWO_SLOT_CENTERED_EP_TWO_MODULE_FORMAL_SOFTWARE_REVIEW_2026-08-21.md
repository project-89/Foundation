# Two-slot centered-EP two-module formal software Review

## Verdict

**PASS** for the exact Candidate
`b865e13fffc2a4d8d8cecdf58e93e6f19b2141e84aeeb9e6d3dc8af8c4322aad`
under WorkSpec
`c5842e1bdd642cae1fa32d97a4897d623d0bcfcc5d5cbfa9edf4fb7ff77eec4e`.

This is one bounded independent software Review of already-sealed formal evidence. I did not rerun
Lean, Lake, the cache verifier, CI, GenViews, an experiment, or any scientific seed. The verdict is
limited to the two exact source files and the receipt evidence named below.

## Reviewed lineage and topology

- Work: `lmw2-c53d99e0e8e3e94ed47cc920ea3461c1`.
- WorkSpec and Candidate content-addressed object digests recompute exactly.
- The WorkSpec binds completed dependency Decision
  `e57eeb3b78421c128afdb2af09af1263bf3b6a1ea4021248836b10e66ab246e6`
  for WorkSpec `795afbab8a39d6892a6c127b1ccbca466ea032cb2340122a37e61a33eab54afc`.
  Its integration commit `977cbcf4c78fcd143c3b4d7f9e91b2b0ac48dc99` is ancestral to the
  Candidate authority.
- Candidate authority is clean main
  `3d822161f20a38607d12d7893eccfb534517b84a` / tree
  `33f7824e7c768a365530cb85c3c06e3298e6d010`.
- Candidate commit `5365f6d9122f6a9170a175999d08d10531be9df8` is a direct child of that
  authority. Candidate publication `7ae04d472155f0fbbba5d1881c455f7be7814acd` is its direct child, and
  producer close `d16bbc607646da05c97dfdaf75beee1499388f19` is the direct child of the
  publication.
- The authority-to-Candidate delta is exactly one added path:
  `experiments/lm_core/reconciliation/v2_receipts/lmw2-c53d99e0e8e3e94ed47cc920ea3461c1/CHECK_TWO_SLOT_CENTERED_EP_TWO_MODULE_FORMAL_EXACT.operational.json`.
  No source, umbrella, registry, generated view, experiment, result, or capability path entered the
  Candidate.
- That focused receipt is exactly 5,259 bytes with SHA-256
  `6a5739f95b599ebffe84f17e289cbcc607192b0e91d920d8c70ab8a66e1f7d2a`.
  Its argv, environment, authority, producer, WorkSpec, exit status, and stream seals agree with the
  Candidate and WorkSpec.

## Operational receipt, cache, and toolchain

- External operational receipt self-digest recomputes as
  `6ea6c3ee1324a453751e6dfbc4a79ba4457b43daa5cea70a3dfde66effde19fc`.
- Run: `20260821T062848Z-ea3461c1-check-two-slot-centered--d14f0990`.
- Outcome `passed`, exit code `0`, signal `null`, duration `170.689682` seconds, `credit=false`.
- Lifecycle errors and cleanup errors are empty; work activity stopped, handoff completed, Candidate
  published exactly once, final git status empty.
- Expected and actual environment are identical at
  `4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`.
- Toolchain is exactly `leanprover/lean4:v4.31.0-rc1`. The authority's `lake-manifest.json` binds
  mathlib commit `d568c8c09630de097a046763c17b9ea99f95f950`.
- Cache custody says `verified_copy_on_write`, clone method `clonefile`. Both source and isolated
  worktree verification report `All targets up-to-date (8492 jobs)` and exact cache
  `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`
  with 8,113 artifacts.
- Stdout is complete and untruncated: 2,708 bytes, SHA-256
  `fc854fe417bed9ed00f7968ceb676cec46d8e7d941d562d2e0f1454c0669c4b4`.
  Stderr is complete, untruncated, and empty: 0 bytes, SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Exact sources and forbidden-token fence

The source bytes match at authority, Candidate, and producer close:

1. `Foundation/Rung0_Substrate/ReciprocalTwoSlotSuccessorRepresentation.lean` — 15,357 bytes,
   SHA-256 `30622314b4b75f6c2ac54594a70c05d5f5bbc10bcecefac640e05b58f121b216`.
2. `Foundation/Rung0_Substrate/CenteredEPRefinesTwoSlotProtectedUpdate.lean` — 30,591 bytes,
   SHA-256 `d3f6ad0764bf9936b6f28749a3774836ca5756bd6f19c917320f763aaa239edc`.

Independent exact-byte inspection finds no whole-word `sorry`, `admit`, `axiom`, or `unsafe` in
either source. The command checks the same seals both before and after qualification and starts and
ends from a clean worktree.

## Complete focused build transcript

The sealed stdout contains the cache-verification prelude, then one focused build over exactly the
two named targets. It terminates with:

- `[8510/8511] Built Foundation.Rung0_Substrate.ReciprocalTwoSlotSuccessorRepresentation`;
- `[8511/8511] Built Foundation.Rung0_Substrate.CenteredEPRefinesTwoSlotProtectedUpdate`;
- `Build completed successfully (8511 jobs).`

The only warnings are two deprecation warnings replayed from the existing Kuramoto dependency.
They neither alter the two exact sources nor contradict the successful target builds.

## Focused axiom audit

The exact temporary audit source imports only the centered-EP module and issues fourteen explicit
`#print axioms` commands. Stdout contains exactly fourteen distinct reports for the two registered
capstones and twelve load-bearing representation, swap-obstruction, addressing, capacity,
finite-temperature EP, protected-retention, residual-decomposition, norm-budget, and
zero-residual declarations. Every report is a subset of the allowlist
`{propext, Classical.choice, Quot.sound}`. There is no `sorryAx`, missing declaration, unexpected
axiom, audit stderr, or truncated output.

## Claim-boundary audit

The theorem surfaces and WorkSpec ceiling agree:

- The reciprocal carrier realizes a **supplied** linear successor map through typed clamp/read
  ports. It does not learn a map or temporal delay.
- One-sided swapping exposes the adjoint only under the explicit mismatch witness; simultaneous
  slot-and-port swapping is the covariant recovery.
- Exact addressing is conditional on supplied orthonormal codes and retains the finite-dimensional
  capacity ceiling.
- The centered finite-temperature EP theorem is a finite-ensemble derivative plus a conditional
  residual ledger. Telemetry, calibration, settling, sampling, projection, and physical write data
  remain supplied premises.
- Exact protected-update equality is proved only under separately supplied zero-residual
  hypotheses. The positive-ridge or physical write is not silently identified with the EP
  derivative.

Accordingly this Candidate earns only conditional Rung-0 kernel qualification of the two exact
modules. It earns no extra source custody, Foundation umbrella import, registry discovery,
full-project or CI qualification, temporal discovery, sequence learning, sampling concentration,
calibration truth, nonzero novelty, protected-rank growth, device or skyrmion conformance,
thermodynamic interpretation, experiment or result, Physical Nursery or Living Mind capability,
integration, safety, or architecture-rung credit.

## Hostile conclusion

Receipt substitution, source substitution, cache/toolchain substitution, incomplete-transcript
laundering, forbidden-token or axiom laundering, and claim-ceiling widening were all resisted.
There are no punches. The next lawful step is one genuinely distinct evidence adjudicator; this
reviewer does not issue the Decision.
