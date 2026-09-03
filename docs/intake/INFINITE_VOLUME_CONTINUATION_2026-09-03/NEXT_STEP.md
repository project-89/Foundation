# IV-03 — one-step count-plus-core restriction compatibility

Status: **inert scoping proposal; no proof or execution yet**.
Original roadmap owner: `RSCH-da622ed4f0e74fd717e3`, Phase51.
Optional execution alias: "Phase50 on the infinite-volume track". This is not
the original roadmap's Phase50 topology-generalization milestone.

## Question and object

Can the existing finite-volume learning update descend, for one step, to a
common record-count plus strict-core observation when physical volume and
record budget are separated?

Use the unchanged `localJointLaw`, `policyAt`, `localWriteAdmissible`, and
`advance`; do not install a stronger gate. Let the observation at radius `r` be

```text
Q_r(s) = (s.history.count, localVolumeCorePhaseRestrict s.phase).
```

This is descriptive notation, not prevalidated Lean syntax. The required
embedding proofs are explicit in the existing core-restriction function.
The count is global bookkeeping. **Q is not a spatial phase cylinder and does
not restrict full histories or coupling fields across volumes.**

## Proposed positive statement

Fix `B < r < innerVolume <= outerVolume`. Each state has record budget `B`.
Require equal history counts, `LocalVolumeActualFieldAdapted` in each volume,
and equal full radius-halo phase restrictions. For each active state, require
explicit nonalignment of its current task. Derive that task's identity from
the history count and the existing selector; do not assume selector or update
compatibility as a premise.

Prove these two parts of one one-step restriction statement:

1. Corresponding addressed nearest-neighbor moves at a common strict-core site,
   followed by the actual policy's unchanged `advance`, produce equal successor
   `Q_r` observations.
2. Any addressed move outside the strict core, **including the halo endpoint**,
   followed by that same update, preserves the exact history and the core phase
   restriction within its own volume.

Handle terminal states explicitly using the existing stopped update. Do not
assume that the active premise holds at a terminal state or silently identify
record budget with physical volume.

Why these premises are plausible, not a proof: for an active count `k`,
`k < B < r < volume` identifies task `k` through `actual_selection`. The
furthest selected-star role has site index `2*k+3`, which is strictly below
the core bound `2*r+1`. An outside-core move thus leaves that task's alignment
profile unchanged. Source nonalignment should make the destination fail the
existing write gate, allowing the existing inadmissible-update theorem to
preserve history. Matching core proposals should agree on that profile and
on the count increment. Every step still needs kernel verification.

## Mandatory positive and hostile controls

These are obligations to establish, not newly certified examples.

- **Non-vacuous positive:** instantiate `B=1`, `r=2`, inner volume `3`, outer
  volume `4` with an explicit active adapted, nonaligned matched pair. Exhibit
  a genuine positive-raw-rate core proposal that changes the observed phase,
  and a genuine positive-raw-rate outside-core proposal that leaves `Q_r`
  unchanged. Do not substitute the already-aligned zero-phase root for the
  nonaligned premise; verify the proposed phases directly.
- **Strict-buffer control:** relax `B < r` to `B=r=1` at volume `2`. Candidate
  witness: root history with uniform-quarter phase perturbed at halo site `3`,
  proposing the uniform-quarter phase. Establish adaptedness, activity,
  source nonalignment, positive raw rate, identical core restriction, and an
  accepted history-count increment. This tests the exact boundary excluded by
  the strict buffer.
- **Nonalignment control:** retain the strict buffer `B=1 < r=2 < volume=3`
  but drop source nonalignment. Candidate witness: root history with
  uniform-quarter phase perturbed at far-boundary site `7`, proposing the
  uniform-quarter phase. Establish that task zero is already aligned,
  the outside-core move has positive raw rate, the core is unchanged, and the
  unchanged gate nevertheless permits a count increment.
- **Terminal control:** include budget zero and show the actual update is
  stopped, even where policy evaluation still names a task. Reuse the existing
  Phase49 terminal-policy distinction rather than treating a positive
  budget-free raw rate as an executed terminal jump.

The two negative witnesses are ambient states. Do not claim they are reached
by the canonical learner. They test pointwise quotient claims under the named
premises; they establish neither aggregate cross-volume generator inequality
nor failure of a canonical reachable process.

## Existing ingredients and planned dependency boundary

The source-bound [crosswalk](crosswalk.json) contains the exact Decision and
WorkSpec digests. The proposed scientific dependencies for eventual executable
registration are:

- Phase49 V2 `lmw2-609c8bd5b3a43c02ddb77d80317550f8`, for the separated-budget
  carrier, adaptedness, strict core/halo restrictions and phase-generator fence.
- Phase47 sharp-good `lmw2-2a8d316a09bfb20113a1a81cfa43c2ed`, for the unchanged
  gate's source-nonalignment distinction and the existing diagonal ambient
  counterexample. This explicitly names that reused premise; it is also in the
  Phase49 transitive ancestry.

Phase48 is transitive through Phase49. Failed Phase49 V1 is preserved history,
not a successful dependency. These are **planned dependencies**, not a newly
published dependency graph or permission to run.

Read the existing declarations instead of reproving their unrelated layers:

- `DegreeThreeStarChain.lean`: concrete selected-star site geometry.
- `SizeParametricStarChainCLRWitness.lean`: `actual_selection`.
- `FiniteRecordBudgetAdaptiveProcess.lean`: actual/inadmissible/terminal
  update and history-count lemmas.
- `SizeParametricStarChainJointAdaptiveProcessLocal.lean`: actual local gate.
- `SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace.lean`:
  diagonal sharp-good and ambient-counterexample distinctions.
- `SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCylinderCompatibility.lean`:
  the separated-budget definitions and exact Phase49 ceiling.

## Future implementation and stop rule

Proposed single new carrier, **not created or authorized by this intake**:

`Foundation/Rung0_Substrate/SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility.lean`.

Before proof search, a separate WorkSpec must freeze the exact statement,
source-path authority, focused build/audit command, bounded attempt and axiom
budget. The proposed file is not currently covered merely because neighboring
files are leased. Register any required path aperture through the normal
workflow. Name an appropriate formal hypothesis before executable registration;
this intake deliberately supplies no borrowed empirical hypothesis link.

Use the existing axiom allowlist; no `sorry`, `admit`, new axioms or altered
old dynamics. If a positive clause or required witness fails, preserve the
failure and stop or return an explicitly narrowed counterexample result. Do
not change the gate, observation, buffer, null or target after failure to make
the task pass. Default to one independent formal/software review and at most
one correction/recheck under the ordinary research guide.

## Explicit exclusions

No reachable sharp-good closure or invariant propagation; no full-history or
coupling-field restriction across volumes; no general selector-locality
theorem; no aggregate raw/full-joint generator identity; no normalized row,
PMF, transition-kernel or path-law compatibility; no cross-budget theorem;
no local-clock/Harris construction, nonexplosion, infinite-volume existence or
convergence; no topology-generalization completion, runtime, device, scientific,
integration, NodeMeta, umbrella, registry or architecture-rung credit.

A future successful result would justify only these one-step statements and
their scoped controls. Further joint-state, reachable-law and process work
would still be necessary for the original infinite-volume milestone.
