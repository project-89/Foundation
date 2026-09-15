# RR-03: language-grounded continual memory under interference

Prospective design and first engineering qualification, 2026-09-14. User:
"Okay. Lets design that experiment and get to work." Source base is canonical
main `0aaad15819cd1704b09fe2ae91663e43511dc56c`. Architecture explicitly
unassigned; LMHYP-0043 instrument link, maximum rung 0. RR-03 is a new question,
not a retry, amendment or rescore of RR02 V1/V2. Original SH and Phase labels
remain unchanged. This file is committed before implementation or tests.

## 1. Question and inherited boundary

Can a frozen language interpreter coupled to bounded external sampled memory
retain and revise arbitrary knowledge across cleared contexts, then use it for
decisions under competing associations and delayed recall? Three distinct
contrasts are required: language interpretation, persistent external adaptation,
and comparative memory performance. A positive first or second contrast does
not imply an oscillator advantage.

Accepted predecessor: Work `lmw2-ad9a035f53f97c83b753572c9415fb3f`, Spec
`a6e821dff26085b7144452b447dd49e0ce2fa27cc8acf3fecdef1fb7bf25c36a`, Decision
`1673c750195f10aa222b7ef0e13a1325b04f87b41ce061465f53efbaad97fdf5`.
Its two-relation learner passed acquisition, revision, restart and four-step
paths, but tied lookup, recurrent, attention and symbolic controls. Preserve
all ties, costs, earlier negative/failed runs and conditional sampling limits.
No claim here that the accepted learner already handles overlapping memories.

Discovery: inspected LMHYP-0043, accepted RR02 V2 review/Decision, current
substrate_hybrid modules, SH intake series, IL03_COMPETENCE_CONTRACT and the
dated all-ref audit. Existing SH05 and noise/capacity intakes remain related
sources, not superseded experiments. No RR03 entry was found in the current
67-entry unified intake. This is not a new dangling-object absence audit.

## 2. Task: changing-world dispatch

A deterministic evaluator owns a fictional world of people, portable items,
rooms, directed passages and restrictions. An observation stream describes
assignments, moves, closures, corrections and unchanged distractors. Questions
ask for current or time-qualified facts; missions require moving to an item and
delivering it to a named person using valid passages. Actual actions advance
the world; hypothetical/oracle paths do not stand in for reached paths.

Example only, not a holdout item: "Mira left the kit in the room Ivo occupied
yesterday." Later: "Correction: the kit is in the workshop. The east passage
is closed." Query after intervening sessions: "Bring the kit to Mira without
entering a restricted room." Reference time is observation time, not query time.
Corrections are new effective-time events and do not rewrite historical truth.
Negated facts and unknown facts are different. Ambiguous language must permit
abstention; ambiguity is not silently resolved using evaluator state.

The event simulator generates gold state first; a separate renderer describes
it. A stateless frozen transformer converts observation/query text into a
closed typed expression (literal, relation reference, negation, effective time,
or goal). Expressions may request reads from the arm's own memory. The common
executor resolves those references from that memory, not evaluator facts, then
applies writes/actions. Thus mistaken interpretation or retrieval can propagate.
No oracle correction is supplied to rescue an arm. The exact value/knownness/
time codec, lexical dictionaries and resolver limits must be qualified before
the end-to-end run. The common executor's symbolic reasoning is disclosed; this
does not claim the transformer is necessary for graph search or Boolean logic.

Main workers receive only current text, public schemas/dictionaries, bounded
current-session context and their own retrieved state. Gold facts, future
events, arm labels, seeds, correctness, query cohorts and evaluator paths are
not worker inputs. Unknown-answer tests distinguish justified abstention from
abstention on an answerable item. Text parsing is strict; invalid outputs fail
the scored item without repair or hidden retries.

## 3. Causal design and fair controls

Freeze model parameters before assigning arbitrary fictional facts. Pair worlds
with identical final queries and different earlier assignments/revisions. Clear
conversation history and KV caches between sessions, including real process
restarts. Only the declared checkpoint crosses a restart. Auditor logs are not
worker memory and must be inaccessible to readers and the language adapter.

Language contrast: same memory interface with frozen transformer versus a
credible declared grammar/lexical interpreter, evaluated on held-out surface
forms and compositions. Development templates, vocabulary and seeds are
disjoint from sealed evaluation ones. Zero heldout tuning. An oracle semantic
interpreter is diagnostic only; its success is a feasibility check, not a main
arm. Necessary means measured against these alternatives, not every possible
symbolic program.

Memory arms share the same frozen language front end, observation opportunities,
semantic interface and query limits: sampled overlapping bank; update-aware
key-value store; temporal lexical/vector retrieval; bounded recurrent memory;
associative attention. They may retain raw text if their declared budget pays
for it. Do not force exact-key storage through an unnecessarily lossy cue map.
All arm checkpoints, timestamps, indices, embeddings, codebooks, learned heads,
retained prompts and side caches count. Report actual persistent/transient
bytes, writes, samples, inference tokens/calls, wall time and peak RSS. Do not
pad cheap controls with fake substrate work. Where identical resources cannot
be matched, report accuracy/cost curves, not one favored operating point.

Additional causal controls: no writes, reset-before-recall, mismatched history,
unchanged-world twins and context-only. Oracle history/semantic/facts arms are
explicitly privileged feasibility diagnostics. Every main control must be
implemented and tested at verdict scale before launch. A storage/control win
is a legitimate outcome, never a reason to drop that control.

## 4. Capacity and prospective evaluation

The intended study varies load, delay and overlap independently. Initial design
grid: 16/64/256 retained fact bindings; 0/64/256 intervening updates; sparse cue
support 1 (isolated diagnostic) versus 4 (overlap); coordinate banks 128/512.
Non-substrate arms get the resulting exact checkpoint-byte budgets. Report the
actual cue collision/overlap distribution. Do not hand-pick easy placements or
provide a free orthogonal slot for each learned fact. Time-lag cases include
unchanged observations and interfering writes separately; idle time alone is
not a physical thermal-retention experiment.

This is a design grid, NOT a scientific preregistration. Before any model pilot,
freeze a disjoint development census, prompt, model/runtime, grammar baseline,
all arm parameter candidate sets, equal selection budgets, tie rules, resource
ceilings and stop conditions. Begin with the already provisioned frozen Qwen
model; no automatic model search, download or dependency installation. Use
the pilot to establish task/parser feasibility and measured run cost. All pilot
results remain development evidence; the pilot cannot consume evaluation seeds.

Before science, freeze the final complete grid, independent world-lineage count,
sample/power rationale, exact query cohorts, prompts/decoding, task generator,
arm configurations, dataset hashes and numerical gates in a new immutable
scientific Work. Commit before sealed evaluation data is generated/opened.
Any infeasible budget produces a disclosed design revision before freezing,
not a shortened favorable science subset. Neither this plan nor engineering
PASS launches science or grants retry authority.

Primary reports, each by load/delay/overlap/budget and independently seeded
world lineage: current-fact accuracy, targeted revision, protected-unrevised
retention, historical queries, answerable coverage, unknown abstention and
complete mission success. Include stale-answer and collateral-forgetting
rates, pre/post contrasts and all reset/no-write/scramble effects. Cluster
uncertainty by world lineage, not correlated queries; predeclare multiplicity.
All stopped mission tails count as failures. Every expected identity must occur
exactly once; missing, extra and duplicate rows fail custody, not denominators.
Report every cell, including overload and zero/negative contrasts. Substrate
advantage requires a separate preregistered contrast against the strongest
competitor; passing the hybrid-function gate alone cannot establish it.

## 5. Concrete learner extension and mathematical obligations

The first implementation is a finite integer bank with signed sparse cues.
Each active coordinate reuses unchanged SH06 `guarded_train` with its local
coordinate and sign-oriented observation. A read uses exactly 8192 inherited
six-step endpoints, distributed round-robin across active cue coordinates, and
the unchanged strict 63/128-centered count rule. No sign-decoding fallback.
One-hot positive cues recover the accepted primitive read/write, not the whole
old hard-coded epoch controller. Overlap shares actual learned coordinates;
updates can impair prior readouts. No free protection, growth or hidden learner.

The new continuing update scheduler, multilingual/semantic codec and whole-bank
runtime-to-Lean refinement are OPEN. The initial bank exposes a low-level
single observation-write primitive only; it is not a production controller.
It cannot be substituted into RR02 or inherit its revision-permission theorem.
The next contract must distinguish first acquisition from mismatch-triggered
revision and freeze how an own abstention is handled without hidden truth.

Formal work must prove: coordinate bounds; exact one-hot primitive refinement;
zero-cue support locality; explicit overlapping-read displacement; conditional
read-margin preservation under cumulative perturbations; and a collision
obstruction showing why arbitrary retention is impossible at finite capacity.
The actual sampled mean, not a linear-score surrogate, needs the margin bridge.
Independent fresh endpoint laws/reachable truth margins remain premises unless
separately derived; deterministic tapes do not prove probability laws.

## 6. Serial delivery and first qualification boundary

RR03-A (now): this design/intake, typed evaluator-only world and action ruler,
low-level sampled bank, canonical bounded checkpoint, a byte-budgeted key-value
control, strict census/retention metrics and deterministic adversarial fixtures.
One source-only engineering qualification through the existing exact-donor
transaction; no new runner framework or control-plane edits. Compile no Lean,
import/load no model, generate no pilot/evaluation corpus. Tests may exercise
real inherited arithmetic on explicitly planted tapes; these are ruler fixtures,
not stochastic performance measurements. No per-fact success claims.

RR03-B: qualify the same bank's formal/refinement obligations, complete all
memory arms and common semantic interface, then one bounded development-only
language/resource pilot. This stage needs its own exact focused Work(s); no
automatic science or semantic-model replacement if it fails. Bundle source
review where scopes allow, rather than create receipt-only activation phases.

RR03-C: only after B, new frozen end-to-end scientific registration with fresh
contract/prereg/software review, distinct executor, fixed result-publication
adapter, independent result review and distinct terminal Decision. One attempt;
failures preserved. No old science restart or rescore.

Current engineering acceptance: deterministic planted positives and nulls;
actual one-hot agreement with inherited primitives; overlapping-write detector;
out-of-support preservation; bounds/saturation; malformed input/codec rejection;
capacity exhaustion and replacement; world version/unknown semantics; actual
action transitions; counterfeit census rejection and no favorable subsets.
One independent FATAL-capable software review and distinct creditless Decision
may accept and place exact A source. One explicitly adjudicated correction and
recheck maximum. A failed test remains evidence, not an automatic rerun.

Not claimed: unlimited capacity, learned semantics in the substrate, trained
transformer weights, oscillator-specific efficiency, a physical device,
real-time learning, general intelligence, consciousness or universe insight.

Design reference: LongMemEval's information extraction, multi-session reasoning,
knowledge updates, temporal reasoning and abstention motivate useful dimensions,
not a benchmark score claimed here: https://xiaowu0162.github.io/long-mem-eval/ .
