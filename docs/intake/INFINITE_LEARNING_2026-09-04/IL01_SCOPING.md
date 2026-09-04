# IL-01 — the square-chain learner cannot stall permanently

2026-09-04 UTC. Proposed first formal unit; **unproved and not executable**.
No compiler invocation or source-authoring attempt has begun. Names below are
proposed declarations, not existing theorems.

## Frozen object and target

Use exactly the Phase51 `infinitePhysicalProcess`, `clockMeasure`,
`columnClockRate`, `clockSlabWidth`, q=4 phases, half-line square chain, binary
couplings, and existing standing parameter assumptions. Initial states are
arbitrary deterministic `s0 : PhysicalState` satisfying `GoodAt 0 s0`.
Keep its actual observed-mask CLR update, thermal rates and clock law unchanged.

Let `Delta = clockSlabWidth > 0`. For n > 0 define the finite-coordinate
observation

    Reached(n, s) := physicalField(s)(3*(n-1)+1) = taskBaseNat(n).
    Reached(0, s) := True.

First prove, rather than assume, that on `GoodAt m s` this is equivalent to
`n <= m`. The existing `comparisonField_rail` and alternating-base inequality
are the intended inputs. Thus the observation reads one actual learned rail;
it does not insert a hidden counter, success oracle, or replacement actuator.
Prove that progress along the actual local-clock path is monotone and can
advance only through genuine accepted CLR writes.

Also prove its equivalence on the inherited domain to the whole-prefix readout
`forall i < n, physicalField(s)(3*i+1) = taskBaseNat(i+1)`. This certifies
accumulated accepted writes, not permanent simultaneous phase alignment of all
earlier tasks: adjacent task alignments are incompatible in this learner.

The headline target is:

    for every s0 with GoodAt 0 s0,
    for clockMeasure-almost every sample,
    for every n : Nat, there exists k : Nat such that
      Reached(n, infinitePhysicalProcess(sample, s0, k*Delta)).

State measurability of these countable slab-end observation events. A single
probability-one event must cover all n for each fixed s0; do not claim one
common event for all initial states unless separately derived.
An equivalent finite-real-hitting-time formulation is acceptable only with
its equivalence proved, not by importing stopping-time or strong-Markov claims.

Together with Phase51 nonexplosion, this would mean unbounded prescribed-task
progress over unbounded time, with only finitely many accepted writes on every
finite time horizon. It does not mean infinitely many tasks finish by a finite
deadline or that arbitrary useful memories persist.

## Plausible route, not supplied hypotheses

1. **Observable progress.** Derive the rail readout, uniqueness of the physical
   front, and pathwise monotonicity from `GoodAt` and actual update/slab lemmas.
2. **State-uniform local forcing.** Construct one finite word of legitimate
   quarter-turn proposals on the current square that forces at least one
   accepted write from every admissible local phase configuration. One possible
   route visits every relative q=4 configuration of three vertices while the
   fourth is held fixed. The word, its coverage, fixed finite footprint and
   genuine alignment/CLR consequence all need proof. If a write happens earlier,
   monotonicity supplies success; never suppress a lawful early write.
3. **Positive clock event.** Realize that word using the existing Poisson counts,
   event ordering, labels and strictly positive thinning interval below the
   existing rateLower/rateUpper bound. Exclude competing rings only on a proved
   finite influence footprint. Leave all remote clocks unrestricted. Derive
   positive probability under the actual law, not a chosen successful path.
4. **Fresh opportunities.** For each fixed square, use disjoint deterministic
   slab blocks to prove recurrence of its state-uniform forcing event. Establish
   independence and recurrence from the actual product clocks. A countable
   intersection over fixed square indices plus pathwise progress may avoid a
   full strong-Markov theorem and random-front conditioning. If a conditional
   minorization route is used instead, its past/future measurability and random
   front selection must be discharged explicitly.
5. **No permanent stall.** Derive all finite-prefix arrival from recurrent
   opportunities, the no-stall deterministic implication and countable
   probability-one intersection. A lower rate by itself or the existing
   positive two-write witness is not this theorem.

No premise may assert recurrence, inevitable alignment, a successful local
word, eventual progress, a vanishing failure probability, or the desired
conditional lower bound. These are obligations. No uniform positive asymptotic
speed or finite expected completion time is required by IL-01; any such bound
must be separately proved and explicitly scoped.

Conservative candidate construction (uncompiled): with three addressed forward
quarter-turns A/B/C, the word `(((A^4 B)^4) C)^4` has 84 moves and is intended to
visit all 64 relative configurations. Prove this finite claim; do not treat this
sketch as an accepted lemma. One designated low-mark ring per existing slab,
with other rings silenced only in columns 0 through k+3, is a candidate forcing
event for square k. Its spatial footprint is finite for each k but may grow
with k. The derived positive probability p_k may therefore depend on k; IL-01
does not require a uniform-in-k lower bound. All further columns remain
unrestricted. The actual odd-task alignment is cosine 0, not antiphase -1.
Use arbitrary-interval `LocalClockSolution.replay_of_complete_word` and the
existing independent-barrier recurrence argument as templates; prove that
their exact footprints and laws apply here.

## Reusable source anchors

All anchors refer to frozen Foundation tree
`960c426324c2e8c8c9bcbf074d962ac88ef1a4f6`.

- `SquareChainInfiniteVolume.lean`: `comparisonField_rail` (210), `GoodAt` (311),
  actual process (379), `infiniteFront_sharpGood_invariant` (685),
  `infiniteFront_finiteWrites` (698), `comparisonField_front_of_rung` (1451),
  positive two-write witness (2227), capstone (2679).
- `SquareChainLocalLearning.lean`: positive rate bounds (577 onward),
  bounded addressed rates (877 onward), actual marked update (1041 onward).
- `CountableMarkedLocalClocks.lean`: actual count/mark independence,
  `markedClock_independentIncrements` (3524) and shifted increments (3585).
- `FiniteRangeLineGraphicalProcess.lean`: use the actual chronological local
  replay and deterministic slab construction. Prove any new cross-slab bridge;
  do not assume a general stochastic flow or strong-Markov package.

These are reuse pointers, not claims that the missing bridges already exist.

## Hostile checks and honest outcomes

- A constant/frozen coupling path cannot satisfy Reached(n) for every n from
  the initial field. Phase motion alone must not count as learning progress.
- The finite learner with terminal budget m cannot satisfy unbounded progress;
  formulate this natively as its write-budget bound, or use the existing
  finite-to-infinite lift before applying Reached(m+1). That rail is outside
  the original finite learner's physical coordinates, so it cannot be read
  without the bridge. The stopped law cannot replace the unstopped law.
- A finite-horizon no-relevant-ring event has positive probability: do not
  claim a deterministic finite deadline or infer nonstalling from two writes.
- Distant additional hot masks and initially aligned active masks stay outside
  the inherited domain; do not erase their existing locality obstructions.
- Repeating or deterministic reused clock blocks cannot be called independent
  fresh trials. An infinite prescribed-noise event of probability zero is not
  a forcing event. Remote noise is not required to stop everywhere.
- If a premise-satisfying permanent trap or failure of the proposed universal
  forcing mechanism is found, distinguish a refuted headline from a failed
  proof route. Preserve the exact obstruction; do not modify Phase51 in place.

## Prospective proof budget and launch boundary

Candidate source path: `Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean`
(proposed only; currently absent and not added to packet scope).
Keep all Phase51 owner files, existing proofs/receipts and `Foundation.lean`
read-only during authoring. Any required source-aperture grant is a separate
explicit prerequisite, not authority conferred by this filename.

Proposed required inventory in that one owner module:

1. `reached_iff_front` — finite physical readout and measurability;
2. `actual_progress_monotone` — genuine-write progress along the same law;
3. `local_forcing_word_progress` — derived finite state-uniform forcing;
4. `forcing_events_recur_ae` — actual-clock recurrent opportunities;
5. `every_finite_prefix_reached_ae` — headline and nonexplosion corollary;
6. `liveness_boundary_controls` — frozen/finite-stop/no-deadline controls.

Before proof search, freeze the precise types, sole owner, strongest controls,
axiom audit and one combined checker in a distinct formal hypothesis and
registered authoring contract. Do not reuse LMHYP-0039 as if its current
infinite-volume-only statement already asserted liveness.

Proposed attempt ceiling: 120 wall-clock minutes from the first source edit
or compiler/build/audit invocation, whichever occurs first, and 72 such
invocations, whichever ceiling is reached first. Count every Lake invocation
separately, including child invocations. The final combined check must fit
inside that budget. One Lake user; one source attempt;
no hidden retries, reset clock, new axioms, sorry/admit, unsafe proof escape,
post-failure weakening, or proof supplied as a premise. Budget and exact command
must be reviewed and prospectively frozen before an executable attempt exists.

Accept only a compiled actual headline with all required owned theorems and an
all-owned transitive axiom audit within `{propext, Classical.choice, Quot.sound}`.
Record incomplete, counterexample, or route-failure outcomes honestly. At most
one independent source attack and one corrected recheck; group support lemmas
into the capstone. A successful source may then cross one shared adoption and
one exact-source qualification/Review/Decision boundary. No release per helper,
automatic IL-02/IL-03 launch, original Phase52 launch, or architecture promotion.
