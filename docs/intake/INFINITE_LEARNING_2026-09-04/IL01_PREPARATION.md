# IL-01 preparation — same-law learning liveness

2026-09-04 UTC. **Unproved, non-executing preparation.** This document and
LMHYP-0040 prepare the next bounded formal task; neither is an executable
WorkSpec, a frozen checker, a source-aperture grant, or a proof attempt.
No source edit or compiler invocation for IL-01 has occurred.

## Exact object and headline

Retain the Phase51 Foundation tree
`960c426324c2e8c8c9bcbf074d962ac88ef1a4f6`.
The process is `SquareChainInfiniteVolume.infinitePhysicalProcess`, with the
existing `clockMeasure columnClockRate clockSlabWidth`, binary physical
couplings, quarter-grid phases and observed-mask CLR update.

The inherited constants are the actual fixed definitions, not additional
parameters to choose: a=2, rho=R0 2, b=(rho+sqrt(rho^2+16))/2 and d=b-a.
The even task alignment is cosine 1; the odd alignment is cosine 0, not -1.
The only substantive initial-state premise is a deterministic
`s0 : PhysicalState` with `GoodAt 0 s0`.

Use natural-number case splitting for the proposed physical observation:

```text
Reached 0 s       := True
Reached (n+1) s   := physicalField s (3*n+1) = taskBaseNat (n+1)
Delta            := (clockSlabWidth : Real)
mu               := clockMeasure columnClockRate clockSlabWidth
```

The proposed, uncompiled Lean-shaped headline is:

```lean
(s0 : PhysicalState) (hs0 : GoodAt 0 s0) :
  ∀ᵐ sample ∂mu, ∀ n : ℕ, ∃ k : ℕ,
    Reached n (infinitePhysicalProcess sample s0 ((k : ℝ) * Delta))
```

For each fixed admissible initial state, one probability-one event covers
every finite prefix. Do not interchange the initial-state and almost-sure
quantifiers. This is progress through prescribed tasks, not discovery or
retention of arbitrary useful knowledge.

The existing `comparisonField_rail`, `taskBaseNat_ne_succ`, and
`GoodAt` definition are the starting readout anchors. Derive, rather than
assume, equivalence to the full completed-prefix physical rail observation.
The comparison field may certify progress; it must not replace the actuator.

## Six required obligation groups

The names below are proposed, not existing or compiled declarations. Exact
Lean signatures and helper packaging must be prospectively frozen with the
instrument before the source attempt.

| Group | Required content |
|---|---|
| `reached_iff_front` | On GoodAt m s, Reached n s iff n <= m; uniqueness of the physical front; equivalence to every completed-prefix rail; measurability of state readouts, slab observations and countable arrival events. |
| `actual_progress_monotone` | Almost-sure monotonicity on the actual path for 0 <= s <= t, plus a same-update bridge to genuine thinning-accepted local CLR writes. Phase motion alone is not progress. Use the actual finite chronological replay, not a replacement counter process. |
| `local_forcing_word_progress` | A concrete finite lawful quarter-turn word, uniform over admissible local states, with a same-path forcing implication. An early lawful write is success and cannot be suppressed to finish the proposed word. |
| `forcing_events_recur_ae` | Explicit finite-coordinate clock events, measurable and strictly positive, with disjoint-block independence and recurrence proved from the actual product coordinates, including labels and thinning marks. |
| `every_finite_prefix_reached_ae` | The exact all-prefix headline, physical whole-prefix corollary, and conjunction with inherited finite-horizon accepted-write/nonexplosion certificates. |
| `liveness_boundary_controls` | Frozen coupling, native finite terminal-budget, and positive-probability finite-deadline nonarrival controls; preserve the existing outside-domain locality obstructions. |

No premise may supply recurrence, inevitable alignment, a successful forcing
word, eventual progress, or the desired positive conditional bound.

## Proposed forcing route and its unresolved bridges

The 84-move word `(((A^4 B)^4) C)^4` is a proposed mechanism using three
addressed forward quarter-turns while a fourth vertex stays fixed. Its
coverage of all 64 relative configurations is an obligation, not evidence.

One proposed trial occupies 84 consecutive existing slabs, with one designated
low-mark ring per slab. Silence competing rings only on a proved finite
footprint, provisionally columns 0 through m+3 for square m. All more distant
clocks remain unrestricted. Exact labels, mark intervals, slab indexing and
completeness bounds must be defined and frozen before launch. Event
probability may depend on m; no uniform positive speed is required.

Important source distinctions:

- `CountableMarkedLocalClocks.shiftClockSample` shifts space, not time.
  Its shifted-increment theorem is not a temporal restart or strong-Markov
  theorem.
- Count independence alone is not independence of the marked forcing event.
  Derive independence for its full count, label and thinning-coordinate sets.
- `LocalClockSolution.replay_of_complete_word` demands completeness for
  every ring whose footprint touches the observed prefix. Prove that the
  chosen finite silence footprint meets that demand.
- The finite learner does not natively contain rail 3*m+1. Its terminal
  write-budget theorem is the preferred finite-stop control; use a larger
  physical observation only through the established finite-to-infinite lift.

The fixed-index recurrent-event route may avoid random-front conditioning.
If a different conditional route is used, its past/future measurability and
independence obligations must be proved explicitly. Do not import a general
stochastic-flow or strong-Markov package by name alone.

## Budget, outcomes and boundary controls

Prospective ceiling: **one attempt, 120 wall-clock minutes or 72
compiler/build/audit invocations, whichever comes first**. The clock starts
at the first IL-01 proof-source edit or such invocation, whichever occurs
first. Count child Lake invocations separately; the final combined check and
all-owned transitive axiom audit fit inside the same ceiling.

One Lake user; no restarted clock, hidden retry, new axioms, sorry/admit,
unsafe proof escape or post-failure weakening. Permit only
`propext`, `Classical.choice` and `Quot.sound`.
Allow one independent source attack and at most one corrected recheck;
support lemmas belong to one result and one shared adoption boundary.

The strongest headline falsifier is an admissible deterministic initial
state and finite prefix whose nonarrival has **positive probability** under
the unchanged law. A single zero-probability path is not a refutation.
A failed proposed word or missing bridge is route failure; unfinished proofs,
compiler failures and budget exhaustion are incomplete authoring. Preserve
those distinctions.

Frozen coupling paths must fail Reached 1. A finite terminal learner cannot
complete unbounded prefixes. Positive-mass no-relevant-ring events prevent a
deterministic deadline. None of these controls can substitute a stopped law
for the unchanged infinite learner. Keep distant-hot and initially aligned
states outside the inherited initial domain.

## Prepared identifiers and remaining launch prerequisites

Native open hypothesis: `LMHYP-0040`, parent `LMHYP-0039`.
Definition digest:
`151df97ad683d771f9f4279c9ea3c5a5f2651b436950693a58deb47aaf5282e2`.

Prospective sole Lean owner:
`Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean`.
Keep Phase51 owner files and `Foundation.lean` read-only during authoring.
That new owner is **not** granted by the integration packet.

Before launch, a separately scoped preparation transaction must freeze exact
theorem types, the concrete event/word representation, sole source authority,
combined checker and all-owned audit, one schema-v2 manifest with a primary
`formalize` link to this digest, and its independent contract/instrument
review. Register one bounded source-authoring Work only after those
prerequisites exist. No IL-01 Work or attempt is created here.

IL-02 quantitative progress and IL-03 acquisition/retention/revision remain
later work. Original Phases52–54 remain unchanged. No hypothesis support,
architecture edge, scientific credit or rung closure is granted.
