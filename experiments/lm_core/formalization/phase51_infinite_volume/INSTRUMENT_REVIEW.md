# Phase51 pre-proof contract and instrument review

Verdict: **PASS — permission for the bounded authoring attempt, not a Phase51 result.**

Reviewer actor: `fresh-lm-core-contract-referee`, role `referee`, provider
`openai`. Session: `20260903T200717Z-fresh-lm-core-contract-referee-2cf62f6f`.
The sole write lease is this report. Review instruction: **a review that finds
nothing is a FAILED review**; FATAL was available. The findings below are real
scope and proof obligations, not invented defects or completed Lean results.

## Exact object and review boundary

Reviewed clean branch `codex/phase51-infinite-volume-20260903` at:

- Commit: `87f4aeacb312dce3948a5702020a04d0cfe4d793`.
- Tree: `4d87df7fdd402b471530ebe84840c7df8d8e4862`.
- Preparation commit: `aca59ebf1b52fe1c4d6d2158f8e9781aa2942413`.
- Foundation subtree: `78bc8ae9055d6d28a207b690923a90e110cc9d69`.
- Source-adopted main: `478efcfebb39fc03faae171d8f2c07e5f0e87f9b`.

The preparation commit has exactly the five new contract/instrument/hypothesis
files below and four append-only source-path additions to the existing packet.
Its following commit is the preparation handoff. No new Phase51 proof module
exists at the reviewed commit. The prior author session was already closed;
this review did not share its write session.

| Reviewed path | Bytes | SHA-256 |
|---|---:|---|
| `experiments/lm_core/formalization/phase51_infinite_volume/PREREG.md` | 12151 | `2b5df06e903ec04497c18532c8c153ce057b7b876b3d5b28f700851b5b2618b2` |
| `experiments/lm_core/formalization/phase51_infinite_volume/authoring_manifest.json` | 4107 | `f90d070722cdfb80169f4152a0aeed0aa65ef480aab84460afe6ba0b583a6df5` |
| `experiments/lm_core/formalization/phase51_infinite_volume/check.sh` | 618 | `5fb00c29b20d13c827c47be34d888f672efdbd3002692ef3da7a11082cd4d614` |
| `experiments/lm_core/formalization/phase51_infinite_volume/axiom_audit.lean` | 4754 | `49cabfc6dc1b6a193fdaf8285fd38e872d756eb2992ab3859e3b69af561dcff9` |
| `experiments/lm_core/hypotheses/LMHYP-0039.json` | 3495 | `52703821f8b3b32ef95490f430caebad43d17e19f095512a970ce95676ae51e5` |
| `program/packets/LM-CORE-RIG.json` | 11280 | `cf0a0f12c8d34ff493b536136d2d7130a8854d98bd84033a21f8169037b0400e` |

The hypothesis definition digest was independently recomputed using the native
nine-field canonical preimage and equals both the record and manifest link:
`e3b80d59e5270c23a4d0d37330e442058bb390b58fa62f295c49762eeb00482f`.

I fully read `AGENT.md`, `LIVING_MIND.md`, and the short Research agent guide,
the six exact paths, the original roadmap card
`program/research_backlog/RSCH-da622ed4f0e74fd717e3.json`, and relevant original
geometry, cascade, raw-state, rate, clock and finite-word definitions. Native
status/session reads, Git identity/delta reads, JSON/digest and inventory checks,
and `bash -n` succeeded. No Lean, build, focused checker, test, experiment,
registration, source authoring, source adoption or main movement occurred.
`check.sh` itself was not executed. This is a static pre-proof review, not
independent execution or proof replication.

## Adequacy against the original milestone

The original Phase51 card asks for an infinite-volume local-clock/Harris
process, nonexplosion/local well-posedness and finite-volume cylinder-event
convergence. PREREG lines 25–138 require those actual objects, plus the bridges
needed to make them the existing square-chain learner rather than a renamed
generic process. Lines 142–160 add positive and hostile controls. The contract
does not count a finite compatibility lemma, a supplied process structure or
an imported existence assumption as completing the milestone.

The infinite target is the actual half-line ladder: four physical edges per
square, shared consecutive rungs, two rails, and maximum degree three. The
product carrier of finite column alphabets is appropriate; its underlying
graph is countable, not its full physical-state set. The field is an edge
field rather than an infinite Euclidean vector or an infinite total energy.
The `m=2` reindexing obligation binds the general construction to the actual
`TwoSquareLocalLearning.geometry`, whose edges and cycles appear at lines
21–55 of that unchanged module.

There is one small domain edge to keep explicit in implementation: the
nonempty `m`-square `ChainGeometry` family is for `1 <= m`. At `m=0`, the
displayed counts give one rung and no task, incompatible with the existing
`ChainGeometry.covers` field (`BoundedDegreeLearningGadgets.lean:29–34`). A
positive-volume exhaustion, or a separately defined degenerate zero prefix,
preserves the written convergence target. A theorem claiming that particular
covered geometry for every natural `m`, without the positivity qualification,
would be false. This is not a reason to alter the positive-volume contract.

## Mathematical attacks and load-bearing findings

### 1. Binary local readiness is plausible for the literal actuator, not a scheduler

The original `targetReadout`, `hotThreshold`, `residual` and global
`selectUniqueHot` are in `BoundedDegreeLearningGadgetCascade.lean:120–140`.
For a binary four-edge mask let `u` count its b-edges. Direct algebra gives
residual `(10 - 2*u)*d` for an even task and `-2*(u+1)*d` for an odd task;
the threshold is `9*d`. Thus hot means all a for even tasks and all b for
odd tasks. Adjacent hot masks would demand opposite levels on their common
rung. Every vertex belongs to at most those two adjacent masks. This supports
the local uniqueness requirement without a remote search or stage oracle.

This argument only establishes a route. The new theorem must connect it to
the exact original definitions and the actual observed-phase fold
`maskCLREuler`, not replace that fold by the desired scheduled field.
`BoundedDegreeLearningGadgets.lean:165–185` defines the literal and comparison
folds separately; that distinction must survive. A binary representation must
still prove decoding equality with the scalar CLR update.

### 2. Ambient equality is genuinely false, and the contract retains both causes

The original admissibility test uses global `selectUniqueHot`, post-move
alignment and actual nearest-neighbor support
(`BoundedDegreeLearningGadgetProcess.lean:32–45`). A second hot mask placed
beyond a local read window changes the global selector without changing the
local data. The global and local laws therefore cannot agree on all binary
ambient fields. Separately, an already-aligned selected mask can be accepted
after an outside-support phase move; the original Phase50 control preserves
that obstruction. Active sharp-good nonalignment is what forces an accepted
proposal to touch the selected mask.

PREREG lines 63–65 and 146–149 restrict equality correctly. Neither total
binary closure nor finite range permits deleting that restriction. Raw
histories are also not a bijective re-encoding of the current physical state;
projection and, if needed, path-functional reconstruction are the honest
targets. The explicit warning at lines 72–76 is load-bearing.

### 3. The proposed two-center barrier really fits the specified coordinates

For a proposal centered at column `j`, the incident masks are `j-1` and `j`.
Their phases, rungs and outgoing-rail coordinates lie in columns
`[j-1,j+1]`, clipped at zero. The incident energy increment reads the same
radius-one range. An update changes the phase only at its own center and at
most the four edge bits of one incident mask. Thus the combined read/write
footprint is radius one in the stated column representation.

Let consecutive centers `b,b+1` have **no proposal events in the slab**.
Every active center to their left is at most `b-1`, so its footprint ends at
`b`; every active center to their right is at least `b+2`, so its footprint
starts at `b+1`. These two unions are disjoint. This is the precise meaning
of the footprint separation in PREREG lines 98–104. It does not mean that the
radius-one neighborhoods of the two inactive centers themselves are disjoint.

A single inactive center is insufficient: its two active neighbors may both
read/write its column. Likewise, no *accepted* event is weaker than no
*proposal* event and is not the barrier premise. A null probability of exact
ties does not supply this separation. The mandatory forced-crossing control
must attack the read/write dependency relation of actual chronological replay.

At column clock rate `kappa`, an inactive pair in a slab of width `h>0` has
probability `exp(-2*kappa*h)>0`. Disjoint pairs are independent under the
constructed product clock law, so arbitrarily distant barriers are a valid
almost-sure route. Enclosing-barrier independence, measurable selection and
finite replay consistency remain proofs to write. Merely naming the random
barrier or assuming finite ancestors would not pass.

### 4. Slab construction does not by itself establish a Poisson process

The existing `TimedFiniteWordLaw.intervalTimeLaw`/`fixedCountTimeLaw` and
`ClockedFiniteWordLaw.poissonClockCountPMF` supply genuine finite distributions.
`TimedFiniteWordLawProjectivity` proves label-region/binomial masses and
Poisson/binomial atom factorization. `OrderedArrivalOrderStatisticsAll` gives
measurable sorting, tie-null results, ordered-simplex measures and the
all-count renewal/order-statistics identity. These are useful ingredients,
not an existing infinite-volume process theorem.

The new construction must actually combine count, time, label and thinning
mark measures; derive arbitrary disjoint-interval count laws and independence
(including intervals crossing slab boundaries); and take the countable
intersection of relevant full-measure events. Independence of clocks is not
independence of the interacting physical state process. No global chronological
enumeration of the infinitely many spatial noise events may be smuggled in.
`InfiniteClockedMarkovProcess` explicitly constructs a finite-state uniformized
clocked carrier and disclaims cadlag/convergence results; it cannot stand in
for the present existence proof.

### 5. Exact finite stopped raw path-law equality is a substantial missing bridge

`FiniteRecordBudgetAdaptiveProcess.phaseRow` divides the physical rates by a
decoded-field-dependent finite uniformization frequency (lines 238–266), and
`advance` freezes the entire finite raw state at capacity (lines 271–305).
Its existing discrete trajectory law is not already the desired physical-time
law. A homogeneous-clock theorem applied to those state-dependent rows without
the holding-time bridge would prove the wrong process.

There is an appropriate existing direct-clock carrier to identify against:
`FinitePushedRateJumpProcessClock.seededJumpMeasure` uses the direct jump row
and independent Exp(1) seeds, scaled at each state's true exit intensity; its
terminal holding time is infinity. It has finite-skeleton factorization and
active-holding rectangle laws. A new square-chain raw `RateSystem` still needs
to be instantiated from the original actuator, policy and pushed raw rates,
and its full finite-window physical path law identified with the finite
graphical construction after projection.

The existing finite timed-word constructors take reversible kernels; the
adaptive joint learner is not thereby reversible. Their clock-only ingredients
may be reused, but applying that whole state-word API to the joint learner
without proving its hypotheses would be another wrong-object substitution.

One feasible noncircular route is finite-word density comparison: derive the
superposed marked proposal law, then sum virtual self-rings to obtain the
direct nonself rate factors and exponential holding factors. A proved
uniqueness theorem for exactly these finite path laws would also work. Merely
reusing generator equality, declaring both sides to be the same freshly
defined graphical process, or putting equality in a structure field would
not. This probability-theory bridge is substantial unimplemented work, not an
automatic consequence of the useful existing libraries. PREREG lines 121–127
correctly keep it mandatory.

### 6. Local nonexplosion does not imply that the learning front cannot escape

The factor-two incident energy convention and degree-three binary bounds give
the stated safe `12*b` increment bound, hence positive per-address envelopes.
Four vertex/direction labels per column with clock rate `4*rPlus` and thinning
probability `rate/rPlus` have the correct scaling. There is no volume-uniform
total physical noise rate: active finite prefixes have two positive addressed
rates per vertex. Terminal finite prefixes are an explicit exception because
their stopped process has zero subsequent physical moves.

For the learning front, a bound of `8*rPlus` is plausible because the unique
hot square has four vertices and two directions. But quoting that number is
not a stochastic domination proof for a moving random frontier. Alternatively,
the two-center slab barriers can bound front travel: the front cannot accept
the mask whose two columns are both inactive, once predecessor acceptance
has established its nonalignment. Each enclosed slab has finitely many
proposal events, and finitely many slabs cover a finite horizon. The invariant
and this no-escape argument must be established together without assuming the
front remains finite in order to prove that it remains finite.

### 7. Convergence needs two errors and the correct path topology

Boundary stabilization of the local update cannot alone handle the globally
absorbing terminal condition at finite budget `m`. A proof must separately
bound/avoid boundary influence and show that the terminal event becomes
irrelevant on each fixed horizon. Restricting an infinite initial state gives
the intended finite initial states; arbitrary unrelated finite initial phases
would not converge to that law.

Finite ancestor sets and local finiteness can yield eventual equality on
every finite coordinate/time window. In the countable product of finite
alphabets, this is compatible with cadlag paths even though global event times
are dense. One must prove coordinate measurability, compatible slab iteration,
local right-continuity/left limits and same-noise uniqueness, then the cylinder
probability consequence. These conclusions cannot be assumed via a supplied
`limitLaw`, `Consistent`, `FiniteInfluence` or `Cadlag` field. The capstone's
conjunction must refer to the same constructed law and same actual learner.

### 8. Positive two-write probability must require only finite silence

The exact Phase50 witness supplies two supported moves: reverse the first
vertex in column zero, then forward the first vertex in column one
(`TwoSquareLocalLearning.lean:60–117`). A plausible positive-probability event
under the new law asks for those ordered labeled proposals, small enough
thinning marks, no other proposals in columns zero/one over the chosen slab,
and inactivity of columns two/three as a barrier. Arbitrarily distant clocks
remain unrestricted. The uniform positive lower rate supplies a positive
mark interval. This gives a concrete finite-cylinder route to actual phase
motion and two nonzero CLR writes; it is not yet a formal probability proof.

Demanding silence at every other column of the infinite ladder would give
probability zero and fail the nonvacuity control. A deterministic chosen path
with no clock-law calculation would also fail. Frozen-actuator and terminal
controls must be comparisons with these actual coupling changes, not only
names of alternative models.

## Instrument and required-theorem crosswalk

The audit has exactly 24 distinct required names in four owner groups. The
following binds their intended meaning to the prose obligations; theorem
names are not themselves specifications.

| Owner module (under `Foundation.Rung0`) | Required names and obligations |
|---|---|
| `SquareChainLocalLearning` (7) | `finiteSquare_prefix_geometry`: real positive-volume ladder prefixes and m=2 physical identification. `binary_hot_iff_ready`: exact original threshold/readout equivalence. `incidentHot_unique`: local selector is single-valued. `actualLocalUpdate_binary`: total literal actuator remains binary. `localUpdate_finiteLaw_equiv`: physical projection of original active sharp-good advance. `localRates_finiteLaw_equiv_and_bounds`: exact raw rates, finite footprint and per-address envelopes. `ambient_locality_controls`: distant-hot and already-aligned obstructions. |
| `CountableMarkedLocalClocks` (5) | `clockMeasure_probability`: explicit count/time/mark law. `markedClock_independentIncrements`: actual Poisson counts and independent increments for arbitrary disjoint intervals, with mark independence. `markedClock_localFinite`: finite events per finite region/horizon. `markedClock_noTies`: full-measure absence of coincidences. `finiteClock_thinningLaw`: exact finite marked-clock/thinning law, not only a formal rate ratio. |
| `FiniteRangeLineGraphicalProcess` (5) | `barriers_unbounded_ae`: barriers derived under the constructed law. `finiteReplay_barrier_consistent`: actual chronological noninterference, including the hostile crossing control. `graphicalProcess_measurable_cadlag`: measurable all-time construction and product cadlag paths. `graphicalProcess_local_unique`: same-clock/mark/initial-state uniqueness. `finiteVolume_eventually_agree`: proved finite-window agreement or the contract's sufficient mismatch bound, with finite influence discharged for the concrete clock law. |
| `SquareChainInfiniteVolume` (7) | `infiniteFront_sharpGood_invariant`: actual process preserves the one-front domain. `infiniteFront_finiteWrites`: no finite-time front escape. `finiteStoppedLaw_agreement`: exact original stopped raw physical path-law identity after projection. `finiteStoppedLaw_cylinder_convergence`: original finite-law cylinder probabilities converge. `infiniteTwoWriteCylinder_positive`: same-law positive motion and two writes. `infiniteVolume_boundary_controls`: frozen actuator, finite terminal/vanishing-stop error and nonuniform global noise controls not already bundled above. `squareChain_phase51_capstone`: all mandatory clauses for one actual construction, with the stated claim ceiling. |

The all-owned audit is materially stronger than checking the capstone alone.
At lines 51–56 it verifies exact defining-module ownership and `.thmInfo` for
each required name; a declaration owned solely by another module, or a
definition rather than a theorem with that name, does not satisfy that test.
At lines 58–66 it visits every owned constant, rejects owned axiom declarations,
and checks every collected transitive axiom against `propext`,
`Classical.choice`, `Quot.sound`. Thus a `sorryAx`, a hidden extra axiom in a
helper, or a proof dependency with a non-allowlisted axiom cannot be hidden by
leaving that helper out of the required list. The hard-coded allowlist matches
the currently committed `AXIOM_ALLOWLIST.txt`.

The checker is nevertheless **not a semantic theorem-statement checker**.
Twenty-four theorems of `True`, or conclusions restated as hypotheses, could
have the right owners and allowed axioms. The frozen prose prohibitions and
later independent exact-source attack therefore remain essential acceptance
gates. The audit also does not itself enforce the one-NodeMeta/one-umbrella-import
delta, source immutability, invocation census, authoring time limit or scope
ceiling. Those must be checked from source/diff, chronology and retained logs.
This is a disclosed division of duties, not permission to advertise the audit
alone as full Phase51 certification.

The shell instrument uses fail-fast shell settings and explicitly builds all
four modules before running their audit. Its two Lake invocations both count
against the frozen compiler/build/audit budget; the final build/audit do not
receive free retries. Static shell syntax passed. The instrument has not been
compiled or executed in this review, so toolchain compatibility and runtime
behavior remain unverified. Trusted `.olean` imports (`trustLevel := 1024`),
the ordinary compiler/runtime, environment/search paths and caches are not
hermetically authenticated by `--rehash --no-cache`. Meta-level audit execution
is not an additional logical axiom, but neither is it a host-integrity proof.
No trust boundary is silently upgraded here.

## Disposition and stop conditions

There is **no fatal blocker to attempting source authoring under the unchanged
contract**. The construction is mathematically coherent, the prescribed
barrier has the necessary footprint, the positive control can be local, the
24 owner-bound obligations cover the full milestone, and the contract forbids
the principal circular shortcuts. Formal feasibility within 240 minutes is
not established; the finite raw-law and marked-clock bridges are particularly
large obligations. Difficulty or budget exhaustion would be incomplete
authoring, not a refutation and not a narrower success renamed Phase51.

The exact authoring WorkSpec must be registered and the lawful author lease
obtained before compiler diagnostics. The single attempt's 240-minute clock
starts at its first source-authoring action, not this preparation/review; its
140-invocation limit includes focused builds and audits. No source exists and
no compiler invocation was consumed by this review. Every failure, timestamp,
invocation and checkpoint must be retained. Existing Phase49/IV03/IV04/IV05 and
Phase50 work remain untouched and cannot be resumed under this permission.

This report authorizes neither source adoption nor a qualification run. The
later exact-source attack must return FATAL for any missing mandatory clause,
incorrect local/finite law, non-Poisson construction, unproved finite influence,
front escape, circular convergence assumption, zero-probability positive
control, forbidden axiom/proof escape or weakened theorem. The prescribed
bounded correction/recheck and separate adoption/qualifier/Review/Decision
boundaries remain unchanged. No architecture, integration, rung, infinite-task
learning, thermodynamic learning quality or device/runtime credit is granted.
