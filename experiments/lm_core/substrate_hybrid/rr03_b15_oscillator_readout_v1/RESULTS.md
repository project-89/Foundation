# B15 result: an answer-blind phase retrieval bridge

Accepted bounded development result, 2026-09-22. Numerical Kuramoto phase
dynamics retrieved the retained associations in all 128 saved B14 projected
checkpoints, without receiving labels, expected scores or target phases.
Digital learning had produced these checkpoints through 32 acquisitions and
96 revisions across four development lineages; learning was not rerun here.

| Reader condition | Current queries correct | Recent-history queries correct |
|---|---:|---:|
| Evolving phases with learned couplings | 912 / 912 | 488 / 488 |
| Frozen output phases | 0 / 912 | 0 / 488 |
| Severed learned couplings | 0 / 912 | 0 / 488 |

Both controls abstained on all 1,400 answerable queries. Reader inputs were only
the selected learned integer weights, cue signs, mode and fixed step count.
Output phases started at zero and evolved for 512 steps; the decoder read their
final phases. Exact scores and labels were computed/retained only by the
separate evaluator, never supplied to the reader.

Maximum phase-reconstructed score error was
`2982389258713 / 2251799813685248`, approximately **0.001324447**, below the frozen
`1/64 = 0.015625` limit. All 24 prospectively selected fresh-process recovery
responses were valid and byte-identical to their primary responses.

The full denominator remains **1,512 / 1,936 correct**, not 1,936 / 1,936:
112 unknown-current queries correctly abstained through digital metadata,
while all 424 expired-history queries remained unanswered and incorrect.
These metadata outcomes are not oscillator retrieval successes. The inherited
key-value baseline also answered all 424 expired queries and used at most
452 checkpoint bytes versus 1,084 for the projected learner. The phase reader
additionally serialized up to 6,381 state bytes per query, plus scratch,
trace, transport and computation. No efficiency or superiority is established.

The accepted 18 conditional Lean statements connect ideal real clamped-phase
drift, equilibrium/decoder identities, negative local linearization and
readout-error composition. This finite run checked the two bit-preservation
premises on all 4,200 evolved bit scores: learned-score error at most
`9/4194304 <= 1/4`, and phase-readout error at most `1/64`. It does not prove
universal f32 convergence or arbitrary-schedule stability. The initial failed
formal attempt and its sole correction remain preserved.

The sole toy run used 54.472356 seconds of native resource wall time (the
driver measured 24.507542 seconds), and saved 38,440,101 bytes of artifacts.
Native peak RSS was 628,604,928 bytes; cooperative driver sampling reported
742,162,432 bytes over its different boundary. All declared limits held.
No additional run was used to select or improve this result.

This establishes **phase-mediated retrieval of digitally learned associations
on a known finite corpus**. It does not establish oscillator-native plasticity,
physical hardware, full-engine or transformer integration, held-out
generalization, scientific/rung credit, infinite learning or milestone closure.

## Authority and evidence

- Work: `lmw2-fa34edcde65f208cc17192286b4321f7`.
- Independent saved-result Review: `a2c4d6a8cb00992486cd26f511629d990614a16a302d8a0674cd27498c36795f`.
- Distinct acceptance Decision: `3626f6e830a42f23ed3e4ae4011ea9b78d6d7fcecf9666c5fc245af6673195a6`.
- Accepted closed evidence tip: `9f07711f9ad8e322506f500cd0723ff6e4bd1161`.
- [Full independent Review](../../reconciliation/v2_receipts/lmw2-fa34edcde65f208cc17192286b4321f7/LEARNED_STATE_REVIEW.md).
- [Decision](../../reconciliation/v2_receipts/lmw2-fa34edcde65f208cc17192286b4321f7/LEARNED_STATE_DECISION.md).
- [Saved summary](artifacts/learned_state_v1/summary.json) and
  [artifact hashes](artifacts/learned_state_v1/manifest.json).

This document is non-promoting synthesis; machine records above remain authority.
