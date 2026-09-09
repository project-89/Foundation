# SH-05 same-learner continual memory — proposed formal contract

2026-09-09. Corrected pre-authoring contract; execution requires the independent
recheck PASS and a separate recorded begin. Explicit user authorization:
complete SH-05 overnight, using an active goal. Architecture unassigned.
Base main f4e438ebc43559c512b3bdf192ec1d302c982838; preserve its SH01–SH04
owners and the documentary descendant d27193bfdbc23cd0d03d304799226e8f7aafa526.
This is formal authoring, not native scientific-stage acceptance. The immutable
SH SERIES, SH05 proposal and IL03 competence contract remain authoritative
scope inputs; no missing predecessor Decision is invented.

## Mechanism and allowed refinement

Retain SH01's two three-site oscillator cells, integer K coordinates, reciprocal
nonnegative mass-one coupling, raw independent six-step sampler, teacher clamp,
and exact 16384-trial two-branch `train` proposal. New admission is explicit:
compute that proposal, commit it iff its selected coordinate has absolute value
at most 32768, otherwise leave K unchanged and report saturation. This guard
uses only current K and its actual local proposal, never truth or a score.
SH05 explicitly uses SH02's observed-successor-outcome learning mode, which
supplies richer information than SH04b's terminal conjunctive reward bit.
This does NOT extend SH04's reward-only mode to continual learning. The update
and readout are inherited; admission and sensing are the named refinements.
It is a checked commit wrapper, NOT an unchanged repeated-write theorem about
unguarded SH01. Accepted updates are literally SH01 updates; rejected proposals
still consume their complete compute budget. Prove Initial invariance on every
path, and the old coupling refinement at every committed state. Do not clip,
rescale, replay until good, reset K, or change the batch size after an outcome.

Proposed owners, in import order:
`RepeatedAssociationAdmission`, `NoisyOscillatorCueReadout`,
`ContinualAssociationLineage`, `ContinualAssociationControls` under
`Foundation/Rung0_Substrate/`. All old owners and the umbrella stay immutable
during authoring. Only the later separately reviewed integration changes the
registry/umbrella/projections.

## Physical cue and independent evaluator

The input port carries a unit oscillator with phase -pi/6 for association A
and +pi/6 for B, plus additive phase error e with |e| <= 1/16 radians. Their
unperturbed two-dimensional unit-vector overlap is exactly 1/2, not zero.
Read its sine component: below -1/4 selects cell 0; above +1/4 selects cell 1;
otherwise return an explicit abstention. Prove sine displacement <= |e|,
selection margin at least 3/16, and correct physical address selection under
the declared noise. Readout receives the actual oscillator and an independent
Boolean sign probe plus fresh raw sampler words, NOT the latent association,
private truth, revision index, or desired write location. Compose the selected
cell with the existing actual `readSuccessor`/bounded action route. Charge
the input oscillator and sensing/controller boundary separately from the six
memory oscillators; no autonomous analog address learning is asserted.

Loss is literal fresh sampler expected 0/1 answer error, averaged over two
independent equiprobable sign probes; abstention/invalid action costs 1. The
evaluator alone holds the two target bits. All four initial target maps are
included. Training exposes only a physical cue and an observed outcome through
the existing SH02 teacher-clamp route. Frozen training sign is false. Finite
evaluation cohorts: changed A at phase errors +/-1/64; unchanged B at +/-1/64;
held-out A and B at +/-1/32. These sets are pairwise disjoint, and none of their
exact physical cues appears in training (error zero). The held-out cohort is
noise/readout transfer of already observed relations, NOT novel-task evidence.
Queries fork the latest durable state, freeze writes, reset sampler phases and
latches, and never rejoin training. No evaluation bit drives learning.

## One lineage and frozen numerical targets

Start K=0. Boundaries are: naive; one A acquisition; a second A reinforcement
on the same nonfresh cell; restart; one B acquisition; mismatch observation;
each of eight possible revision commits; final held-out evaluation. Restart
serializes only the two bounded integer coordinates into a fixed 34-bit code,
decodes the current code, and resets all phase/pending/eligibility state. Prove
encode/decode round trip and exact K retention, not old-checkpoint restoration.
No claim of an actual process kill or storage device reliability is made.

For each A/B acquisition derive absolute balanced fresh risk <= 1/2-1/2048
and improvement >=1/2048 versus its immediately preceding untrained state.
Reinforcement must be an actual nonempty additional write on the successful
event, preserving A's criterion. B leaves every A query distribution exactly
unchanged. Restart leaves both query distributions unchanged.

Proposed analytic obligations, derived rather than assumed: on SH01 GoodTraining
at any Initial coordinate, signed proposal displacement lies in [3070,11266]
integer ticks. Derive the stronger 3/4 lower derivative bound for tanh on
[-1/2,1/2], hence ideal contrast magnitude at least 3/8, and the upper bound
1/2. Use the existing 3/16+1/8192 estimator error. Thus two good A updates
remain within 22532; acquisition/reinforcement are admitted, not saturated.

The environment complements A's relation at the declared revision boundary,
without a changed flag. A fresh ordinary physical prediction is latched before
the lawful observed outcome arrives. Equality means no revision. Mismatch
opens one bounded eight-proposal permission carrying only that observed
outcome and physically decoded address; it is consumed after eight proposals
or restart. Fixed allowed durable support is cell 0, chosen before either
private target bit; B's coordinate is never permitted. No mismatch means no
revision; rejected/absent writes are not acquisition successes. The successful
detection event is that this actual prediction matched A's old relation; the
unchanged-world twin then receives the old outcome and makes zero revisions.
Outside that event an unchanged world can produce a stochastic false mismatch;
report it as such, never assert unconditional perfect detection.

On eight good revision proposals derive final signed NEW-target coordinate
>=2028: each admissible step advances >=3070; rejection can occur only once
the new-target coordinate exceeds 21502. Prove the bound with the actual
guarded recurrence, not a supplied endpoint. Derive final balanced changed
risk <=1/2-1/2048 and improvement >=1/2048 from pre-revision risk, nonempty
actual causal delta inside the fixed support, and exact retention of B at
EVERY later boundary. A is no longer an unrevised protected task after change.

Fresh training words are independent between all eleven potential batches,
but their input K is history-dependent. Prove the actual recursive product-law
bridge and conditional good-event bounds; multiplying fixed-state marginals
is insufficient. Target probability >=29/32 for the first three good batches;
conditional probability >=3/4 for all eight revision batches after any
admitted history. Balanced detection probability >=1/2 on the earlier good
event. Target joint successful acquisition/retention/detection/revision
probability >=87/256. This is explicitly a finite modest confidence bound,
not 87/256 accuracy, high-reliability learning, or unconditional expected
improvement. A missed detection and bad draws remain scored failures. Every
finite-prefix physical safety theorem holds without conditioning on success.

## Capacity, interference, controls, and a non-negotiable novelty boundary

Charge separately: six durable-memory oscillator sites; one physical cue port;
two independent bounded integer coordinates; 65537^2 possible durable states
inside 34 bits; two address classes; two protected coordinates before revision,
one during it; transient input/prediction/target/permission storage; per-proposal
196608 sampler steps and 3342336 random bits, and the full eleven-proposal
ceiling; fresh prediction 6 steps/102 bits plus existing bounded action cost;
integer update magnitude and total attempted/accepted displacement. A balanced
fresh query costs 103 random bits: 102 for the six innovations plus one for its
independent fair sign probe. The 102-bit figure alone describes only the sampler.
The guard
gives uniformly bounded state, not a bound on total computation over an
infinite stream. Locality gives zero cumulative cross-cell interference, but
same-address incompatible targets conflict. Prove an explicit third-cue
collision/opposite-target loss obstruction; saturation is a scored stall or
abstention, never free capacity. No new cells or geometric growth are added.

Controls share allowed observations, physical front end, fixed selection budget
zero, and maximum compute/storage allowances (unused proposal computation may
be discarded to match costs): no-write; declared-carrier reset; independently
shuffled COMPLETE consequence trace; unchanged-world twin; and matched lookup/
replay. Show chance balanced risk for zero/no-write/reset, and chance under
task-average complete consequence independence using the opposite-task risk
identity, not just zero mean parameter updates. Planted oracle answers certify
loss zero; opposite planted answers and abstention certify loss one.

The carrier-reset intervention sets BOTH K coordinates to zero and clears all
transients immediately before EACH isolated evaluation fork. No learning occurs
between that reset and the scored query; it does not assert that subsequent
training cannot relearn. The no-write arm discards every proposal throughout
the lineage. The full-shuffle arm draws ONE independent uniform two-bit
surrogate map sigma, independently of the true target map and all words. It
generates the entire permitted outcome trace from sigma: repeated A outcomes
sigma(0), B outcome sigma(1), and revision outcome !sigma(0), including the
outcome used to test mismatch. No earlier true outcome, success bit or target-
dependent schedule is retained. True-target averaging includes all four maps;
the shuffled student's state is independent of that map. The surrogate trace
preserves exposure structure, repeat consistency, revision timing and budgets.

### Frozen reference storage and operation census

This is a finite reference-circuit/representation census, NOT a byte bound on
Lean's interpreter, exact analog sensing hardware, an operating-system process,
or a deployed serializer. Inherited ordered sampler arithmetic fits signed
256-bit registers by `sampler_arithmetic_ranges`; do not infer this for an
arbitrary reordered machine evaluation. Allocate sixteen such scratch registers
(4096 bits), including terms, powers, accumulator, numerator and denominator.
Allocate both 16384-bit branch-output arrays (32768 bits), one full training
word block (3342336 bits), and one 103-bit balanced query word. The eleven-block
external random tape costs 36765696 bits in total; only one training block is
available in the working buffer at a time. No tape coordinate depends on truth.

The protocol record allocates 128 bits, with the following 107 used bits and
21 fixed-zero padding bits: decoded optional address 2; sign probe 1; optional
prediction 2; optional observed outcome 2; permission flag 1; remaining proposals
Fin 9 in 4; saturation flag 1; boundary index Fin 14 in 4; branch bit 1;
trial counter Fin 16385 in 15; step counter Fin 7 in 3; polynomial counter
Fin 14 in 4; two signed branch totals in 16 each; signed contrast numerator
17; signed selected-coordinate proposal 18. Optional fields have a None code;
unused encodings/padding are not additional writable memory. Proposal support
comes from the physical decoder, with permission restricted to the fixed cell-0
support; an absent/mismatched address never opens a write. The pending outcome
cannot outlive permission consumption or restart. No previous target, private
map, error score, answer table or future query is in this student record.

Allow three 34-bit K representations simultaneously (live K, restart code,
decoded staging K: 102 bits); these are copies of the CURRENT state, never an
older recovery checkpoint. The total allocated symbolic bit budget is
3342336+32768+4096+128+102+103 = 3379533 bits, fitting 422442 packed bytes and
therefore the fixed 512 KiB per-arm reference working-memory ceiling. Durable
payload alone is 34 bits in five packed bytes, with unused trailing bits zero.
Prove the bounded-coordinate encoding and concrete field/range accounting;
do not present padding or a large numeric allowance as a runtime refinement.

The physical state census is separately six memory oscillators plus one unit
cue oscillator, with fixed amplitudes and seven ideal phase coordinates; the
sampler/actuator phase changes and input sensing are not encoded into 34 bits.
There are no extra persistent phase carriers: restart and isolated evaluation
reset the six memory phases and all protocol/scratch fields. The externally
supplied cue is a physical boundary condition. An exact real-valued phase is
not claimed representable in finitely many digital bits. Bound the existing
two-tick servo with zero errors in the frozen protocol; its inherited bounded-
noise theorem is a separately stated robustness corollary, not extra storage.

There are fourteen state boundaries indexed 0 through 13: naive, A,
reinforcement, restart, B, mismatch, then eight revision positions (positions
remain even when permission is absent). Final transfer is scored at boundary
13, not a fifteenth state transition. There are eight distinct physical cue
points across the three disjoint cohorts. Allow one balanced fresh query per
point at each boundary (112 evaluation queries) and one actual mismatch query:
113 queries cost 11639 random bits and 113*(1 reset+6 sampler+2 servo)=1017
reference ticks. Their exact expected 0/1 losses, not a single-sample accuracy
estimate, are the formal metrics. The eleven training proposals cost 2162688
sampler transitions and 36765696 random bits; charge all rejected proposals.
Also charge eleven resets/commit decisions and one checkpoint round trip
separately from sampler ticks. No measured wall time, energy or asymptotic
efficiency follows from this reference operation count. Evaluation and twin
forks have distinct per-arm copies; they never feed the continuing student.

The lookup control is intentionally threatening: it stores the two observed
outcome bits and applies the SAME noisy cue decoder; it may use the complete
permitted mismatch outcome, same finite persistence and resource ceiling.
Prove its exact retained/revised answers on observed relations. It can beat
the sampled learner. For genuinely unobserved independent relations, prove
the two-world indistinguishability/chance obstruction instead of manufacturing
novelty from jitter, sign probes or task indices. Consequently this finite
bundle CANNOT itself close IL03 novel-task competence or establish an oscillator
advantage. As the first independent review establishes from SERIES, the SH05
exit itself is finite readable acquisition, old retention, restart and selective
revision under budgets, not every stronger IL03 aim. Eventual finite SH05
completion must satisfy every such registered criterion and all controls;
lookup dominance and unseen-label obstruction must remain explicit limitations.
An obstruction to a REQUIRED finite criterion needs a next-scope/user decision,
not a silently enlarged learner or a false goal-completion label.

## Reuse, freeze, verification and stop rules

Read immutable SH05/IL03/SERIES and the preliminary independent scope review;
the all-ref audit's retention section; RSCH-aa2eff2226f0a9adcf98,
RSCH-82a6dc4829ecbace9b59 and RSCH-cde8c2cc8c0a75add921; Nursery revision
sections; SequentialAddressedLearning, PhysicalNurseryGrowthRefinement and
SpatialTemporalMemoryBridge. Preserve the unadjudicated noise-grid Candidate
and critical-carry ambiguity, and do not rerun either. Supplied orthogonal
correction theorems are context, not this sampled learner's update law.
LMHYP-0009/0010/0013 and native scientific Decisions remain unchanged.

One independent FATAL-capable contract review, one correction/recheck by
default; commit the reviewed contract, driver and all-owned auditor before
begin and before proof source or compiler diagnostics. One non-restarting
attempt: 14400 wall-clock seconds, 96 compiler/audit calls, 300 seconds per
build, 900 seconds per all-owned audit, 2 GiB new artifacts and 20 GiB reserve.
Authoring has an absolute stop at 2026-09-09 15:00 UTC (08:00 Vancouver), even
if the relative four-hour budget would expire later. A later release transaction
has its own reviewed protocol; the morning checkpoint must preserve it safely.
The corrected driver reserves 256 MiB write headroom before snapshots/launch,
limits each child-created file to 16 MiB with the operating-system file-size
limit, limits each owner snapshot to 1 MiB, and polls disk/artifact/time ceilings
every 0.2 seconds while the child runs. A stop kills
the process group and preserves raw output plus an explicit result reason.
Other applications' disk writes cannot be controlled by this driver; a falling
shared reserve causes our work to stop, never permission to clean unrelated data.
Count failures/timeouts; retain exact source snapshots and output. Reuse local
dependency caches, no downloads/copies/parallel Lean. New outputs in attempt/lib.
No new axioms/sorry/admit/unsafe proof escape; audit all owned declarations,
including definitions, against propext/Classical.choice/Quot.sound. The frozen
driver and auditor cannot be amended after begin to erase a failed diagnostic.
Source review and one correction/recheck, then one new single-use fused full
release only for the exact ready candidate. No failed-gate retry, native
promotion, SH06, remote push, paid resources, or unrelated disk cleanup.
Budget exhaustion, instrument failure, partial proof, and a true mathematical
obstruction are separate outcomes. None is a license to call this goal done.
