# Independent pre-execution source review

Disposition: **PASS at the declared TOY/development-only scope**, with the
interpretation and custody limits below. No FATAL source defect was identified.
This is a creditless pre-registration source review, not a native Candidate
software Review, independent replication, scientific approval, or Decision.

Reviewer: `fresh-lm-core-contract-referee`, distinct from the author.
Session: `20260905T190549Z-fresh-lm-core-contract-referee-3e9a60f2`.
The review explicitly permitted FATAL and required real falsifiers rather than
a ceremonial clean review. Findings below narrow what any result may mean.

## Exact inspected identities and scope

- Frozen protocol commit: `3c4a0d8f` (retained as an ancestor).
- Implementation/qualification commit:
  `a79c2d2f9ee5388f61c2a1344311325d086229b2`.
- Its independently checked tree:
  `5089a86975c7d7521a0e62d40cc95053e36b0df9`.
- Clean author-handoff tip inspected:
  `0bd0652e95acee543d20ceab55e10df121227f17`.

Read all six supplied files: `protocol.json`, `README.md`, `run.py`,
`test_contract.py`, `manifest.json`, and `QUALIFICATION.md`. Traced relevant
inherited V1.4/V1.2/V1.1/V1 association, trainer, endpoint scoring and release
mechanics, V2 output-pair ruler/carrier, and `run_exact_python.sh`.
No implementation file, protocol, test or inherited model was changed by this
reviewer. No test, training, evolution, initial-state generation or experiment
was run by this reviewer.

## Attacks resolved by the exact source

1. **Initial target leakage:** `initial_bank` receives seed text only, draws one
   unfiltered `(16,14)` uniform phase bank, and has no target/arm/outcome input.
   `batch_specs` copies the same start into every target/arm row. Each of the
   four banks is generated once. There is no rejection or near-memory centering.
2. **Hidden inference teacher:** `arm_spec` populates only the seven source cue
   coordinates. No-cue receives an entirely zero vector and strength zero while
   retaining the same trained association. The inference integrator call passes
   neither output-target nor output-clamp arguments. Requested identity enters
   nonoracle inference only through the intended source cue; oracle target
   conditioning is explicit. Endpoint target labels are used for scoring.
3. **Release contamination:** release receives literal copied pulse endpoints
   and calls V2 `evolve_rk4_batched_carriers` with the shared P5 carrier for every
   arm, including oracle. No cue, association drive or teacher enters release.
   This matches inherited V1.4's carrier-only release semantics.
4. **Pooling and comparator rescue:** `summarize` checks every target within
   each seed, including absolute accuracy, median output-pair error and drop.
   `classify` conjoins seeds and both comparison arms at both endpoints. Equal
   target counts make its per-seed accuracy balanced-target accuracy. Decimal
   rational comparison avoids a binary-float false rejection at the .30 margin.
   Oracle failure has first priority and cannot be rescued by learned results.
5. **State/ruler substitution:** each scored endpoint is also persisted as its
   full phase vector, with inherited output-distance/ranking receipts and state
   hashes. Full initial banks and the trained complex matrix are retained.
   The inherited scorer uses output-pair distances and target-independent
   nearest-address ranking, rejecting nonunique ties.
6. **Unregistered or mutable result path:** the manifest has one exact toy
   command, one output subtree and an exact predecessor WorkSpec/Decision
   dependency. `main` requires clean source and the exact output location,
   reserves a fresh output directory before training/RNG, and uses exclusive
   final-file creation. It records source commit, source hashes, versions and
   false scientific/capability-credit fields. Registration and execution remain
   coordinator responsibilities; this review does not itself grant them.

## Real findings and mandatory interpretation limits

1. **Repeated starts are not independent replication.** There are 64 generated
   starts and 320 paired requested-target trials per arm, not 320 independent
   draws. One deterministic trained association is reused for all four banks;
   these are not four independent training replications.
2. **Wrong cue is dependent evidence.** With identical banks and frozen
   nonoracle dynamics, cyclic wrong-cue trajectories duplicate correct-cue
   trajectories under different requested labels. Correct accuracy at least
   .75 for each target already bounds the cyclic off-diagonal error by .25.
   This retained gate is confusion-matrix consistency, not an independent
   specificity demonstration or arbitrary remapping robustness.
3. **The strongest-null claim has a boundary.** Zero association addresses
   whether the carrier plus cue alone suffices. No norm-matched alternative map
   is tested. Even success cannot establish this learning rule's superiority,
   arbitrary-label association, or a necessity of training rather than another
   equally strong map. README and manifest now preserve this restriction.
4. **Quantized aggregate retention is not per-trial persistence.** At 16 starts
   per seed/target, the accuracy quantum is .0625; drop at most .05 requires no
   net correct-count loss. Losses can nevertheless be offset by newly correct
   trials. Any statement about persistence of the same successful trials must
   be checked separately from retained paired endpoint arrays, not inferred
   from this aggregate gate. Frozen gates must not be rewritten after results.
5. **Aborted raw custody is incomplete.** Completed units are held in memory
   until final JSON writing. An interruption or timeout can leave operational
   receipts/progress and the reserved directory without completed-unit raw
   arrays. That is an unsuccessful attempt, not a complete evidence cohort; do
   not imply complete raw custody or rerun it to erase the failure. This does
   not block the declared one-shot toy route.

## Qualification and remaining boundary

The author reports six pure fixtures PASS in 0.028 seconds after correcting a
false-positive string-based static test to inspect AST names. The original
qualification failure and correction are disclosed in `QUALIFICATION.md`.
The reviewer inspected these test bytes but did not independently execute them;
their reported runtime result is inherited, not reproduced here. The fixtures
do not constitute an assay, fresh training, or independent dynamics validation.

The next permissible path is registration and one bounded toy execution under
the exact frozen command, followed by independent state-to-score inspection,
native software/results Review and a distinct zero-credit Decision. No new
assay, sweep, result-driven threshold change, scientific claim, architecture
mapping or capability credit follows from this source review.
