# SH-05 same-learner continual memory — proposed formal contract

2026-09-09. Proposed, not yet reviewed or begun. Explicit user authorization:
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
integer update magnitude and total attempted/accepted displacement. The guard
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

The lookup control is intentionally threatening: it stores the two observed
outcome bits and applies the SAME noisy cue decoder; it may use the complete
permitted mismatch outcome, same finite persistence and resource ceiling.
Prove its exact retained/revised answers on observed relations. It can beat
the sampled learner. For genuinely unobserved independent relations, prove
the two-world indistinguishability/chance obstruction instead of manufacturing
novelty from jitter, sign probes or task indices. Consequently this finite
bundle CANNOT itself close IL03 novel-task competence, establish an oscillator
advantage, or be reported as all SH05 if that registered obligation remains
unrealized. A proved obstruction requires a clear next-scope/user decision;
it is not permission to silently enlarge the learner or mark the goal complete.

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
