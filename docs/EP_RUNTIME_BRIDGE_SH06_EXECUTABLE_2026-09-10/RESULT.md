# SH-06 first executable-kernel link

2026-09-10. **Bounded source slice complete; whole SH-06 remains open.**

`Foundation/Rung0_Substrate/ExecutableAssociationKernel.lean` provides safe
executable Lean implementations of the exact SH01 integer polynomial, cutoff,
six-step lazy sampler, prediction, full two-branch 16384-trial update and SH05
admission guard. The implementation refines the existing reference definitions
for every input, using kernel-checked definitional equality. It is not a second
learning rule or an assumed runtime correspondence.

Twenty-one named theorems include full proposal and guard equality, Initial
preservation, other-coordinate preservation, accepted/rejected behavior, finite
sequential refinement and exact ordered SH05 serialization compatibility.
Accepted deserialization is equivalent to both external coordinates being in
0..65536 inclusive. Encoding adds 32768; decoding subtracts it. Logical wire
coordinates and functional states are not a byte/heap allocation certificate.

## Verification

One bounded source-authoring attempt used four calls: one retained proof-tactic
failure, successful compilation, 17 passing executable diagnostic vectors, and
an all-owned axiom audit. The audit checks 35 theorem declarations and 38
definitions including generated helpers, with zero forbidden axioms. Exact
source/compiled/log identities and toolchain are in AUTHORING_CLOSED.md.
CONTRACT_REVIEW.md preserves the initial storage-contract FATAL;
CONTRACT_ADDENDUM.md and CONTRACT_RECHECK.md record its correction before source
authoring. SOURCE_REVIEW.md preserves the independent exact-source PASS and
five binding limitations. No expensive full-release gate was consumed.

No inherited source, umbrella, registry row, native Work/Decision, hypothesis,
architecture status or canonical-main source changed. The proof candidate and
all four source snapshots/diagnostics are committed on
`codex/sh06-runtime-bridge-20260910`. The current attempt uses an overlay of
links to the existing build cache, not duplicate Lean dependencies.

## What remains for the requested hybrid

This implements only the first refinement link in SH06 intake
`RSCH-db97b5b066a944399817`. The next scoped work must preserve this executable
learner and bind the actual noisy cue/readout ports, SH05 observation/mismatch
controller, current-state persistent storage, finite-resource implementation
and scheduler. The exact checkpoint, tokenizer, transformer runtime, adapter,
information policy and evaluation protocol still need to be fixed.

Before scientific execution, native registration must bind the accepted
same-object predecessor evidence and its exact Decisions. The existing SH05
closure explicitly excludes native scientific acceptance; do not silently
upgrade it or edit the immutable series to pretend this dependency is closed.
This readiness debt is distinct from completed formal-source integration.

Then test the bounded hybrid against reset, frozen-learning, scrambled-memory,
context-only, lookup/retrieval and nonoscillatory-memory controls with matched
information, selection and resource budgets. Keep SH05's lookup-superiority
result binding. A causal substrate effect and oscillator-specific advantage are
separate possible outcomes; neither is implied by these executable proofs.

No transformer inference, training, model download, scientific run or physical
hardware experiment occurred in this slice. No claim of infinite learning,
general intelligence or consciousness follows. This report is a source-stage
checkpoint, not whole-milestone completion or a running background process.
