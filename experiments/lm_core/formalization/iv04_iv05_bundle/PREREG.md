# IV-04 / IV-05 two-pass preregistration

Frozen before new proof search on 2026-09-03. Status: proposed statements,
unproved until checked; this file is a contract, not a result.

## Lineage and the shared gate

The user requested the next phase and suggested bundling two passes before
merge. This is one new two-pass source bundle, not another Phase49 or IV03
attempt. Base is IV03's settled closure 500376d0c2f80c025725251585eced057bc433e0;
current main is f03e55a0035417b8f494d92c26c2c7d5e2372e9b.
Reuse IV03 Work lmw2-415d8faf8a9972810549c810dc81eff4,
WorkSpec bea29f5678e17538416f647cba44726ace70cec828d9c6c228215511c6208f61,
Decision f5a220d6540658afbc40b65880ddaf2dd60fcd054cf9e0d07afa088afe9e109b.
Its completed qualifier is not rerun. This continues
RSCH-cedfb96f93d96f6f09d6 toward original roadmap Phase51; labels IV04/IV05
do not close original Phase50 (non-star topology) or Phase51.

One branch-local native-compiled authoring WorkSpec freezes both passes before
proof search. One combined driver builds two named modules and emits a separate
axiom-audit marker for each. Following exact-source review, one shared outer
source-adoption gate may adopt both sources and IV03's held closure. Only then
register one exact-source canonical qualifier with the same two labeled checks:
one timeout, one operational attempt receipt, one Candidate, fresh independent
software Review and a distinct Decision. This is not unsupported grouped
multi-command sealing. Qualification and outer certification are different
boundaries. No second outer gate solely to merge the later qualification report;
hold that closure for a later bundle if appropriate.

## Pass IV04: supported finite-path sharp goodness

Carrier:
`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetSharpGood.lean`

Use the unchanged localJointLaw, policyAt, advance, physicalRates, task sequence,
field decoder and localVolumeAddressedUpdate. For B <= volume define
LocalVolumeSharpGood as LocalVolumeActualFieldAdapted AND
LocalVolumeActiveNonaligned. Prove:

1. Adaptedness is preserved by arbitrary policy-driven advance.
2. Canonical root means localVolumeRootState volume B (initialPhase volume),
   not arbitrary root phase. It is sharp-good, including zero volume/budget.
3. Sharp goodness is preserved by genuine cyclic nearest-neighbor moves;
   self and terminal boundaries are handled explicitly.
4. Finite lists of site-and-Bool addressed updates from that root remain
   sharp-good. Reachability here means that explicit deterministic supported
   proposal path, not a stochastic marginal, uniformized row, direct-jump row,
   or almost-sure theorem.
5. IV03's outside-core exact-history/core preservation therefore applies to
   those reachable states when B < r < volume.

Mandatory new named audited theorems:
- localVolumeActualFieldAdapted_advance
- localVolumeSharpGood_initial
- localVolumeSharpGood_advance_of_move
- localVolumeSharpGood_addressedPath
- localVolumeSharpGood_reachable_outsideCore
- localVolumeBudgetTwo_twoStep_regression
- localVolumeSharpGood_unsupportedProposal_counterexample
- localVolumeSharpGood_boundary_regression

Controls: B=2, r=3, volumes 4 and 5, first address (0,false), then (3,true).
Both physical rates are positive. First state has count 1, remains active and
nonaligned; second has count 2 and is terminal. At the intermediate state
site 7 (the halo endpoint) preserves history and strict core.
Budget 0 has stopped identity and budget 1 stops after the first accepted step.
For an initial B=2 volume=4 state, direct replacement by uniformQuarterPhase
is unsupported (zero physical rate), leaves count 0 yet aligns current task 0:
unrestricted arbitrary-nextPhase sharp-good closure must fail. Keep IV03's
already-aligned ambient and B=r controls in their original domain, not relabeled
as reachable obstructions. No target/hyperparameter search or empirical arms.

## Pass IV05: the raw count/core generator

Carrier:
`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCountCoreGeneratorCompatibility.lean`

Define a stopped all-destination phase-proposal pushforward operator:
sum over proposed phase y of the unchanged physical rate at the decoded field
times [F(advance(policyAt,s,y))-F(s)], with zero operator at terminal histories.
For count/core observables use Q_r(s)=(s.history.count, strictCore_r(s.phase)).
Bind that actual all-destination operator to the site/Bool addressed sum using
the existing sparse-support reindexing and advance_self. Do not relabel IV02's
phase-only operator as a joint/count generator.

For B < r < innerVolume <= outerVolume, equal counts, equal full halo phases,
and sharp goodness in both volumes, prove equality for every
F : Nat x CorePhase(r) -> Real. Rates are unnormalized and clocks unchanged.
Reduce outside-core terms using IV03 history/core preservation; reduce core
terms using IV02 raw-rate and IV03 successor-observation compatibility.
Derive a finite-address-path corollary which discharges sharp goodness via IV04
but retains equal-count/full-halo premises; it does not prove those premises
are preserved by a cross-volume coupling.

Mandatory new named audited theorems:
- localVolumeStoppedJointProposalGenerator_eq_addressed
- localVolumeCountCoreRawGenerator_compatible
- localVolumeCountCoreRawGenerator_reachable_compatible
- localVolumeCountCoreRawGenerator_phaseOnly
- localVolumeCountCoreRawGenerator_positive_regression
- localVolumeCountCoreRawGenerator_ambient_controls
- localVolumeCountCoreRawGenerator_terminal

Controls: IV03 B=1,r=2,volumes=3/4 canonical roots have equal STRICTLY POSITIVE
generator values for the nonconstant observable F(k,phase)=(k:Real); establish
the sum's positivity, not merely one positive rate. Phase-only specialization
recovers the existing stopped raw phase generator. Budget 0 is zero even when
the selector returns a task. Retain the aligned-source site7 and B=r=1 site3
witnesses as strictly positive offending count contributions with unchanged core.
Those are individual ambient terms, not pairwise aggregate-generator
inequality or reachable-path counterexamples.

## Budget, controls, and failure handling

One source-authoring session, maximum 150 wall-clock minutes from its first
source-authoring action, and maximum 50 focused Lean compiler/checker invocations
across both passes. Each Lake build or Lean audit command is one invocation.
All invocations and diagnostics, including failures, are preserved and numbered.
Planning, static inspection, native record validation, and administrative CLI
errors do not consume the Lean budget but are reported where material.
No theorem search through unregistered runner scripts, no hidden compiler runs.
A final combined successful check must be within this same development budget.
Source authoring stops at either bound; unmet frozen obligations are reported.
No silent theorem weakening, omitted controls, new dynamics or retrying a
canonical failed attempt. Ordinary independent review allows one attack and one
corrected recheck. Separate source/log review from canonical qualification.

The audit inspects every declaration owned by each new module, rejects new
axiom declarations and every transitive axiom except propext, Classical.choice,
Quot.sound, and requires the module-owned named theorems listed above.
No sorry/admit/new axioms, unsafe proof escape, old source edits, Foundation.lean
umbrella imports, NodeMeta or registry changes. The audit is ordinary Lean
compiled-cache trust, not hermetic reconstruction or byte-level olean attestation.
All original finite-rate/selection controls and dependencies remain unchanged.

## Ceiling and falsification

A supported premise-satisfying path losing sharp goodness or premise-satisfying
matched states with unequal raw count/core generators falsifies the corresponding
mathematical statement. Failed elaboration, kernel rejection, unmet control,
or budget exhaustion fails this attempt, not the statement itself.

Count is global bookkeeping, not a spatial phase cylinder. No stochastic
support/positive path-probability result is claimed here. No normalized kernel,
path-law/projective consistency, semigroup, cross-volume coupling, full-history
or field transport, local clock/Harris construction, nonexplosion, infinite-volume
existence/convergence, original roadmap milestone, empirical/runtime/device/
capability/integration/architecture/rung credit follows. All credit flags remain
false. The existing governance-fixture optimization branch is excluded.

## Preparation diagnostics

An initial session-start invocation included unsupported --json and was rejected
by argument parsing before any session or durable mutation. The corrected
session-start succeeded; this was not a proof search, gate, or run attempt.
