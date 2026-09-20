# B13 single prospective source correction

The initial source at `0384dcf3d4301a84588ee0638ea1283f9f1c7358`
received an independent static SOFTWARE attack and a separate formal-premise
audit. Neither review executed fixtures, the compiler, evaluation hashes,
sampled endpoints, or the experiment. This is the one corrected source pass,
not an outcome-selected redesign. CONTRACT.md and CLARIFICATION.md are unchanged.

The software attack found six substantive defects or gaps:

1. The unprotected delta control unnecessarily computed protected projection
   geometry and could fail on irrelevant work. It now constructs only its own
   normalized cue correction; protected cues are not even generated for it.
2. Division's zero-denominator rational comparison was not charged. It is now
   charged separately from division, including on refusal.
3. Source qualification did not enforce exactly 28 test methods. It now does.
4. The public checkpoint dispatcher parsed JSON before its byte/type guard.
   The guard now precedes parsing.
5. KV checkpoint accounting omitted oversized serializations and evictions
   attempted in subsequently discarded candidates. Serialization bytes and
   counts now precede size refusal. Decode/roundtrip work is also charged.
   Attempted, discarded, and committed record evictions are separate fields.
6. Runtime output lacked the promised gain and coordinate-headroom evidence.
   It now reports actual coordinate headroom, normalized gains and floor bounds,
   and the conservative triangle-premise values and truth flags. These
   diagnostics use the same paid rational-operation and bit ceilings. The
   triangle/gain truth flags are NOT additional admission gates: cancellation
   can satisfy the actual coordinate bound while failing the triangle premise.

The separate formal audit specifically noted that the coordinate-headroom
theorem's triangle premise is sufficient, not necessary, and was not implied
by the runtime's final-coordinate guard. This correction exposes that premise
instead of claiming its universal discharge. All 24 statements remain
UNCOMPILED pending the separately registered focused formal command. No claim
of general capacity feasibility or Python/Gram–Schmidt refinement is added.

The author's accompanying custody audit found two further boundary defects:
all fresh-read arms now validate the 32-byte nonce before restore; fresh-process
checks persist their checkpoint, nonce, and requests before reads and clear the
preceding operation's tape reference. Interrupted consumption stays unknown,
rather than being attributed to the preceding query. Successful fresh checks
continue to charge parent and child reads separately and each cumulative batch
tape ledger exactly once.

Regression assertions were added inside the existing 28 planted methods:
toxic protected geometry for delta, counted division, a cancellation case
that violates the sufficient triangle premise but is correctly admitted,
oversized/non-byte dispatch before JSON parsing, failed KV serialization and
discarded eviction accounting, and nonce validation before restore. These
assertions have not yet run. Evaluation identities, cues, labels, lineages,
denominators, success gates, arms, budgets and zero-selection policy are fixed.

This source is still unqualified engineering machinery. It is an explicitly
changed finite rational linear learner, not a demonstrated SH06/EP/oscillator
realization, transformer learner, general continual learner, or milestone
closure. Independent corrected source review, native engineering execution,
distinct adjudication, and later separately authorized formal/toy stages remain.
