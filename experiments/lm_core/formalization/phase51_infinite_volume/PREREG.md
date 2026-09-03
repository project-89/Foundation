# Phase51 — infinite square-chain local-clock process

Status: pre-proof contract draft. All new conclusions below are obligations,
not accepted results. Original roadmap owner:
`RSCH-da622ed4f0e74fd717e3`, success criterion Phase51.

## Scope and chronology

The user requested the whole Phase51 construction, local well-posedness and
finite-volume convergence in one continuation. This contract does not rename
an IV support lemma as the milestone. Preparation starts at the closed Phase50
qualification tip `43359be94af0007e26fb6b0497a36172418ea220`; source-adopted main
is `478efcfebb39fc03faae171d8f2c07e5f0e87f9b`. Phase50's logical-minimality
clause remains open. Its sufficient hypotheses, not an unproved minimality
claim, are the input here. Architecture assignment is explicitly unassigned.

Prior Phase49/IV03 and the stopped IV04/IV05 support work remain immutable;
none is relaunched. Existing Phase50 source, laws, constants, proofs, receipts,
Reviews and Decisions are read-only. New source is branch-local authoring,
not a canonical scientific run. One final shared adoption boundary may carry
the held Phase50 closure with the complete new result.

## The exact infinite object

Use the half-infinite square ladder, vertices `Nat × Bool`, with rung R_j at
column j and two rails H_(j,s) between columns j and j+1. Mask M_j consists of
R_j, R_(j+1), H_(j,false), H_(j,true). Each mask is the full four-edge cycle;
degree is at most three. The finite m-square prefix has 2m+2 vertices and
3m+1 edges. Exhibit its finite `ChainGeometry` and the physical reindexing
which identifies the m=2 instance with Phase50's actual two-square geometry.
No disconnected copies, inert cycle padding, or star substitution.

Physical states are quarter-grid phases at all vertices and binary reciprocal
edge fields with values the existing a and b (d=b-a>0). Equivalently group
coordinates into a finite alphabet per column: two phases, one rung and two
outgoing rails. The resulting countable product is not a countable-state
globally normalized jump chain. Never sum an infinite total energy: a proposal
uses the finite incident-edge energy increment, with the repository's
ordered-pair factor two.

First-owner initialization is inherited exactly: R_0=a; R_j for j>0 has the
base for task j-1; the two rails at j have the base for task j. Define the
comparison field K^n coordinatewise as initial field plus the existing signed
CLR displacements of masks k<n. Every coordinate sum is finite. Derive binary
closure and the residual/unique-hot formulas; do not supply them as fields.

The one-front sharp-good domain consists of states with field K^n and current
mask n nonaligned. Initially n=0. Permit deterministic initial phases with
mask-zero nonalignment; the concrete positive witness extends Phase50's
[1,0,0,0,0,1] by zeros. Claims for more general initial probability laws must
explicitly retain almost-sure membership in this domain.

## Actual local rule and finite-law agreement

Derive that on binary edge fields Phase50's q=4 IsHot predicate is equivalent
to all four mask edges having that task's base value. Adjacent masks cannot
both satisfy it. An addressed quarter-turn at a vertex therefore encounters
at most one incident hot mask. After proposing the phase move, apply the
literal observed-phase scalar CLR fold to that mask if its alignment test
passes; otherwise update phase only. No scheduled-field replacement, count
oracle, destination table, clipping or arbitrary tie-breaker is permitted.

Prove that this total finite-range rule preserves binary fields and equals
the physical projection of the unchanged Phase50 policy-driven advance on
active sharp-good finite states. An accepted write advances K^n to K^(n+1)
and establishes next-task nonalignment; rejected moves preserve K^n. Rates
must agree with the existing raw sparse thermal rates, not merely resemble
them. With p=mesh^-2, derive |Delta H|<=12b and hence
`0 < p*exp(-6*b) <= rate <= p*exp(6*b)` for every addressed proposal,
uniformly in volume. Rates and update read/write footprints are explicit.

Raw histories are not bijectively replaced by physical states. Prove the
appropriate projection/intertwining and finite-clock path-law agreement.
If accepted-write audit histories are reconstructed, they are path
functionals, not physical finite-support coordinates. No infinite global
event ordering or globally finite noise count is asserted.

## Genuine clocks, finite influence and process law

Construct an explicit probability space of independent clocks and marks on
the countable columns and all nonnegative times. One permitted implementation
is independent finite Poisson words on consecutive fixed short time slabs,
using existing Poisson counts and iid uniform times/marks, then proving their
disjoint-interval Poisson count and independence laws and their agreement
with the required marked Poisson clocks. A supplied `isPoisson`, local
finiteness, process-existence or convergence premise cannot discharge the goal.

For example a column proposal clock of rate kappa=4*rPlus, with uniform
vertex/direction label and independent uniform thinning mark, realizes each
of its four address rates exactly. Choose a fixed positive slab width from
this explicit bound, not a volume-dependent clock. Prove the probability
measure, mark/clock independence, almost-sure absence of coincident event
times, and local finiteness of clock events from the constructed distribution.
Changing or resetting clocks at slab boundaries must preserve the Poisson
law; it must not install time-inhomogeneous replacement dynamics.

Construct the infinite evolution from finite chronological local updates.
For this half-line, a permitted finite-influence proof uses two consecutive
inactive column-clock centers as a slab barrier. Derive that their disjoint
radius-one footprints decouple left and right evolution. Independence and
positive barrier probability yield arbitrarily distant barriers almost
surely. If the actual footprint requires a wider barrier, its fixed width
must be proved before use. Finite-prefix evaluations at different enclosing
barriers must agree by a proved noninterference theorem, not by assumption.

Iterate the resulting measurable slab maps to all finite times. Prove a
measurable all-time physical process, almost-sure local finiteness and
product-topology cadlag paths, and uniqueness for the same clocks, marks and
initial state. Finite ancestor sets must be conclusions on a probability-one
event. Generic deterministic theorems conditional on finite ancestors are
useful but not enough without discharging that condition here.

## The learner and convergence — mandatory completion clauses

Prove preservation of the single-front sharp-good domain in the actual
infinite stochastic construction. Rule out front escape through infinitely
many accepted writes in finite time. A proved rate-8*rPlus domination or a
proved slab-barrier front bound may be used; neither may be assumed. There
may be infinitely many noise events across the whole infinite system.

On the same clocks, construct the original finite m-square physical-clock
process with its unchanged terminal budget m. Prove exact law equality to
the original stopped finite raw-rate learner after physical projection.
Generator equality alone is not a finite path-law identification. Separate
boundary-influence error from the artificial finite terminal-stop event.
Normalized discrete rows need not be exactly projective and must not be
advertised as such.

For every finite set of observed physical coordinates and finite time horizon,
prove almost-sure eventual equality of the finite-prefix and infinite paths
on that window, or a proved vanishing mismatch-probability bound strong enough
to imply the same requested cylinder-event convergence. In particular, for
every event depending on finitely many sites/edges at finitely many times,
prove convergence of its finite-volume probability to the constructed
infinite-law probability. The target process, measurability, probability law,
local well-posedness, finite-law identity and convergence must all be combined
in one capstone. No limit law, consistency, tightness, uniqueness or vanishing
error hypothesis may simply encode these desired conclusions.

## Nonvacuity and hostile controls

1. Show positive probability of genuine local phase motion and two accepted
   CLR writes on the extension of the Phase50 witness. Bind this to the
   constructed clock law and actual local rule, not an abstract chosen path.
2. Frozen actuator cannot reproduce the positive nonzero coupling changes.
3. A distant additional hot mask defeats all-ambient equality with the global
   unique-hot selector; retain the one-front domain restriction explicitly.
4. Retain Phase50's already-aligned outside-support acceptance counterexample;
   active nonalignment is load-bearing for local finite-law agreement.
5. A finite prefix's terminal budget freezes it; this is not an infinite
   terminal condition. Prove that its effect vanishes in the volume limit.
6. Uniform per-address lower rates force finite total noise rates to grow
   with volume. A uniform total infinite noise clock is not a valid shortcut.
7. A forced chronological influence connection across an allegedly inactive
   barrier must violate its stated absence/footprint premise. Noninterference
   must be a real update theorem, not merely disjoint names.
8. Required declarations must be kernel theorems, and all module-owned
   constants must have allowed transitive axioms. An empty carrier,
   zero-probability initial domain, constant process or supplied-success
   structure does not satisfy this contract.

## Source, verification and stop rules

New source paths only:

- `Foundation/Rung0_Substrate/SquareChainLocalLearning.lean`
- `Foundation/Rung0_Substrate/CountableMarkedLocalClocks.lean`
- `Foundation/Rung0_Substrate/FiniteRangeLineGraphicalProcess.lean`
- `Foundation/Rung0_Substrate/SquareChainInfiniteVolume.lean`

Exactly one capstone NodeMeta and one new import in Foundation.lean may be
added after its proof exists. Existing source is immutable. Helpers may be
added in these modules, but no mandatory clause may be dropped or weakened.
Before proof search, freeze the owner-bound required theorem inventory and
combined focused checker, with a fresh fatal-capable contract/instrument
review. The exact new hypothesis and branch-local authoring WorkSpec must
exist before compiler diagnostics begin.

One integrated source-authoring attempt: at most 240 wall-clock minutes from
its first source-authoring action and at most 140 focused compiler/build/audit
invocations. One Lake user at a time. Preserve every numbered invocation,
timestamp, output, failure and source checkpoint. Final combined build and
all-owned axiom audit must be inside this budget. No hidden retry, time reset,
new parallel attempt, imported axiom, sorry/admit, unsafe proof escape, or
post-failure weakening. If incomplete, retain the exact partial result and
unmet clauses; never label it full Phase51.

Use one independent exact-source attack and at most one corrected recheck.
Run a shared source-adoption gate only for a complete accepted candidate,
then one separately registered exact-source qualifier, one software Review,
and one distinct terminal Decision. Do not spend releases on each support
lemma. No unrelated governance optimization, old run, or stopped IV support
attempt is resumed. External references guide proofs but are not new axioms.

## Claim ceiling

Full completion means the infinite square-chain physical learning process,
local well-posedness/nonexplosion and finite-volume cylinder convergence
under these explicit sufficient hypotheses. It does not mean all graphs,
all initial states, logical minimality of Phase50 hypotheses, infinite-task
learning success, thermodynamic-limit learning quality, energetic efficiency,
continuous-oscillator approximation, experimental hardware, a device/runtime
capability, or Living Mind architecture/integration/rung credit. Those later
claims do not follow from the process construction.
