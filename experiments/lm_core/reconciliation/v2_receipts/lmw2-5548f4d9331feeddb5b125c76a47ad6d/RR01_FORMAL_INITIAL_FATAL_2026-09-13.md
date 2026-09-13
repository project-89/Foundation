# RR01 focused formal initial SOFTWARE review — FATAL

A review that finds nothing is a FAILED review. This review records actual compiler failures, not fabricated mathematical counterexamples. The exact proof set does not qualify. The inherited dependency build succeeded; the RR01 compile and complete-owned audit did not.

## Bound evidence and independence

- Work `lmw2-5548f4d9331feeddb5b125c76a47ad6d`; generation-0 Spec `5e054f0aa8dc955c09d3a8f35b12d9a7857ac86ec2cf95b943341eadfa7915ea`.
- Candidate `ec3114411b09b8e352ebc1c12eea1dcb3b21ff69d67758355ec26fab2344f2d4`; commit `479fb42753311f614eaf79b7dbc8c1dcf8028b6e`, tree `35208b824bc8c2ac55864b7a050cb29ced95ce24`.
- Inspected producer-closed clean HEAD `fd6fa8b7ab8cb2b30860feac91e78d50ba2a7df4`, tree `09c2b2d3a8267099c81db30a752bea47f2a08ff6`. Candidate adds only its focused receipt; source is unchanged from registered main `3a7bf43ae2e42785ce0ace66f112206c723e60cd`.
- Exact source `experiments/lm_core/substrate_hybrid/reliable_readout_v1/Reliability.lean`: SHA256 `7258c00c6e8ceb311b46342883058b0ff7ebd5abab3cda16e4db4b6f794df00d`; checker `formal_check.py`: SHA256 `e39209db3695f17bfe304226a79ecf641355c7ed8c246af5466f650fef598463`. Both independently hashed unchanged.
- Producer `codex-retention-builder-v1-4`, session `20260913T043826Z-codex-retention-builder-v1-4-096b53d9`; independent reviewer `fresh-lm-core-software-referee`, native `software_reviewer`, packet `built_rig_referee`, session `20260913T044335Z-fresh-lm-core-software-referee-d6348ea8`.

This is the initial review of the substantive focused formal Work, not a new engineering recheck. Prior independent design/engineering context is disclosed. The reviewer did not invoke Lean, tests, samplers, training, seeds, model inference, or replay; only saved-file/source inspection preceded this report/native-object/handoff lease. No source, raw evidence, main, hypothesis or Decision was edited.

Run `20260913T043723Z-6a47ad6d-check-rr01-conditional-r-32f3c37d` exited 1 after 254.642629 seconds, under the 3600-second initial allowance, with no lifecycle errors. Verified copy-on-write cache receipt identifies `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`, 8113 artifacts. Raw stdout records successful required `ExecutableAssociationKernel` dependency build (8529 jobs), followed by the single RR01 stdin compilation and its errors.

The focused receipt in this directory, `CHECK_RR01_CONDITIONAL_RELIABILITY_V1.g0.5e054f0aa8dc955c09d3a8f35b12d9a7857ac86ec2cf95b943341eadfa7915ea.operational.json`, is 2374 bytes/SHA256 `54098bde96bb8e460aaf303df04480537c145672731aa8a019d055ef5921604b`. Raw archive is under Git common directory `foundation-coordination-v1/research-runtime-v1/runs/WORK/RUN/` using the exact identities above. Independently read streams match Candidate bindings: stdout 10824 bytes/SHA256 `7c6fccd4aa26995e901933573fb398852a4f24fde43aa8632c298e80288933bc`; stderr 489 bytes/SHA256 `92f06d8eac3a9e2df29d2c6becd07e9fdfa17b34b2b810d70e116fe2e3d6b9da`. Raw receipt file is 5368 bytes/SHA256 `74826cd59e01793e1bb6b9cca3f6548cc4c2a32ff95b30e2ca26c784ad4af8b0`, internal identity `efb4c7e2f320e250d14a740382b512df8755d4b421f233d16fe7d8ea8952bdfe`.

## Actual blocking diagnostics

1. `positive_margin_correct`, source lines 65–68: final broad `simp [meanDecision, ht]` normalizes the threshold to an inverse and leaves `2⁻¹ < x`, although local `ht` has `1/2 < x`. Lean reports an unsolved goal.
2. `negative_margin_correct`, lines 71–75: the analogous broad simplification leaves `x ≤ 2⁻¹`, with the local negated threshold hypothesis unused. Lean reports an unsolved goal.
3. `finite_one_sided_tail`, line 88: `(1 / 4 : ℝ≥0)` causes synthesis attempts for `LE Type` and `OfNat Type 0`. The imported NNReal definition supplies a scoped `ℝ≥0` notation; this file opens only `BigOperators`. Explicit `NNReal` avoids relying on that unopened notation scope.

The appended axiom printout covers all 21 inventoried owned declarations, but five contain `sorryAx`: the two margin lemmas, the tail lemma, and its positive/negative read-failure dependents. This is elaboration recovery in a failed compilation, not an authored `sorry` escape and not an allowed audit outcome. The checker correctly raises at line 23 on compiler exit 1 before issuing its successful complete-audit JSON. The other sixteen clean printed entries and the inherited build success cannot be laundered into an overall proof qualification.

## Precise bounded repair recommendation, not authorization

Recommend only three proof-local replacements, retaining every theorem statement, numeric constant, definition, premise and checker byte:

- Positive margin final step: `simp only [meanDecision, if_pos ht]`.
- Negative margin final step: `simp only [meanDecision, if_neg ht, if_pos hf]`.
- Tail annotation: replace `(1 / 4 : ℝ≥0)` with `(1 / 4 : NNReal)`.

These avoid the observed simplifier normal-form mismatch and scoped-notation ambiguity without changing the mathematics. They are static proposals, not tested or guaranteed fixes. No checker relaxation, increased heartbeat/recursion allowance, new theorem search, source-scope expansion, or change to the accepted engineering mechanism/corpus is justified by these diagnostics. A distinct adjudicator must decide whether to authorize the single prospective correction under the same Work and remaining aggregate 3600-second budget; the observed run leaves 3345.357371 seconds of command time. No correction or retry is granted by this Review.

## Substantive statement limits, even if a future compile succeeds

The inherited object is the six-step `predictionRisk k false false`, equal to the probability of returned read=true at cue=false, not raw endpoint=true. The exact integer cutoff and zero mean 63/128 are the relevant objects. Count decisions retain strict 3968/4096 edges. The truth-side error gap 11/640, sample count 8192, one-sided exponent 121/25, and intended bound below 1/80 align with the actual Mathlib Hoeffding API. A two-sided deviation bound would not establish that same budget.

The independent centered sub-Gaussian variables in the read-failure lemmas remain explicit hypotheses; they are not instantiated from the Python endpoint arrays, deterministic SHAKE, or arbitrary learned coordinates. The count-to-mean lemma and inherited mean identity do not themselves supply an actual-product-law implementation theorem. The permission lemma assumes an already correct confident prediction; it is not universal acquisition or revision success. Other-cell retention uses the actual inherited guarded update but does not certify Python execution.

The eight-event theorem assumes each supplied event already has marginal probability at most 1/80. It does not derive those marginals from conditional reliability on reached histories. A rigorous runtime composition would need explicit reached-history/first-failure accounting; marking all stopped tails as later errors cannot automatically inherit the same per-step marginal bound. No independence between trajectory steps is required for the generic union inequality, but its explicit premises cannot be silently discarded. Finite saved development margins and 100% development scores prove none of these general probabilistic premises.

Disposition: FATAL for exact initial formal qualification. Preserve the receipt and all failed source/output as history. Deny proof-set/complete-axiom-audit acceptance and any registry, scientific, transformer, all-history, real-time, infinite-learning or architecture credit. Completed SH06 and accepted RR01 engineering remain untouched. Only distinct adjudication can authorize the narrowly recommended correction and any subsequent custody placement; this reviewer does not move main or issue a Decision.
