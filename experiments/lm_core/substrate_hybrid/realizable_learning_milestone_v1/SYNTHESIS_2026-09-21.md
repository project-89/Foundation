# B14: finite-precision bridge completed at development tier

This non-promoting synthesis follows exact accepted evidence integration on
local main, closed record `99f2a6834fd3f172c808d9ae39e9cd463b418db5`.
The [B13 synthesis](SYNTHESIS_2026-09-20.md) remains historical evidence.
B14 establishes a bounded fixed-point implementation of that useful linear
learning mechanism on the previously known benchmark. It does not establish
oscillator realization or close the broader oscillator-learning milestone.

## Accepted evidence

- Source Work `lmw2-5bdf6e741dc1c2f4fb7a35d3109c3b36`: 30/30 engineering
  fixtures, accepted Decision
  `6648a45bc7e67b47409f28eaa7195bcfb16d1625bdd195f0f0ab047f6b9b50e7`.
- Formal Work `lmw2-bfb0f673b04bf93e86c6fd1bfeaa7ba3`:
  [corrected formal Decision](../../reconciliation/v2_receipts/lmw2-bfb0f673b04bf93e86c6fd1bfeaa7ba3/CORRECTED_FORMAL_DECISION_2026-09-21.md),
  digest `c49ad67fc2554e4b56717222b931c31ea22e41ed4b881bc3aa917a18ab87fd1f`.
  All 23 focused Lean statements compiled with allowed axioms only. Initial
  FATAL and the sole four-proof-body correction remain preserved; no statement
  or runtime change was used to repair the compiler failure.
- Toy Work `lmw2-50a5c131b0261e26fb59d5ac9c77c7ae`:
  [independent Review](../../reconciliation/v2_receipts/lmw2-50a5c131b0261e26fb59d5ac9c77c7ae/RR03_B14_TOY_REVIEW_2026-09-21.md)
  and [distinct Decision](../../reconciliation/v2_receipts/lmw2-50a5c131b0261e26fb59d5ac9c77c7ae/RR03_B14_TOY_DECISION_2026-09-21.md),
  digest `6cf2d41b922c1f4abe40a5ea122472ee6f67ddfe6a0c27a25926ea17d575f721`.
  One frozen run completed 896 observations, 13,552 performance queries and
  56 actual fresh-process checkpoint checks. All 207 pinned inputs remained
  unchanged. Review/adjudication inspected saved evidence without rerunning
  the experiment, fixtures, sampler or compiler.

## What the paired experiment established

| Arm | Current /912 | Window history /488 | Expired history /424 | Protected-correct losses | Max checkpoint bytes |
|---|---:|---:|---:|---:|---:|
| Fixed projected | 912 | 488 | 0 | 0 | 1084 |
| Exact projected | 912 | 488 | 0 | 0 | 1318 |
| Fixed unprotected delta | 461 | 365 | 0 | 122 | 1072 |
| Zero write | 0 | 0 | 0 | 0 | 386 |
| Reset | 768 | 448 | 0 | 28 | 1080 |
| Mismatched observations | 0 | 0 | 0 | 0 | 1084 |
| Strong key-value memory | 912 | 488 | 424 | 0 | 452 |

Fixed projected admitted all 128 current and 128 history writes, acquired
32/32 associations, revised 96/96 changed values correctly, and retained all
784 unchanged-correct exposures. These are finite repeated exposures, not
independent replications. Every arm also correctly abstained on 112 unknown
current queries. Refused writes and expired truths stayed in their denominators;
fresh-process checks were outside performance denominators.

All three declared competence, projection-benefit and observation-dependence
gates passed. KV nevertheless ties useful recall, wins expired-history recall
and uses less storage. Full answerable accuracy is 1400/1824 for projected
versus 1824/1824 for KV. No overall memory advantage follows.

## What the numerical and Lean bridge adds

The treatment uses 96 fixed-point integer coordinates at scale 2^24, with eight
current keys, four history positions and at most 32 ticks. It computes one
approximate projection, checks the actual direction against original protected
cues, and checks the rounded update's target and interference bounds. It does
not use an exact shadow learner or saved answer table.

The formal certificate-consumer chain bounds acquisition error, protected-write
drift and final read error. With its explicit premises, the 32-write-plus-reader
bound is `1/8 + 65/2^24`, approximately 0.1250038743, below 1/4 and the decoding
margin 1/2. This is not a proof that arbitrary cues will admit, that history
never expires, or that an oscillator supplies the assumed read-error bound.

Independent saved-data review checked 1,280 fixed-arm bank proposal certificates,
251,136 rounding certificates and 256 exact-reference bank updates. Maximum
fixed/exact score difference was `9/4194304` (about 2.146e-6); maximum coordinate
difference was `228901/110905786368` (about 2.064e-6). Largest observed immediate
target error was `1/4194304`; largest protected per-write drift was `69/67108864`.
The trajectories are close, not identical. These audits instantiate the finite
premises here; they are not whole-Python, Gram-Schmidt or hardware proofs.

Projected maximum paid numerical operations per observation was 17,044 under
100,000; its full checkpoint peaked at 1,084 bytes under 32 KiB. The 4,096-slot
reservation is logical accounting, not allocator measurement. Checked signed128
accepted arithmetic does not prevent wider rejected Python intermediates.
Native wall time was 47.271594 seconds and peak RSS 628,703,232 bytes; internal
measurements were 21.507204 seconds and 78,381,056 bytes. These are different
measurements, and this seven-arm run is not a matched speed comparison with B13.

## Lesson and next boundary

Finite precision did not destroy the useful correction mechanism on these
overlapping cues. Correcting a new target is insufficient by itself: delta
learned immediate targets but damaged prior answers. Conversely, protection
alone is insufficient: mismatched observations preserved 784 wrong exposures.
Competence requires both useful updates and protection of correct content.

The four B13 lineages were known before B14 design; all arms had zero outcome
selection budget. This is development refinement, not held-out generalization,
near-capacity robustness, indefinite learning, routing discovery or language
understanding. No formal registry, hypothesis state, architecture rung or
scientific credit is promoted. Immutable `oscillator_realization:false` and
`milestone_complete:false` remain unchanged.

Next is a separately scoped dynamical realization: cue-only phase evolution
through learned shared coefficients, finite-time readout and a measured error
bound, challenged by frozen dynamics, severed couplings, digital bypass and
strong KV. A digital answer fed to a phase servo would not qualify. Phase-mediated
readout alone would still not prove oscillator-native plasticity. The existing
Rust Kuramoto engine is the recommended target, but that target choice and its
new prospective contract remain pending; no oscillator run is authorized by
this synthesis. Transformer reattachment is another distinct integration stage.

Integration custody disclosure: the first integrator session accidentally used
read mode; the exact accepted main fast-forward occurred before its handoff was
refused. The read lease was explicitly expired, and proper write custody recorded
the already-performed integration without backdating in the closing record above.
No source, evidence or result was changed by that administrative correction.
