# RR03-B4: frozen language / changing-memory development pilot

Prospective design, 2026-09-15. User authorizes safe cache cleanup, the existing
B3 formal run, and a goal through the transformer experiment and results.
Source base: 85b959e7e8a84191c10f60eeb85a3d7810f53ecc. B3 is still running:
this contract grants it no proof credit. Architecture unassigned, LMHYP-0043,
instrument/test at maximum rung 0. This is development evidence, not RR03-C
science, a model search, or a restart/rescore of earlier SH/RR01/RR02 work.

## Question and selection budget

Can the provisioned frozen Qwen interpreter translate compositional dispatch
language into a closed semantic interface, allowing the accepted sampled bank
and five memory controls to acquire, revise and recall arbitrary facts across
process restarts, and execute delivery missions? Report language accuracy,
memory accuracy and actual delivery separately. An exact-storage win, a tie,
parser failure, interference failure or infeasible resource limit is a result.

One fixed configuration per arm; zero performance-based selection for EVERY
arm, parser and model. No parameter sweep, prompt repair, alternate model,
seed replacement, score-conditioned retries, favorable subset, or implicit
second pilot. The engineering constants below are not asserted optimal.
Any later tuning needs a new prospective, symmetric development design.

## Fixed development census (not sealed evaluation)

Four lineages, `dev_a0`, `dev_a1`, `dev_b0`, `dev_b1`, two assignment-twin pairs.
Pair A names: mira, ivo, kit, map, token. Pair B: neri, oren, parcel, chart,
badge. The first two are people; the last item is never observed. Rooms are
atrium, bay, court, dock. Public directed edges are both directions of each
atrium-bay, bay-dock, atrium-court, court-dock connection. Public vocabulary
and graph are charged in every checkpoint; edge openness is learned.

Each lineage has exactly 22 observations, eight questions and one mission.
Observations 1-4 declare rooms unrestricted in sorted room order; 5-12 declare
all eight edges open in sorted edge order. Observations 13-16 locate first
person, second person, first item, second item, respectively. In twin 0 both
people initially occupy bay, in twin 1 both occupy dock. First item starts in
atrium, second item in court. The unknown third item has no location event.
Two acquisition queries at time 16 ask current first-person and first-item
locations. Observation 17 revises the first person to dock (twin 0) or bay
(twin 1). Observation 18 places the first item where the second person was
two ticks earlier, via an own-memory reference rather than a literal answer.
Two queries at time 18 test targeted revision and the copied reference.
Observation 19 closes bay-to-atrium. Observation 20 moves the second person
to court. Observation 21 repeats the second item's unchanged court location.
Observation 22 marks court restricted. Four final questions at time 22 test
protected second-item retention, historical first-person location at time 16,
the unchanged copied first-item location after its referent moved, and unknown
third-item abstention. Then deliver the first item to the first person from
atrium, with a fixed 12-slot ceiling. The remaining bay route is feasible;
every unexecuted tail remains in the denominator.

Exactly 124 model inputs: 4*(22+8+1). No extra model calibration calls. Gold
world events are constructed separately from text rendering and stay evaluator
side. Lineage identity, cohort, arm, gold answer, expected AST, future events,
transcripts and parameter-selection information never enter language inputs.
Twin final query text is identical despite differing required answers. The
source-frozen renderer assigns surface forms deterministically by pair/event;
pair B includes compositional paraphrases distinct from prompt demonstrations.
All are development inputs. RR03-C evaluation seeds/templates remain unopened.

## Frozen language boundary

Use only the already provisioned Qwen/Qwen3-4B-Instruct-2507 revision
cdbee75f17c01a7cc42f958dc650907174af0554 and its accepted ten-file/runtime locks.
No provisioning, download, installation, quantization, training or weight
update. CPU float32, eager attention, four Torch threads, inference mode,
eval/requires_grad false, deterministic algorithms, use_cache false. Authenticate
parameters before/after the run and retain both digests. One long-lived model
process holds only frozen parameters; every input starts a fresh chat context,
with no earlier messages or KV cache. This is cooperative isolation, not a
hostile process sandbox or a proof of no covert state.

Inputs contain only current text, integer current time, and the public schema.
The source-frozen system prompt describes a compact closed JSON expression
language; a deterministic compiler converts it to the accepted B2 typed AST.
Generation is unconstrained greedy argmax, maximum 96 new tokens and 2048 total
tokens, stopping only on the pinned EOS token. No forced-answer scoring,
candidate enumeration, constrained-decoding oracle, JSON repair, extraction
from prose, or retry. Require the complete generated answer to parse as exactly
one allowed JSON value and have the correct semantic types; permit explicit
null abstention. Exceeding token limits or malformed output fails that item.
Prompt, examples, compact grammar, compiler and tokenizer settings must all be
committed and source-qualified before the sole pilot launch.

The lexical comparator is a declared compositional grammar, with case and
punctuation normalization, movement/location synonyms, correction prefixes,
current/historical references, negated predicates and delivery requests. It
must not use gold, event IDs or a template-index lookup. Freeze its complete
source before the run. Compare full semantic ASTs; do not claim transformer
necessity because of case/punctuation traps. Oracle AST is a privileged
diagnostic only. No claim against all possible symbolic interpreters.

The transformer parses each unique census input once; the same parsed output
is delivered to all memory arms. Charge these 124 shared inferences once,
report amortization explicitly, and do not pretend they are separate calls
per arm. Parser outputs do not contain answers to historical/current recall:
their references resolve through each arm's own memory.

## Memories, controls and restarts

Use the exact accepted B2 Client and Memory implementation without modifying
their math, PRG, controller, codec or restart boundary. Six main arms: bank,
kv, retrieval, attention, recurrent, empty. Fixed checkpoint budget 16384 bytes
each, including public schema, config, indices, timestamps, knownness and
values. Bank: dimension 128, support 4, history_slots 8. Recurrent: dimension
128, history_slots 8. Record and empty arms have no extra configuration.
Use their actual serialized size, not padded fake work. Report theoretical
budget and measured persistent/transient costs separately.

Main comparison uses the shared transformer output. Run the grammar and oracle
semantic diagnostic with KV. Additional bank controls are no-writes,
reset-before-every-scored-recall, and assignment-twin mismatched history. Empty
memory is also the cleared-context/context-only control: the interpreter sees
no prior observations, so this is not a full-transcript competitor. Observation
21 is an unchanged-event retention control, not a thermal idle-time experiment.
All controls receive the same declared observation opportunities and retain
their actual charges. Mismatched history uses the paired twin's trained bank
checkpoint, never evaluator facts, and is marked a causal diagnostic.

Every memory command uses an actual fresh B2 subprocess and only its canonical
checkpoint crosses calls. Auditor logs/tapes stay outside that checkpoint and
never return to the learner. Preserve nonce/cost audits; these do not prove
independent innovation laws. Own-reference errors propagate without gold
correction. Invalid language fails that observation/query/mission, not the
whole denominator. Gold world evolution is independent of parser success.

Use actual B1 action transitions and B2 mission logic for the final mission,
with only sensed pose/carried-item feedback. Parsed wrong goals are not rescued
with gold goal arguments. Bind expected invocation identities outside the
self-supplied mission log. A malformed goal or worker failure can have zero
executed steps and still occupies its fixed mission denominator.

## Evidence, limits and completion

Freeze expected row identities before execution. Preserve input text, generated
tokens/text, parsed AST or rejection, inference counts/time, checkpoint digests
and bytes, worker PID/restart audits, every answer, and actual action traces.
No duplicate/missing/extra scored identities may pass completed-corpus custody.
Wrong answers and abstentions are scored, not treated as infrastructure errors.
Infrastructure/resource failures stop the pilot, preserve the prefix, and
mark unexecuted expected items missing/failed; they never become a full PASS.

Report all arm/cohort counts, answerable accuracy and coverage, unknown
abstention, stale/collateral errors, historical recall, complete mission success,
and costs. Tiny paired development lineages do not justify scientific
confidence intervals or an oscillator advantage claim. All controls and
negative findings remain visible. Read-only same-input replay may verify
accounting and action traces but may not rerun inference/sampling.

One source-only engineering qualification first: validate planted valid and
malformed compact outputs, compiler separation, exact census/twins and gold
world feasibility, resource/identity checks, complete failure denominators and
strict prompt/parameter manifests. No model, sampler, pilot corpus execution,
Lean, cache restore or network in these source tests. Independent SOFTWARE
review and distinct Decision may accept the exact source; then separately
register the development pilot with closed source/prompt/input fingerprints.

Pilot limits: 14400 seconds shared wall time (14500 outer), 32 GiB cooperative
total RSS, 20 GiB free disk, 16 MiB per diagnostic stream, 512 MiB total result
files, one model process, serial memory workers and the inherited 60-second
memory-call ceiling. Preserve validated quiescence on success and failure.
Do not silently shrink census, drop an arm, loosen thresholds or add retries.
One explicitly adjudicated engineering correction/recheck may repair an
instrument defect, not rescore the same failed pilot as a new success.

B3's complete formal result and its independent Decision remain required before
pilot registration. B4 acceptance requires actual execution, independent result
inspection and a distinct Decision; source tests alone do not satisfy the goal.
No Foundation/registry, hypothesis-state, architecture, rung or scientific
credit change. Preserve all predecessor failures, ties, premises and limits.
