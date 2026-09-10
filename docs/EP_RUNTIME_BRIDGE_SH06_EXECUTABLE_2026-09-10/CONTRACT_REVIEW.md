# Initial independent contract attack — FATAL

Reviewer: `sh06_contract_referee`, a distinct read-only context, 2026-09-10.
Reviewed contract commit: `f8d944984ed3e5760a205c30641f2846bcf40221`.
This is a root-preserved transcript of the review response, not a native Review
or Decision and not a reviewer-authored Git commit.

The reviewer found one blocking defect: obligation 4 only requires an invertible
roundtrip and unspecified out-of-range rejection. It can therefore pass with a
different encoding from SH05 `Stored`, `pack`, and `unpack`. Required correction:
freeze the two coordinates in order, external integers in 0..65536 inclusive,
offset +32768 and inverse -32768; prove coordinatewise equivalence to the actual
SH05 pack/unpack and decoding success iff both external coordinates are valid.

Other binding findings: the six-step binary lazy Gibbs approximation is not
continuous dynamics; retain initial true, ordered innovations, hold=true,
strict threshold, cue alignment, false-minus-true branch ordering and selected
coordinate write. Include nonconstant words and trial batches. Inspect alternate
runtime implementation mechanisms as well as axioms. Initial preservation
requires Initial input. Branch-local creditless preparation is allowed under
the author lease; native SH06 scientific execution still requires accepted
predecessors and native dependencies. One corrected recheck remains available.

No source authoring or compiler call preceded this review.
