# Cue retrieval V1.3 launch preparation — BLOCKED before execution

Inspected main: `a9be0b619ee46ae2572164fbdc09bfc6dee1f81a`, tree
`19f84d0771e3e42c19c0ff1ab5b5a7d843c50b51`.
Architecture assignment: unassigned. No scientific execution or credit.

The user's requested next experiment is the existing cue-based retrieval V1.3
successor, not another A/restart/B experiment and not native-clock integration.
The V1.2 scientific negative and the earlier positive addressed EP experiment
remain unchanged. Scheduler and finite-runtime-bridge work are not imported.

## Blocking scientific review finding

Independent source-readiness reviewer `cue_v13_source_review` found a learned-
specificity counterexample in the inherited `transport_summary` function.
Both comparison advantages use:

`1 - learned_error / max(comparison_error, 1e-15)`.

If learned, no-cue, and untrained errors are all zero, the score is 1 rather
than a tie, and the learned entry/retention subgates pass when correctness and
release receipts are otherwise valid. Equal errors of 1e-16 score 0.9; equal
errors of 7e-16 score approximately 0.3 and also pass the threshold.
This is a pure gate counterexample, not a sampled experiment or proof that a
complete governed result would pass every other gate. It must not be used to
rewrite any prior scientific result without a separate evidence audit.

The defect is in `nursery_cue_association_frontier_v1/model.py`, inherited by
V1.2 and aliased directly by V1.3. V1.3 explicitly freezes those learned gates
while changing only the oracle gate. Do not silently repair it under the
same frozen V1.3 identity, lower thresholds, convert scientific seeds, or run
the assay before the contract defect has an explicit versioned disposition.

## Operational prerequisites (not scientific findings)

- The registrar's `SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS` lacks V1.3. This
  means scientific completion support is false; it is not itself a claim that
  manifest parsing or registration is impossible.
- The result publisher's `PROTOCOL_ADAPTERS` lacks a V1.3 validator binding.
  The analogous V1.2 adapter exists, but its authority is not V1.3 authority.
- V1.3's frozen source-only checker explicitly requires its protocol to remain
  absent from the supported set. A later activation must be separately scoped
  and reviewed, preserving that source-only introduction rather than falsifying
  its chronology or bypassing its check.
- No V1.3 scientific WorkSpec was found in current-main research manifests or
  WorkSpec objects. No registration, scientific lease, run, or result exists
  from this preparation.

## Draft manifest, deliberately not registered

`scientific_manifest.DRAFT.json` names the existing command, exact new output
and claim paths, fresh V1.3 protocol identity, and the eight inherited V1.2
dependencies. It is a planning artifact only. It has no future V1.3 activation
Decision dependency because no such Decision was identified; no hash or
approval has been invented. It must NOT be registered or executed as-is.
It was not dry-compiled after the scientific counterexample was found.

## Smallest useful next action

Prepare a narrowly versioned learned-comparator amendment before new results:
exact equal-performance controls must never earn positive learned advantage;
below-resolution comparisons must not manufacture evidence. Independently
specify and test ties, both-zero inputs, tiny positive inputs, true positive
improvements, regressions, and aggregation before defining successor execution
authority. Preserve the successful absolute-oracle correction and unchanged
carrier/training dynamics where the amendment permits it.

Only after that review: enable the exact successor publisher route through one
separate scoped engineering qualification/activation, register the scientific
Work with actual dependency identities, satisfy its contract/prereg/software
Reviews, and let the distinct executor run the frozen cohort once. Do not
expand this into a general control-plane redesign.
