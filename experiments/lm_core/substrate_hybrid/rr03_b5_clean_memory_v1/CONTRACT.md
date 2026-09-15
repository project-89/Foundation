# RR03-B5: clean-input bank diagnosis and separate prompt repair

Prospective, 2026-09-15. User: "Ok so that", following the recommendation to
isolate sampled-bank failures with correct semantic inputs, inspect margins,
interference and saturation, and repair query formatting separately. Base:
`be44e6b1efd29d268b96535ffd61026fe13df6e8`. Architecture unassigned,
LMHYP-0043 instrument, maximum rung 0. This is new development work, not a
rerun, repair, rescore or successor attempt of the completed B4 pilot.

Discovery consulted the RR03 PLAN, existing B1/B2/B3 source, B4 source and
completed Decision, current intake and dated all-ref audit. The current
checkout has no B5 implementation; this is not a new all-ref absence claim.
Preserve every prior adverse result, especially bank 6/28 and 0/4 missions,
the matched/mismatched tie, and parser-censored protected retention. Nothing
here establishes transformer necessity, scientific or infinite-learning credit.

## A. Diagnostic instrument and one future clean-input run

Use accepted B2 Memory, B1 controller, RR03 bank and SH06 arithmetic unchanged.
One dimension (128), support (4), history (8), byte ceiling (16384), controller
round policy, sampler count (8192) and thresholds, inherited from B4. No sweep,
selection, new learning rule, threshold adjustment or coordinate placement.
Three arms: bank, exact KV, and fully paid learning-disabled bank. KV may win.
Two new, complementary deterministic development assignments, not replicates
or random world samples. Use B4's public schema shape: four rooms, two people,
three items, eight directed edges, 17 keys / three value bits / 75 bank atoms.
Rename people to alix/boris and items to box/chart/seal. All literal observations
are supplied correctly. No natural-language input, model, inferred reference,
mission or evaluator feedback reaches the learner.

Each lineage: ticks 1..4 mark sorted rooms unrestricted; 5..12 mark sorted
edges open; 13 alix at atrium (lineage 0) or dock (1); 14 boris at bay (0)
or court (1); 15 box at atrium (0) or dock (1); 16 chart at court (0) or bay
(1); 17 seal at bay (0) or court (1). Tick 18 revises alix to dock (0) or
atrium (1); 19 closes bay->atrium; 20 moves boris to dock (0) or atrium (1);
21 repeats chart's original fact; 22 marks court restricted.

At ticks 17, 18 and 22, query all five entities currently and alix at tick 13:
18 fixed queries per lineage/arm, 108 total; all answerable in the gold event
history. Tick-13 history may be evicted from an eight-slot arm: report absence,
do not label it a read-margin error. All arms process all 22 observations:
132 total. Every query and observation serializes/restores canonical state in
the same process. This is NOT fresh-process restart or full hybrid validation.

Instrument wrappers delegate each call exactly once to unchanged C.read and
C.observe. Audit outputs are never learner inputs. Log sampled positives,
strict decisions, per-bit pre/post coordinate state, own-read mode and rounds,
actual proposal/admission/saturation/change/sample/tape costs; record full
checkpoint digests and actual bytes. Use accepted Tapes and retain each
operation's nonce/counter/digest for replay custody, without changing the PRG
or claiming independence. Observer code computes exact rational expected
positive fractions from `63/64 * (1-cutoff/65536)`, averages active coordinates,
and reports true/false boundary margins, signed mean drift and the B3
absolute-cutoff displacement bound. These are conditional ideal-law means,
not measured probabilities or proof that the runtime satisfies the law.

Track currently known truth bits against gold observations, including ring-slot
targets for index inspection. Decompose query failures into unavailable history,
sampled abstention/wrong/invalid code, and ideal-mean truth-margin failure versus
sample deviation despite positive mean margin. Do not replace actual answers
with mean/sign decoding. Report all rows and all parameter/cue overlaps; no
favorable subset, confidence interval, causal claim from correlation, or claim
that saturation/interference alone explains every failure. Per-bit intermediate
traces allow acquisition undertraining, later interference and failed revisions
to remain distinct hypotheses. Empty/no-write failures validate state dependence
only; no matched-history-specific advantage is claimed without that control.

Exactly one registered toy run AFTER source qualification and independent
acceptance; 900 seconds outer, 20 GiB free disk, 16 MiB native output, 64 MiB
artifact limit, no network/model/provisioning/compiler/deletion. Stop on any
exception; preserve partial rows and missing fixed denominators. Exclusive
output directory, no retry or reduced census. Source-only tests use planted
states and fake delegated calls, never random samples or training.

## B. Query-format repair, separately measured

Add a versioned prompt module that keeps B4's strict parser and expression
compiler unchanged. Explicitly distinguish nested `get` from flat `put` and
give current/historical location examples with illustrative names only.
No permissive parser, text extraction, gold-assisted repair, retries or
post-hoc reinterpretation of B4 answers. One prompt candidate chosen by the
observed syntax defect, not performance search. Preserve old prompt and source.

Freeze 24 new development query inputs before any model call: four surface
forms, three entities, current versus absolute tick 7. Check fixtures and
strict malformed-output rejection with source tests. The fixture gold is not
part of the model context. Source acceptance does NOT show improved generation.
An actual prompt comparison needs its own later registered command and fixed
model/call budget; this contract does not launch it or count old failures as
new successes. No held-out RR03-C data is opened.

## Qualification and disposition

One bundled engineering source-only command; one independent FATAL-capable
software review and distinct creditless Decision. Default one correction and
one recheck, not unlimited retries. Source preparation may be transported to
main explicitly as UNQUALIFIED to permit native registration; not acceptance.
Source qualification budget 300 seconds, 20 GiB free disk, 16 MiB output.
No Foundation, registry, authority-kernel, hypothesis-state or architecture
changes. A separate accepted toy manifest must bind exact qualified source.
