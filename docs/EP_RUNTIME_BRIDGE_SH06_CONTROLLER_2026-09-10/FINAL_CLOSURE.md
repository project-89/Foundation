# SH-06 executable controller — bounded source slice verified

2026-09-10. **This controller source slice is complete and independently reviewed
at source stage. Whole SH06, main integration and the transformer experiment
remain open.** No background process or subsequent execution is implied.

## What is verified

`Foundation/Rung0_Substrate/ExecutableAssociationController.lean` provides an
executable measured-sine port, actual sampled read, own-prediction latch,
SH05 cell-0 revision controller and exact SH05 logical checkpoint. Sensor
agreement derives from explicit phase-noise and measurement-error bounds;
decoded equality is not assumed. Tick/series refine the existing SH05 learner,
preserve admitted-state bounds and protected cell 1, and consume the eight-write
permission. Logical restart preserves current memory and clears pending/control.

The performance repair materializes the two current integer coordinates between
ticks. Its new universal identity theorem preserves the original series proof
statement. Tests and expected results were not weakened. The same diagnostic
that previously timed out after 300 seconds completed in 53.14 seconds after
the repair. This is a specific observed completion, not a general benchmark,
worst-case latency proof or heap bound.

## Exact successful evidence

- Source/result candidate: 2a68ba6d31664a8b9c7369ede9219d79f6ea9650.
- Source SHA256: 6249a05570c3564bb97a29cb89ed4022a7b16361931fcd4087dddb8acaba9085.
- Olean SHA256: fe635985ffee242f34cd374df2b218cc0b9b10ecdb8254b106037aeb3ec12bdc.
- Call007: **31 named theorem declarations compile**, exit zero.
- Call008: **all 30 unchanged executable checks pass**, 53.14 seconds, exit zero.
  Raw SHA256: 38832c536634a5f7294d6ebd3533981178d63fc3e6253c0620b7a91015a9920e.
- Call009: fresh audit of **60 theorem declarations and 45 definitions**,
  including generated helpers; **zero forbidden axioms**, 168.86 seconds, exit
  zero. Raw SHA256: c2beb67291aba6e9ac57cb4f03ea4cdd7e850629163e9a058b9eb8edd42d770a.
- Independent exact-result PASS with limitations: FINAL_RESULT_REVIEW.md.

The three successful receipts and their source snapshots bind the same repaired
source/artifact pair. The diagnostic SHA256 remains
e0f15229fa02ece1d3330a23b12c3b52de1950ef2b4a60d3e010315cbec22aca.
The auditor checks transitive dependencies against propext, Classical.choice
and Quot.sound, including definitions and generated declarations. Existing
dependency caches are trusted inputs; this is not a fresh full dependency build.

Strict program checking passed before final custody closure: 31 claims,
21 packets, 1965 events, 18 organs, 560 registered Lean nodes. The new source
has not been added to the registry/umbrella or canonically integrated. Main
remained clean at 4f35598782a9d91ab7cc6c374d45631b6955b3a1. Source and evidence
are on codex/sh06-runtime-bridge-20260910 in the existing working checkout.

## Preserved history and budget

Nine calls belong to ONE existing controller attempt: initial proof-tactic
failure; successful initial build; frozen-harness elaboration failure; initial
owned audit; explicitly authorized whitespace continuation timeout; bounded
profiling; repaired build; passing unchanged diagnostics; final owned audit.
Initial contract FATALs, correction/recheck, source reviews, all failures, raw
logs and snapshots remain committed. The original begin.json and original
elapsed deadline were not rewritten.

The user separately authorized the two whitespace joins, profiling/performance
repair, and one final five-minute audit window after the original elapsed
deadline. Call009 records both the original deadline and that explicit window.
It finished within its 300-second cap. There is no automatic retry or further
authorization attached to unused historical call slots. At final audit completion
the attempt's artifact accounting was 1980789 bytes and free space was
103501471744 bytes. Cache overlays use links, not copied dependencies.

## Scope that remains open

The API revises cell 0 from existing learned memory; it is not the complete
acquisition interface. Measurement validity remains an external premise.
Public constructors are not unforgeable provenance or OS isolation. Typed
logical wires do not certify raw parsing, physical phase reset, byte layout,
filesystem atomicity or crash recovery. No PRNG law, fixed live-memory bound,
transformer checkpoint/tokenizer/adapter, hardware experiment or scientific
control comparison was executed or certified here.

Next SH06 work must complete acquisition/process/resource interfaces and the
frozen-transformer integration without changing the learner. Scientific
execution still needs native registration binding accepted same-object
predecessor evidence and independent adjudication, followed by the matched
reset/no-learning/scramble/context/lookup/nonoscillatory controls. These source
proofs do not supply missing Decisions, infinite learning, oscillator advantage,
general intelligence or consciousness.
