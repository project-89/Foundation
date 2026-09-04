# Phase51 independent exact-source review

## Verdict and authority

**PASS** for the complete original Phase51 source contract and its mandatory
frozen developer verification, at the explicit claim and trust ceiling below.
No fatal mathematical or semantic contract defect was found. No proof
correction or corrected recheck was requested by this referee. This is the one
independent exact-source attack, not a second authoring attempt, a canonical
software Review, a terminal Decision, a qualification run, or source adoption.

The required referee instruction was: **“a review that finds nothing is a
FAILED review.”** This review remained capable of FATAL. The concrete attacks,
counterexample boundaries, verification failure, timeout, and provenance limits
below are part of the verdict, not optional footnotes to an empty acceptance.
They do not warrant inventing a mathematical defect where the frozen source
actually discharges the obligation.

- Referee actor: `fresh-lm-core-contract-referee`; role: `referee`.
- Fresh native session: `20260904T002258Z-fresh-lm-core-contract-referee-6c260bd8`.
- Sole write lease: `experiments/lm_core/formalization/phase51_infinite_volume/EXACT_SOURCE_REVIEW.md`.
- Report-custody starting commit: `bb6be12f7178a0a0986dff915b0067cec26bdf3c`.
- Its tree: `8c885b4b48c8500e2431457ccb0dd8f39e4260b8`.

The source-semantic inspection was completed before this report lease opened;
the report was held in memory while the mandatory final audit ran and while
the author retained write custody. Authoring Work withdrawal and the builder's
COMPLETE handoff preceded this fresh session. This session preserves the
already completed independent attack; it does not reopen source authoring.

The referee read the governing repository/research instructions, frozen
PREREG and prior INSTRUMENT_REVIEW, all 24 required theorem statements and their
load-bearing definitions/proof connections, and relevant unchanged finite
learner and probability library code. Read-only source, diff, hash, inventory,
and completed-log checks were used. The referee did not run Lean, Lake,
`check.sh`, tests, a qualifier, or an adoption gate, and did not edit proof
source, instruments, packets, old Phase49/IV03/IV04/IV05 work, or main.

## Exact reviewed source and instruments

Final proof-source commit: `ab7f243c09bbbe74cb338ecebf64e51ac8e02827`.
Whole tree: `bbdc25baab846571432e71677282cf45cc5d75b1`.
Foundation subtree: `960c426324c2e8c8c9bcbf074d962ac88ef1a4f6`.
The later `8262d6d7fd81eb61e5eb7d78c2fefe2618f6110e` checkpoint adds result/log
evidence, not proof changes. Source hashes were independently read back after
the final combined check finished.

In the rest of this report M1–M4 mean the four files under
`Foundation/Rung0_Substrate/` named in this table. Line references bind these
exact bytes, not a later source revision.

| Source | Bytes | SHA-256 |
|---|---:|---|
| M1 `SquareChainLocalLearning.lean` | 80125 | `effc55a10b66f0dc52d7ceb96b0f5cfccaccd479ff3f85a5f3e808ca12dc36b9` |
| M2 `CountableMarkedLocalClocks.lean` | 212300 | `40e2b2279395ad4b52c953bb3dad98fecb04667d5f17a6b9619c0fb40d64efc4` |
| M3 `FiniteRangeLineGraphicalProcess.lean` | 80933 | `1afd38cf01e55fd7819b40b5956d04d012373b570f230f6527371b130249d745` |
| M4 `SquareChainInfiniteVolume.lean` | 164157 | `6afffbf90f80e32a2e4460cd284a5a263621c3c81e1c54d40856c4ae5639c1a5` |
| `Foundation.lean` | 11904 | `a4b0b1c7724ff8b061313d71d1af63bb5c618e4bd690ed49ce4cb3ee9be0cf1f` |

Relative to the pre-proof reviewed state, the Foundation changes are exactly
the four new owner modules and one umbrella import. Old finite learner source
and the frozen preregistration/instruments remain unchanged. M4 contains one
capstone NodeMeta at line 2734 and its explicit scope string at line 2739.

| Frozen evidence | SHA-256 |
|---|---|
| `PREREG.md` | `2b5df06e903ec04497c18532c8c153ce057b7b876b3d5b28f700851b5b2618b2` |
| `INSTRUMENT_REVIEW.md` | `a34a88c55bc24f8076d1dadef38de093c3fe32b5d4306474a038ba273a89fe75` |
| `authoring_manifest.json` | `f90d070722cdfb80169f4152a0aeed0aa65ef480aab84460afe6ba0b583a6df5` |
| `check.sh` | `5fb00c29b20d13c827c47be34d888f672efdbd3002692ef3da7a11082cd4d614` |
| `axiom_audit.lean` | `49cabfc6dc1b6a193fdaf8285fd38e872d756eb2992ab3859e3b69af561dcff9` |

The prior pre-proof report bound commit
`87f4aeacb312dce3948a5702020a04d0cfe4d793` and tree
`4d87df7fdd402b471530ebe84840c7df8d8e4862`. Its PASS permitted an attempt;
it was not used as a substitute for this proof-source review.

## Completed verification and actual failures

Invocation 074 ran the unchanged combined four-module checker with cost two
at the final source commit. Its record says start
`2026-09-03T23:54:50.081751+00:00`, end
`2026-09-04T00:13:52.100095+00:00`, status `finished`, exit 0.
The end is before the frozen `2026-09-04T00:16:45Z` hard deadline. The referee
read the raw final lines, not merely an author's success summary:

```text
Build completed successfully (8611 jobs).
PHASE51_MODULE_1_AXIOM_AUDIT_OK theorems=281 forbidden=0 required=7
PHASE51_MODULE_2_AXIOM_AUDIT_OK theorems=458 forbidden=0 required=5
PHASE51_MODULE_3_AXIOM_AUDIT_OK theorems=164 forbidden=0 required=5
PHASE51_MODULE_4_AXIOM_AUDIT_OK theorems=407 forbidden=0 required=7
PHASE51_INFINITE_VOLUME_AUTHORING_CHECK_OK modules=4 required=24
```

The inventory totals 1,310 owned theorems. The frozen audit scans **all owned
declarations**, not only those theorems or the 24 required names. It verifies
required declaration ownership and theorem kind, rejects new owned axioms,
and checks each owned declaration's transitive axioms against exactly
`propext`, `Classical.choice`, and `Quot.sound`.

- `invocations/074/raw.log` SHA-256:
  `048923c344084db14468452f16a8547bca3c7478c5761b13d5db9b1764d375f3`.
- `invocations/074/record.json` SHA-256:
  `db95c61eb845665175becbe3bb2221becf02f17463fd83ced8bd113fe5163a7e`.

There are three material limitations in the verification history:

1. **072 failed.** This was a developer combined-check failure, not a canonical
   qualification failure. The new metadata declaration used unqualified
   `NodeMeta`. The exact diff from
   `3c4256d112f65ddf3c6611a4b2d257b8db9a26fc` to the final freeze changes only
   M4 line 2734 to `Foundation.Meta.NodeMeta`; no theorem type or proof body
   changes. The failed record remains preserved. Its correction was explicitly
   disclosed during this same attack, not silently substituted or billed as a
   reviewer-requested corrected recheck.
2. **076 did not establish whole-umbrella success.** This supplementary
   `build Foundation` started at `2026-09-04T00:14:02.671537+00:00` and was
   stopped at the original deadline: status `timed_out`, end
   `2026-09-04T00:16:45.039547+00:00`, exit -9, elapsed 162.36116766743362
   seconds. Its input hashes match the reviewed freeze. No umbrella completion
   is inferred from its partial progress. PREREG lines 179–184 require the
   final combined build and all-owned audit within budget; they do not add a
   separate authoring umbrella success clause. Thus 074 discharges the
   mandatory frozen verification, while whole-umbrella compatibility remains
   unaccepted and must be handled by the later authorized source-adoption
   gate. This is not permission for an authoring extension or retry.
3. **Invocation 9 is not exact-source certification.** AUTHORING_LOG lines
   38–49 disclose an in-flight draft edit and uncertainty about when Lake read
   that source. That failed invocation's input snapshot and failure remain;
   no final claim relies on it or earlier overlapping draft iterations. The
   final 074 certificate is bound to the independently checked frozen hashes.

The author result reports charged use 76/140, one original 240-minute attempt,
and no reset. This source-semantic review is not a separate full historical
budget or coordination-state audit. It directly verifies the final mandatory
run's timestamps, outcome, source binding, and retained material caveats.

## Concrete semantic attacks and findings

### 1. A toy index system or altered actuator would not suffice

M1 lines 21–29 define actual half-line ladder edge endpoints: rung `3j` and
two rails `3j+1`, `3j+2`; a square mask has four edges. The finite prefix
geometry and original two-square specialization at line 209 are real finite
`ChainGeometry` witnesses, not a graph name attached to an unrelated process.
The two phase coordinates, rung bit and two outgoing rail bits in ColumnState
(line 322) give the required degree-three square chain, with its natural
one-sided boundary. Positive finite sizes are explicit; the impossible empty
edge-cover case `m=0` is not quietly claimed.

The bit predicate is tied to the original residual threshold by
`binary_hot_iff_ready` (261). More importantly, `observedEdgeEuler` and
`observedMaskEuler` (350, 356) use the literal scalar `clrDrift1`, cycle radius,
cosine, and current coupling in the four-edge fold. `actualLocalUpdate_binary`
(500) and `actualPhysicalUpdate_intertwines` (728) prove binary closure and
the physical encoding; they do not replace the actuator by a hand-authored
front counter or clip arbitrary results into bits.

**Finding/limit:** this is the stated binary q=4, one-front sufficient domain,
not a minimal classification of all states or a continuous-oscillator theorem.

### 2. Locality fails for the old ambient selector, and must stay failed

`localSelected` (M1:477) reads the two incident masks and obtains uniqueness
from the shared rung's incompatible readiness requirements (375). The local
law does not inspect the history count or a selected-task table. The bridge
at 1334 is to unchanged original `advance`, policy, phases and couplings on
active `GadgetSharpGood` states. Its domain restriction is essential.

The distant-hot control (1448 onward, packaged at 1550) changes a remote
edge/column outside the radius-one observation window, changes the old finite
global selector, and leaves the local selection/update unchanged. The original
already-aligned outside-support control is also retained, including positive
old policy mass and failure of the marked-write assertion. M4:2668 states
that original control rather than replacing it by a new definition.

**Finding/limit:** extrapolating the agreement theorem to arbitrary ambient
states is false. The controls are load-bearing counterexamples, not omitted
exceptions. The concrete distant witness does not itself claim a quantified
arbitrary-distance counterexample family.

### 3. A normalized global row is not an infinite raw-rate construction

The ordered-pair energy increment and finite incident increment bridge
(M1:593, 600) preserve the original factor of two. Bounds at 621 and 877 and
the raw-rate equality at 1410 are positive per-address bounds independent of
volume. The actual right-boundary rate is truncated as the original finite
graph demands; interior rates become the infinite local rates.

M4:29 uses the old gadget rates, with exactly the original terminal stop.
M4:49 sums collisions of original proposals into original `advance` targets;
`squareRateSystem` at 106 is the actual finite stopped RateSystem. Column
intensity is four times the upper per-address bound (366), with four uniform
labels and thinning marks, not one unit-rate normalized infinite row.

**Finding/limit:** the active finite raw exit-rate lower bound (M4:2561) grows
with the number of columns; `no_uniform_total_noise_clock` (2595) rules out a
uniform global noise bound. Local finiteness must not be advertised as a
globally finite count of all noise proposals.

### 4. Independent slab counts alone would be a fake Poisson process

M2:24–64 constructs a countable product over column/slab cells of genuine
Poisson counts and independent infinite time/label/thinning reservoirs. The
reservoir marks use the stated uniform time interval, four labels and unit
thinning interval. Probability, no ties and local finiteness at 66, 228, 253
refer to this measure, not to supplied abstract clock assumptions.

The decisive additional bridge is `actualClockWindowWord_law` (3288): the
literal sorted active clock word in a rectangular finite window has the full
Poisson count/ordered uniform time/independent payload law. It is derived
through count mixtures, split/collation algebra and actual active reservoirs.
The general time-partition factorization and required theorem at 3524 allow
strictly increasing cuts not aligned to slab boundaries. Thus intervals
crossing slab boundaries are covered. The spatially shifted theorem at 3585
really is a spatial shift; the report does not relabel it as time stationarity.
Any finite nonnegative disjoint interval family can be placed in a larger
such partition by including gap and end intervals and then projecting.

**Finding/limit:** the capstone's partition clause states the product count
law, while its full marked-window law and the proved splitting results carry
the marked-time content. Neither “iid slabs” alone nor an abstract clock-only
infinite process would discharge this obligation. Those shortcuts are not
what the source proves.

### 5. The two-center barrier must block actual writes, not just centers

M3's RadiusOneRule (24) assumes only the actual read footprint and unchanged
outside-write footprint. M1 establishes these properties for the concrete
physical rule. The consistency proof (M3:102) accounts for centers writing
their neighbors. Two consecutive inactive centers are needed to separate
the left and right write footprints; a single inactive center would not give
the same separation.

`barriers_unbounded_ae` (204), and the stronger common-barrier result (282),
derive arbitrarily distant silent pairs from disjoint-pair independence and
positive silence probability. The stronger pair is quiet through all slabs
up to the requested horizon. This is enough for finite chronological replay
and iteration on arbitrarily long finite horizons. It is not a postulated
finite-ancestor event. Forced crossing is separately contradicted by the
actual radius-one footprint control (M4:2544).

**Finding/limit:** inactive centers and inactive edges are not interchangeable.
The proof's two-center/common-horizon geometry is essential, not decorative.

### 6. Existence and uniqueness cannot be supplied as success predicates

GoodClocks (M3:516) consists of reservoir support, no ties and unbounded common
barriers; `goodClocks_ae` (521) proves it under the explicit clock measure.
The selected finite boundary (550) is measurable, and `graphicalProcess`
(578) is finite chronological replay at that boundary. Equality with any
enclosing barrier (672) removes dependence on the chosen representation.

`LocalClockSolution` (876) is intrinsic: initial value, constancy when no
touching ring occurs, and the actual update at rings with a quiet preceding
footprint. It does not say “equals graphicalProcess” or assume finite-volume
convergence. Existence is proved at 1218 and uniqueness at 1293 by replay
consistency. Joint measurability and actual product-topology right continuity
and left limits are established at 740, 792 onward and 845. This is genuine
cadlag content, not a predicate given that name without topological meaning.

**Finding/limit:** a boundary chosen using future clock data is a representation
device, not a future-dependent update rule; the intrinsic equations and
uniqueness are what justify that distinction. No separate general strong
Markov, all-graph Harris construction, or stochastic-flow theorem is claimed.

### 7. An invariant plus infinitely many distant proposals is not explosion

M4:414 and 454 prove the concrete update preserves GoodAt and moves the front
by at most one; advancement is tied to an incident center. The quiet-word
argument (464), global field anchor (649), and finite front bound (665) yield
the almost-sure all-time invariant at 685. They are derived from the same
clocks and actual binary CLR update, not assumed from an exit-rate slogan.

The finite-writes theorem (698) supplies a finite set of actual ring times
controlling changes of the whole coupling field on each bounded horizon.
The capstone explicitly extracts that statement. Local phase paths may still
be driven by unboundedly many proposals over the entire infinite graph.

**Finding/limit:** finite accepted-front motion and finite learning writes
are compatible with infinite total spatial noise. They do not prove eventual
completion of infinitely many tasks, learning quality, or a finite global
noise process.

### 8. Generator equality or a relabeled graphical law would be inadequate

This was the largest pre-proof risk. `finiteRawPhysicalPathLaw` (M4:174) is
defined independently using the unchanged library `seededJumpMeasure` of the
actual finite RateSystem, its `stateAt`, and physical projection, on the
entire real-time physical path space. It is not defined as the graphical
pushforward that the theorem later compares to it.

M2's first-accepted block law (1312) derives the accepted successor,
exponential holding variable and fresh independent tail from the genuine
Poisson/mark construction. Its consumption sequence law (around 2074)
identifies the old seeded law through finite joint prefixes. The abstract
block assumptions are not left in the capstone: M4 proves the concrete raw
active-block law (787), consumption law (860), and accepted-sequence identity
(876) for the original rates, collisions and destinations. Terminal padding
only supplies unused latent seeds; the physical terminal holding remains
infinite. Positivity/success needed for this bridge is proved, not supplied.

M4:1283 identifies proposal replay with the original seeded `stateAt` for all
real times. The actual finite clock-window law is compared to the derived
renewal/mark law, and finite-query identities are promoted to full path-law
equality by `pathLaw_eq_of_finite_queries` (2387) and
`finiteRawClockPath_law` (2403). The required physical identity at 2413 is
therefore much stronger than generator equality. No reversibility of the
adaptive joint learner is silently assumed from the reversible finite-word
library APIs; clock-only reusable results do not stand in for this new bridge.

**Finding/limit:** the all-time law is on the coordinate/evaluation measurable
path space, with cadlag paths separately proved almost surely. This is not a
new Skorokhod-space tightness theorem. Physical law agreement does not erase
or identify the old finite terminal history with infinite history.

### 9. Padding must not manufacture finite-volume physical agreement

The finite lift (M4:1418–1428) includes padding and a comparison field outside
the finite state. Padding alone would make a convergence theorem suspect.
The concrete step coupling at 1617 uses the genuine finite boundary rates,
old `advance`, and old terminal budget. The actual finite clock process is
defined at 1729. Eventual agreement (1829) proves, for any observed finite
window and horizon, an enclosing boundary such that all larger volumes agree
throughout the horizon and remain strictly below their terminal budget.
Thus boundary and terminal-stop effects both vanish in the observation.

`finiteRawLift_physicalProjection_coordinates` (1905) proves that every real
finite phase vertex and coupling edge of an adapted raw state equals the
decoded original physical projection. The cylinder laws (2444) are defined
using the old seeded finite `stateAt`, not graphical approximations renamed
as old laws. The probability convergence at 2472 uses same-clock almost-sure
eventual agreement and the actual law identity.

**Finding/limit:** arbitrary padded coordinates at small volumes are not
claimed to be original physical coordinates. The exact-coordinate bridge,
adapted-state preservation, and eventual interior inclusion are essential.
There is no assertion of full raw-history or arbitrary global observable
convergence.

### 10. A positive event must move phases and write twice without silencing infinity

The witness has initial phases with vertex 0 equal to 1 and vertex 2 equal
to 0 (M4:2197). `twoWriteClockEvent` (2031) constrains only the four cells
`(0,0)`, `(1,0)`, `(2,0)`, `(3,0)`: one desired proposal in each of columns 0
and 1 in ordered half-slabs, and zero proposals in columns 2 and 3. All
outside clocks are unrestricted. Its exact mass and positivity are proved
at 2041 and 2134; no impossible all-infinite-clocks-silent event is used.

Literal finite updates (1406, 1411), the common-clock barrier, and replay give
the infinite witness fields and phases (2155, 2171). The five-conjunct cylinder
at 2204 observes the first changed edge, the second edge before and after its
later write, and phase values 0 and 1 at the two moved vertices. Positivity at
2227 is under the same infinite physical law as the construction. Phase motion
is explicit again at 2601, not merely inferred from an event's name.

**Finding/limit:** the event demonstrates two genuine learning writes and phase
motion with positive probability. It does not establish almost-sure infinite
learning success. The frozen-actuator control (2515–2527) genuinely excludes
the changed coupling observations; the forced-barrier and unbounded-noise
controls are also connected to actual definitions in the boundary bundle.

## All 24 required owner-bound obligations

The table names each required theorem within its owner's namespace. Owner
identity/theorem kind is additionally checked by the frozen audit; the
semantic interpretation is the referee's source inspection above.

| Owner | Required theorem | Line | Inspected obligation |
|---|---|---:|---|
| M1 | `finiteSquare_prefix_geometry` | 209 | Positive finite square prefixes and original two-square geometry |
| M1 | `binary_hot_iff_ready` | 261 | Original residual hotness equals the binary readiness predicate |
| M1 | `incidentHot_unique` | 375 | At most one incident ready mask |
| M1 | `actualLocalUpdate_binary` | 500 | Literal observed CLR update preserves binary couplings |
| M1 | `localUpdate_finiteLaw_equiv` | 1334 | Original finite physical update on sharp-good active states |
| M1 | `localRates_finiteLaw_equiv_and_bounds` | 1410 | Original local raw rates and uniform per-address bounds |
| M1 | `ambient_locality_controls` | 1550 | Distant-hot and original outside-support failures retained |
| M2 | `clockMeasure_probability` | 66 | Actual countable marked-clock probability measure |
| M2 | `markedClock_independentIncrements` | 3524 | Arbitrary finite time cuts, including cross-slab intervals |
| M2 | `markedClock_localFinite` | 253 | Actual finite-window active-ring finiteness |
| M2 | `markedClock_noTies` | 228 | Almost-sure absence of translated clock-time ties |
| M2 | `finiteClock_thinningLaw` | 3639 | Derived finite accepted-clock/renewal law, concretely instantiated in M4 |
| M3 | `barriers_unbounded_ae` | 204 | Derived arbitrarily distant inactive pairs |
| M3 | `finiteReplay_barrier_consistent` | 102 | Exact radius-one chronological replay consistency |
| M3 | `graphicalProcess_measurable_cadlag` | 845 | Measurability and genuine cadlag property |
| M3 | `graphicalProcess_local_unique` | 1293 | Uniqueness for intrinsic local-clock equations |
| M3 | `finiteVolume_eventually_agree` | 688 | Same-clock eventual finite-window all-time agreement |
| M4 | `infiniteFront_sharpGood_invariant` | 685 | Almost-sure actual one-front invariant and horizon bound |
| M4 | `infiniteFront_finiteWrites` | 698 | Finite actual ring-time certificate for all coupling writes per horizon |
| M4 | `finiteStoppedLaw_agreement` | 2413 | Literal old stopped finite all-time physical path law |
| M4 | `finiteStoppedLaw_cylinder_convergence` | 2472 | Old finite cylinder probabilities converge to the infinite law |
| M4 | `infiniteTwoWriteCylinder_positive` | 2227 | Same-law positive two-write and phase-motion witness |
| M4 | `infiniteVolume_boundary_controls` | 2631 | Frozen actuator, stop/boundary, total-noise and footprint controls |
| M4 | `squareChain_phase51_capstone` | 2679 | Complete assembled result with only the stated initial good-domain premise |

The capstone assumes an initial PhysicalState and `GoodAt 0 initial`; it does
not assume a process, Poisson identity, finite influence, uniqueness, finite
law identification or convergence. Its conjunction includes the intrinsic
local solution, cadlag and uniqueness, actual local ring finiteness, bounded
front and finitely many whole-field changes per horizon, the original finite
physical path law, cylinder limit, positive witness, hostile controls, full
marked-window/partition laws, and the genuine finite physical-coordinate
bridge. Generic useful success interfaces in support modules are discharged
before this theorem; their mere existence is not the basis of this PASS.

## Trust ceiling and downstream boundary

The source scan found no literal `sorry`, `admit`, new `axiom`, `unsafe`,
`extern`, `native_decide`, or kernel/trust-option proof escape in the four
owned modules. More importantly, the unchanged all-owned audit completed and
reported zero forbidden transitive axioms. Literal scanning alone would not
have been an adequate audit.

This remains ordinary local Lean/toolchain/dependency-cache trust. The frozen
audit imports compiled modules with `trustLevel := 1024`; its host-side unsafe
IO runner is an instrument, not a new mathematical axiom in the four modules.
It checks compiled ownership and transitive axiom use, not hermetic provenance
or semantic adequacy. Rehash/no-cache flags do not turn the build into an
independently rebuilt clean-room certificate. The referee did not independently
execute or reconstruct the compiler. No stronger reproducibility claim is made.

The complete original Phase51 source claim is accepted only for the stated
q=4 half-line square chain, binary couplings and sufficient single-front
sharp-good domain. No all-ambient/all-topology locality, globally finite noise,
normalized-row projectivity, almost-sure completion, infinite-task learning
quality, thermodynamic/export/efficiency, continuous-device/runtime,
architecture/integration, or rung credit follows.

**Disposition:** the exact frozen candidate may proceed to the separately
authorized currentness/compatibility and source-adoption process. Whole-umbrella
acceptance remains unproved by authoring invocation 076, and the later gate must
cover it. Canonical qualification, software Review and distinct terminal
Decision remain separate future acts. This report authorizes no source
extension, hidden retry, new parallel attempt, qualification, publication of
such objects, or movement of main. There are no requested proof edits and no
unused semantic correction being held back.
