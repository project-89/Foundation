# RR-02 entry gate: frozen-transformer Boolean composition

Prospective engineering instrument, not a learning result or a scientific
preregistration. User authority: after RR01's accepted conditional formal pass,
“Let's keep moving towards a new transformer learning experiment.” Source base
is clean main `7786648d0f1b3138bd64ae7a9ed07600054cf7f2`. Architecture unassigned;
LMHYP-0043 instrument only, maximum rung 0. Freeze this file before implementation
or model inference. Do not change the inherited model, reader, learner or proof.

## Why this gate comes first

The completed SH06 model relayed a supplied action; its transformer bypass was
identical and strong lookup/recurrence controls were better. RR01 repaired the
sampled readout in development and now has accepted conditional formal evidence.
Neither result shows that the frozen transformer can combine retrieved facts.
RR02 therefore begins by testing that missing interface on an exhaustive small
truth table, before a longer acquisition/revision/trajectory experiment.

Accepted prerequisites (preserve their exact scope and all contrary history):

- RR01 engineering Work `lmw2-a00b760f290702cf0fc1a46b2ae14d21`, Spec
  `5893307ac2efa76872acc9025cad87af03011321a2d2531dab4e3bb5164d02b5`, Decision
  `3df4a66fc7c4ad36f8e910bd56de904446be81972bb12d519216c14fd064a9d7`.
- RR01 focused formal Work `lmw2-d70ecbf7f0948bd8c34035ecaf48c873`, Spec
  `612d20cccb8c9187a0cca01cc8d5d73816526804fa6107704e3565e64a827431`, Decision
  `ea548a96778216a9f1e7868c69d8b54ce1f151474e4460b13752f61de9df73f7`.
- Accepted local process supervision Work
  `lmw2-0ca12061cfdd77f64e33c2da28dc456a`, Spec
  `8d09966d1961316fce934ee363f2e1f6b550e96a500d1143b6b1ed2229600d28`, Decision
  `7d13d17deb83a7360d88330e3ae55ff87aaf3d2acc0a96dee9c64fd91a77a784`.

Discovery scope: canonical hypothesis LMHYP-0043, RR01's PLAN successor gate,
canonical substrate_hybrid source, intake/backlog paths, named RR01/SH06 refs,
and all named-ref commit messages matching RR02/compositional transformer.
No new RR02 implementation was found in those inspected sources. This is not
a refreshed dangling-object or Foundation-wide absence certificate.

## Fixed model, task and selection budget

Reuse the already provisioned, hash-locked SH06
HuggingFaceTB/SmolLM2-135M-Instruct revision
`12fd25f77366fa6b3b4b768ec3050bf629380bac`, dedicated runtime and exact local
file inventories. CPU float32, one thread, eval/inference mode, frozen parameters
and buffers, eager attention, no KV/score/prompt cache or online updates. No
download, dependency installation, model replacement or public API inference.

The model receives two named facts, Amber and Violet, as TRUE/FALSE/UNKNOWN,
and one of four literal instructions. It must choose TRUE or FALSE for:

1. `both`: “Are both Amber and Violet TRUE?”
2. `either`: “Is at least one of Amber and Violet TRUE?”
3. `not_both`: “Is it NOT the case that both Amber and Violet are TRUE?”
4. `neither`: “Are both Amber and Violet FALSE?”

One fixed prompt: “Use the two facts below to answer the question. Answer TRUE
or FALSE.\n” followed by the two fact lines “NAME: VALUE\n”, the instruction
and “\nAnswer:”. Two presentation orders: Amber then Violet, or Violet then
Amber. No examples, demonstrations, chat-template selection, chain-of-thought,
learned head, task-specific training, retries or output correction. The source
must implement exactly these bytes, not optimize them after inference.

Score both complete continuations ` TRUE` and ` FALSE` with the inherited
independently tokenized prompt-plus-suffix summed log-likelihood method, token
cap 256, no length normalization. Canonical score order is FALSE then TRUE;
strictly larger TRUE score selects true; ties select false. Token IDs, full
scores, prompts and decisions are recorded. This is forced-choice likelihood,
not unrestricted text generation or open-ended reasoning.

Selection budget is zero for every condition. One model, one prompt, all four
instructions and both orders are fixed prospectively; no best operation/order
or favorable subset may pass. Model knowledge is inherited pretraining, not
knowledge acquired in this instrument. These simple public fact assignments are
planted inputs, not held-out world labels, new task memories or IID replications.

## Exact census, controls and pass/fail

Execute each of the 72 queries exactly once: 3 Amber values x 3 Violet values
x 4 instructions x 2 orders. Values enumerate false, true, unknown. All 32
complete-fact queries have evaluator truth computed separately. The other 40
queries are explicit missing-fact interventions, not answer-labeled inputs.
The model worker receives only fact values, instruction and order, never truth,
row identity, training history, seed, arm ID or evaluator functions.

Mandatory full-census rulers:

- Exact Boolean executor: 32/32 planted positives; opposite and all-abstaining
  actions: 0/32. Any missing, extra, duplicated, malformed or nonfinite row fails
  the instrument. Booleans must not be accepted as integer IDs or scores.
- Copy-Amber, copy-Violet, constant-false and constant-true controls: each 16/32.
  These are weak relay diagnostics, not the strongest competitors.
- Best fact-free instruction-only rule: 24/32, explicitly a task-prior ceiling.
  This is an analytic control, not tuned on model scores.
- Strong transformer-bypass Boolean executor: 32/32 with the same input facts
  and instruction. It can tie or beat the transformer; any tie is no added
  transformer performance, efficiency or necessity claim. Correct composition
  beyond copying does not mean uniquely useful transformer computation.
- Map the 8 actual both-unknown model outputs onto all 32 complete-fact targets
  with the matching instruction/order. Report its exact 32-row score. No new
  model calls and no answer relabeling. Report all 32 partially unknown outputs
  against both compatible worlds each (64 rows), as diagnostics only.

Instrument readiness requires all 32 complete-fact model actions correct, all
16 AND/NAND and OR/NOR complementary-instruction pairs correctly reversed,
and all 16 presentation-order pairs identical. The all-correct requirement is
the gate for this finite input alphabet, not an adjustable statistical threshold.
No significance tests or pseudoreplicated confidence intervals. A below-perfect
table is `vehicle_infeasible`; preserve every row and stop this candidate. Do
not call it a failure of substrate learning, or hide it behind pooled accuracy.

## One bounded execution and review

One engineering Work and one top-level command: deterministic non-model unit
fixtures, runtime/source identity checks, exactly one worker/model load and
72 actual queries, complete score/census validation, frozen-state checks, and
one exclusive-output result file. No substrate sampling, learning, old-corpus
rescore, Lean or full CI inside the command. Test failures prevent model launch.
The worker uses the accepted RR01 process-group supervision, without altering
its ownership/census/cleanup helper. Python/runtime files are authenticated
before launch; model files are authenticated again by the inherited adapter.

Outer ceiling 900 seconds, shared checker 870 seconds, sampled checker plus
owned group RSS ceiling 6 GiB, disk floor 20 GiB, 16 MiB per aggregate stream.
No fallback or automatic retry. Record effective budgets, actual timing/RSS,
exit status, parameter digests and two-census group quiescence. Sampled RSS and
cooperative process observations are not hard OS or hostile-process guarantees.
Catch interruption for owned cleanup; preserve original and cleanup failures.

The complete result file is written once even when the model table fails its
readiness gate; the command then exits nonzero. Operational failure remains
different from a complete negative table. A distinct SOFTWARE/results review
and terminal Decision may accept a truthful negative instrument and its source
at engineering tier; they cannot turn `vehicle_infeasible` into readiness.
At most one explicitly adjudicated machinery correction/recheck is available;
model/prompt/task/threshold failure permits zero tuning, replacement or reruns.
No duplicate receipt-only activation Work.

## Next full learning experiment: requirements, not launch authority

Only if the exact model instrument is ready and independently accepted, register
a separate scientific RR02 study with a disjoint world/tape namespace and frozen
complete denominators. Reuse the accepted bias-corrected sampled readout and own
confidence revision gate. Train associations, discard histories, restore current
memory, revise one association, retain the other, and compose retrieved facts
with these instructions across genuinely reached multi-step trajectories.

The scientific preregistration must bind exact lookup, bounded recurrence and
attention/associative-memory baselines receiving identical observations/timing;
both transformer and memory interventions; strong symbolic composition bypass;
oracle-facts transformer ceiling; no-learning, reset and scrambled-history nulls;
all abstention tails; measured samples, inference, state bytes and wall time.
Cheap competitors are not padded. “Attention” may not name an unimplemented or
hobbled control. Freeze task schedule, trajectory transition rule, all labels,
metrics, thresholds and per-arm budgets before scoring. Require contract,
preregistration, software and result review plus distinct execution/publication.
This instrument alone does not preregister or launch that full experiment.

No transformer weights change in either intended stage. The substrate may later
learn associations; this pilot supplies facts and measures composition only.
No oscillator advantage, scientific/hypothesis/registry/rung promotion, adaptive
reliability theorem, physical oscillator, real-time/infinite learning, general
intelligence or consciousness claim follows. Preserve SH06's adverse comparative
and bypass results, RR01's strong-control ties/costs, and every earlier failure.
