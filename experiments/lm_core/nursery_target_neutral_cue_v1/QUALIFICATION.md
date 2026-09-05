# Pre-execution source qualification

No training, evolution, experimental initial-state generation, or frozen seed
conversion occurred during qualification.

The first five-fixture invocation failed one static test: a string search for
"target" matched the constant protocol namespace "target-neutral", not a target
variable. The implementation was unchanged. The test was corrected to inspect
AST Name nodes instead of text, and an exact-decimal accuracy-margin fixture was
added. This failed qualification is preserved here; it was not a failed assay.

Corrected command:
`experiments/lm_core/run_exact_python.sh experiments/lm_core/nursery_target_neutral_cue_v1/test_contract.py`

Exit 0; 6 tests in 0.028 seconds. Fixtures cover every terminal, one-seed veto,
both comparison arms at both endpoints, byte-identical target/arm initial
pairing, no-cue target-vector erasure, zero output teacher coordinates,
state/error binding, generator signature/name isolation, and exact .30 margin.
No whole-repository test suite or Lean build was run.

Pre-run independent design review found four scope limits: 64 starts rather
than 320 independent draws; cyclic wrong-cue is dependent confusion-matrix
consistency; absence of a matched-norm alternative mapping control; and 1/16
accuracy quantization makes the .05 drop threshold require zero net correct
loss per seed/target. All remain limits; no frozen threshold is loosened.
