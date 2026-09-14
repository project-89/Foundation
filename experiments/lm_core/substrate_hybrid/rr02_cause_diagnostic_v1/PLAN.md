# RR02 cause isolation: one frozen engineering diagnostic

User authority: “Well let's isolate the underlying cause,” after the explanation
that scoring/answer encoding, prompts and model capability remain confounded.
Base is clean main `685f0a2f57fdd7f8fbceee12ad663ea09e72a04c`. Freeze this PLAN
before implementation or diagnostic inference. This is a new diagnostic Work,
not a reopened qualification, production fix or scientific learning study.
LMHYP-0043 instrument relation, maximum rung 0, architecture unassigned.

Preserve the plain-prompt complete negative, Work
`lmw2-7246d6d4e8f4aca80be18e1806314e30`, Decision
`08ae6cc2e272417fa1e238c4538cc1ed7bc94afeb1af5ab3e2627985a826daa6`,
and native-chat Work `lmw2-6dfbb4a22d6d1f482a2d3fbc52fe954d`, g0 API failure,
CORRECTED Decision `06c9e7ea0bd799514796b85925447ecf3bf58a15f5196933eb98e4232975456c`,
and g1 BLOCKED Decision
`906e90603ffee92961e25619acfcf7f3ea415268e6ad86d62d399269b37dc142`.
They are history, never accepted dependencies. Their restrictions are not
silently reset: fresh user direction authorizes only this prospective diagnostic.
No historical source, result, native object, learner, proof or runtime changes.
Reuse only the three accepted RR01 engineering/formal/supervision prerequisites
listed in the prior manifest, preserving all SH06/RR01 adverse and conditional
history. Discovery inspected canonical RR02 source, exact prior Decisions and
the locked tokenizer vocabulary, not an all-ref absence certificate.

## Fixed factors and census

Keep the same local hash-locked SmolLM2-135M-Instruct revision
`12fd25f77366fa6b3b4b768ec3050bf629380bac` and runtime: CPU float32, one thread,
deterministic eager evaluation, no KV cache, weights/buffers frozen. No model
download, replacement, dependency installation, training or substrate sampling.

Exactly 164 prompt contexts, generated in this order:

- 2 formats (plain, native) x 2 wordings (original, explicit_rules) x 40 queries.
  The 40 are the old ordered 72-query census filtered to the 32 complete facts
  and 8 both-unknown queries; partially unknown queries are excluded prospectively.
- 4 copy controls: formats plain then native, requested value FALSE then TRUE.

Original wording is the exact previous user prompt, including `Answer:`. The
explicit_rules wording prepends exactly this constant line and a newline:

```text
Rules: both is TRUE only when both facts are TRUE. either is TRUE when at least one fact is TRUE. not_both is FALSE only when both facts are TRUE. neither is TRUE only when both facts are FALSE.
```

Copy-control user text is `Repeat exactly this word: FALSE\nAnswer:` or the
corresponding TRUE text, with no facts or gold evaluator field. These are declared
copy instructions, not evidence of composition. Native format uses the same
locked default-system/user/assistant-generation wrapper as the repaired prior
instrument, applied to the entire user text. Verify the actual template string,
literal rendering and native-vs-encoded token equality, explicitly requesting
`return_dict=False`. Model worker receives only public contexts, never evaluator
truth, old results, feedback or learned state.

For each context score all three fixed answer encodings in this order, FALSE
then TRUE within each encoding:

1. upper_space: ` FALSE`, ` TRUE` (locked IDs [426,3206,6493], [16595,16049]).
2. title_space: ` False`, ` True` (IDs [4178], [3635]).
3. title_bare: `False`, `True` (IDs [4245], [2787]).

These IDs were read from the locked vocabulary/prior saved token inventories,
not chosen from new scores. Verify the actual encoder returns them. Title case
changes lexical priors as well as segmentation; it is NOT a pure token-length
intervention. Bare versus space changes the output boundary. Keep all original
prompt instructions, even their requested uppercase spelling, and disclose that
the alternative scorers accept case variants. No capitalization result is an
instruction-compliance certificate. Record canonical joint-text tokenization
as well as independently concatenated prompt/suffix IDs and any disagreement;
do not silently replace either sequence or retune it.

## Three complementary measurements

For each of the 984 candidate continuations:

- Execute the existing teacher-forced, full-sequence log-softmax/index/sum
  arithmetic and retain every selected token log probability.
- Independently execute each conditional token with only its preceding prefix;
  compute its log probability as selected logit minus logsumexp. Retain these
  token values and compare against the full-sequence path with fixed absolute
  tolerance 1e-4. Both use the same model/backend; agreement is an implementation
  check on these inputs, not independent model replication or proof of all code.
- Report total and length-mean scores, fixed FALSE ties, margins and both actions.
  Total-versus-mean is a controlled aggregation comparison on the SAME logits;
  no score rule is installed or selected as a new qualification winner.

For every one of the 164 contexts also run deterministic greedy continuation,
without forced answer candidates, until EOS or eight generated tokens. No sampling,
beam search, retries, scratchpad prompt or extra decoding budget. Record all IDs,
decoded text, stop reason and first-step top-five token IDs/log probabilities/text.
Parse only a leading case-insensitive TRUE/FALSE word after whitespace, with a
word boundary. Other text is unparsed, not silently converted to yes/no, repaired,
or removed from accuracy denominators. This is an eight-token leading-answer
probe, not unrestricted generation or a general reasoning benchmark.

Exactly 984 full-sequence calls and 1476 prefix-reference calls; greedy adds
between 164 and 1312 calls. Maximum 3772 model forwards, one model load. A
central forward wrapper records actual counts by category and per row. This
counter is source-backed, not an external profiler. Validate every prompt plus
candidate/generated suffix against the unchanged 256-token cap. Preserve
parameter/buffer digests before and after the whole batch.

## Evaluation and identification limits

Use the old literal Boolean truth semantics and full-census planted/opposite/
abstaining controls, plus exact symbolic32/32, copy/constant16/32 and best
instruction-only24/32 rulers. Twenty non-model fixtures must attack census,
schema, truth, score aggregation/reference disagreement, mock API defaults,
native rendering, parser behavior, copy controls and positive/negative metrics
before loading the model. Fixtures do not prove real logits.

Report every 32-row complete-fact cell (2 formats x 2 wordings x 3 encodings x
2 aggregations), its eight operation/order strata, 16 complement and 16 order
checks, both-unknown mapping32, and all four greedy cells including coverage.
Report copy controls separately. Report all paired changes between sum/mean,
encodings, formats and wordings and all greedy-versus-forced disagreements.
No best-cell selection, significance test, confidence interval or promotion.

Additionally read, authenticate and descriptively compare BOTH saved historical
results. In this new diagnostic artifact only, compute length means from their
saved sums/token counts and report corresponding totals/changes. No old file or
verdict is rewritten, and no old experiment is relaunched. The new original
context cells deliberately remeasure the screened task to audit the scoring
path; report raw legacy-score differences from saved rows with tolerance 1e-4.
This does not erase the old failures or become an independent replication.

Interpretation is bounded: sum/mean differences isolate aggregation effects;
case/boundary, native wrapper and rule-prefix comparisons isolate their declared
bundles, not individual hidden mechanisms. Correct greedy answers where forced
choices fail would implicate extraction for those contexts. Accurate copying
with failed composition narrows the failure to a more demanding interface/task,
not intrinsic model incapacity. Failure across this finite matrix does not prove
no prompt/model could work. Multiple contributors or an unresolved cause are
valid outcomes; do not force a unique root cause. All cells are post-failure
development diagnostics on an exhaustively screened task, not semantic holdout.

## One execution, independent closeout, no automatic fix

One new engineering registration and top-level command: 20 non-model fixtures,
source/runtime authentication, one bounded worker, complete result validation,
one exclusive diagnostic_result.json. Worker emits header, each completed row
and final frozen/count record as NDJSON so partial raw rows survive a failure.
Only a complete valid corpus earns diagnostic_complete; performance or scorer
disagreement is reported, not hidden by a success label. Operational failure
stays separate and preserves the raw partial stream. There is zero automatic
retry, source correction or follow-on experiment in this diagnostic scope.

Outer 900 seconds, checker 870 seconds, unchanged accepted process supervision:
sampled checker/owned-group RSS 6 GiB, disk floor20 GiB, stream cap16 MiB, owned
cleanup and two empty group censuses. These are cooperative sampled limits, not
an OS sandbox. One independent SOFTWARE/results review, then a distinct terminal
Decision and exact closed custody placement at engineering scope. No full CI,
Lean, extra tokenizer/model probes, model switch or source promotion by metrics.
Even a perfect diagnostic cell grants no readiness, learning-study launch,
hypothesis-state/registry/rung/scientific credit, transformer/oscillator advantage,
physical-device, real-time/infinite-learning, intelligence or consciousness claim.
