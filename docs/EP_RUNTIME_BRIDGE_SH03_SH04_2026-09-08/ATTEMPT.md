# SH-03 / SH-04 bounded proof bundle

## Authority and identity

The user requested a few SH proofs in one bundle on 2026-09-08. This is
branch-local, creditless formal authoring, not a native scientific run. Reuse
RSCH-b5eb1b01318225eb618e, RSCH-2495c58b0faa543c8127 and parent
RSCH-de4515695421a79ca004. SH-01/02 source adoption is on local main caf65b78;
the prior attempts and failed release receipts are immutable. Native stage
acceptance, empirical LMHYP-0007/0008 and SH-05 remain separate and open.

Unchanged owners: BoundedLocalAssociationLearning.lean SHA-256
a5b4a758e8dad4f36dea338ed910249a9f7e679693784ac87a0f3ee897c4ead1;
ObservedSuccessorAssociationLearning.lean SHA-256
0a2c048c3efac75dc5f796314f8d5fa5c32448afec40b0e4d2b315f36f9ae90b.
All new proof owners are under Foundation/Rung0_Substrate, in matching
Foundation.Rung0 namespaces: BoundedSuccessorActuation (03),
FiniteSuccessorTrajectories (04a), DelayedSuccessorEligibility (04b-prep).
No edits to inherited owners, umbrella, registry, hypotheses or native Work.

## Frozen mathematical targets

1. SH-03 is an explicitly added, out-of-energy, discrete phase controller,
   not an unproved discretization of autonomous Kuramoto dynamics. It uses
   only the literal SH-02 prediction and actual addressed free-port phase.
   There are still two three-site cells with the same reciprocal mass-one K.
   During query, cue/opposite-cue ports are clamped, the addressed free port
   is reset to SH-01's fixed start, and its six native lazy steps produce the
   raw sample s. SH-02 decodes q=alignment(cue,s). During servo the output is
   absolute phase: true is 0 radians, false is pi radians. These are explicit
   phase labels on a chosen lifted interval, NOT claims about basins.
2. Normalize phase as pi*x. Target t is 0 for true and 1 for false. The added
   step is x'=(x+t)/2+e, run twice, |e|<=1/32 each time. Derive the invariant
   interval [-1/8,9/8], each normalized displacement <=19/32, final
   |x-t|<=21/64, threshold margin >=11/64 and preservation under an extra
   score-channel error <=1/16 (remaining margin >=7/64). The score is the
   lifted phase residual 1/2-x; this is not a fitted classifier. Prove the
   actual six-phase embedding agrees with SH-01 at binary endpoints.
3. Only the selected free port changes; K and other free/cue ports are
   protected. Derive a bound on actual ordered-pair Kuramoto energy change
   using the same nonnegative mass-one coupling, and a separate squared
   control-displacement ledger. Neither is heat, hardware power or a
   free-energy/Landauer theorem. Query setup is charged: one addressed reset,
   six sampler transitions and two servo writes; six innovations=102 bits.
   No-actuation still pays for query; drive-off identity refers ONLY to the
   added servo while other evolution is frozen, not to unforced Kuramoto.
4. Define an observable transactional gate using canonical Nursery outcome
   and restore types: accepted measured margin commits the decoded state;
   failed checks retain logical state and quarantine unless an exact restore
   receipt exists. No private successor truth enters this gate. Actual
   destination equals prediction under the derived error domain, hence the
   actual fresh error equals SH-02 predictionRisk and inherits its bound.
5. Fixed, untuned controls: drive-off/no-actuation, reversed command,
   symmetric midpoint command, independent fair command, and bulk command.
   Prove concrete causal separation where appropriate; do not demand a
   fictitious universal win. In particular, bulk/direct and identical matrix
   predictors can tie the selected destination metric; report this as no
   oscillator-specific advantage. All get the same declared word resources
   and no tuning. The physical query alone can move its output and must not
   be hidden in the no-actuation comparison.
6. SH-04a freezes learned K during each finite epoch, and derives the next
   query address from the reached decoded phase. Use fresh independent
   six-step words and a fair cue-polarity bit per hop (103 bits). Show the
   physical recurrence agrees with the literal sampled successor recurrence
   under bounded servo errors, including off-target reached histories.
   Derive a nonvacuous all-correct path probability lower bound, not merely
   a union bound H*(about one half), with horizons 1,2,4,8. The target is
   (1025/2048)^H conditional on SH-02 GoodAcquisition, by balanced-polarity
   error <=1/2-1/2048 at every address. Derive finite state-error and resource
   bounds. This is weak finite sequence following, not reliable planning,
   on-policy discovery, co-adaptation, or infinite-horizon competence.
7. SH-04b-prep is ONLY delayed observed-label eligibility, not full temporal
   credit closure. A forward one-slot latch retains observed predecessor,
   cue and bounded age through neutral ticks. A later externally observed
   successor consumes it for exactly one unchanged SH-01 episode write;
   expiry gives no write. Freeze lifetime ladder 1,2,4,8, no decay weighting,
   no overwrite by intervening neutral ticks, and no hidden target map,
   future trajectory, reverse sweep or adjoint. Show exact refinement to
   SH-02, finite memory and truncation, useful literal risk improvement on
   the inherited GoodTraining event, wrong-address/wrong-event controls,
   shuffled-consequence zero mean write (NOT nonlinear risk at chance),
   passive/no-write and one-step-only controls. Only one write per initially
   fresh address is certified; repeated-update invariance is not inferred.
   Event ownership and clean label delivery are modeled inputs, not causal
   discovery. NullBroadcast's scalar-times-antisymmetric-XY law remains
   null; the learner here still uses SH-01's reciprocal EP contrast, not a
   claim that a new surviving reward trace has been derived. Reward-only
   multi-event structural credit and useful active trace alignment remain
   explicit SH-04b debts. These preparatory lemmas cannot unlock SH-05.

## Discovery, review and stop conditions

Read the live series/intakes, inherited owners and closed attempts,
LMHYP-0007/0008, the basin-successor commit intake, NullBroadcast,
MarginStablePhysicalSelection, canonical TransactionalGrowthSemantics and
the physical Nursery/engine bridge boundaries. The dated all-ref object
index had no matches for the new owner names or servo/bounded-actuator/
delayed-eligibility terms; this bounded search is not corpus-wide absence.
No existing empirical lineage is relaunched or relabeled. An independent
read-only pre-authoring check caught the absolute/relative phase boundary,
query/no-actuation accounting, vacuous long-horizon union bound, and the
distinction between a delayed label buffer and full SH-04b; those fences
are frozen here before proof source. A fresh exact-source review remains
required, FATAL-capable, with one correction/recheck pass by default.

One attempt: freeze this contract, check.py and axiom_audit.lean in Git before
`check.py begin`, then create owners. Budget 7200 wall-clock seconds, 90
compiler/audit calls, 300 seconds per call, 2 GiB new artifacts, 20 GiB free
reserve. Every failed call and timeout consumes a slot; retain each input,
raw log and receipt. No automatic retries, Lake builds, parallel Lean,
dependency compilation or copying a dependency tree. Reuse this worktree's
verified cache read-only; outputs live in attempt/lib only. Stop at budget;
missing obligations are incomplete, not a theorem of impossibility. No
alternative actuator or credit law may replace this target after a failure.

Commands: python3 -B docs/EP_RUNTIME_BRIDGE_SH03_SH04_2026-09-08/check.py begin;
then build 03, build 04a, build 04b, or audit. All-owned audit covers inherited
SH-01/02 and new owners; allowed axioms are only propext, Classical.choice,
Quot.sound. No sorry/admit/unsafe/native_decide or new axioms in proof owners.
Compilation is not independent review, registry adoption or stage closure.
One combined dependency-ordered source review and, only when ready, one
exact-candidate integration boundary; no release per supporting lemma.
