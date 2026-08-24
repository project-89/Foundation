# Physical Nursery growth source-scope review

## Verdict

**PASS**, with no punches.

This is a bounded software review of packet scope only. It grants no source, theorem, Lean, build,
test, CI, scientific, physical-device, capability, integration, or architecture-rung credit.

## Exact lineage

- Work: `lmw2-2bc623bed1cbcee90acb593f67115c90`
- WorkSpec: `57d350a0afaf911915be16b2b62967c72eadc131a5bd77732d7d2f09b048c466`
- Candidate: `76b8f0c94043d67456e5c5a4fa44e32526828c6439f473cb74517087287d70ca`
- Candidate commit/tree: `882f612d0057fd90f5972a623db60e78a9a217d1` / `0adf4a175c6823bce2279e4f467fada3ebd5c5f6`
- Publication: `eb8073d4`
- Producer closeout: `88a6207b`
- Clean authority parent: `909bcb14e4694fe84dbe8fb3155521a7dd2325a0` / `0ab42ad025e0d4439d54a09de023f7f1f2fceff5`

The v2 object projection passes at `candidate_submitted`. Its sole blocker is the software Review
intentionally supplied here; dependency bindings are empty and merge state is clean.

## Candidate topology

The authority-parent to Candidate delta contains exactly two paths:

1. `program/packets/LM-CORE-RIG.json` — the scope-only mutation;
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-2bc623bed1cbcee90acb593f67115c90/AMEND_PHYSICAL_NURSERY_GROWTH_SOURCE_SCOPE.operational.json` — its focused receipt.

There are no source files, theorem files, imports, registries, generated views, hypothesis records,
manifests, control-plane schemas, or unrelated packet fields in the Candidate inventory.

## Exact ordered append

The preimage packet is canonical sorted JSON, 7,595 bytes, SHA-256
`1e7c8d4d9cb77a54a744f8504551c3093ee840ac95224a644af3e83cb5c2f587`.
The Candidate packet is canonical sorted JSON, 8,137 bytes, SHA-256
`f5eaba64487d75d3aefb092eeb8ce45b99000645a6ad9c403ccaff1f37028652`.

Every packet field other than `write_scope` is byte-semantically unchanged. The new `write_scope`
is exactly the old list followed by these eight previously absent paths, in this order:

1. `Foundation/Rung0_Substrate/NurseryGrowthCertificate.lean`
2. `Foundation/Rung0_Substrate/ProtectedSubspaceGrowth.lean`
3. `Foundation/Rung0_Substrate/ApproximateProtectedRetention.lean`
4. `Foundation/Rung0_Substrate/MarginStablePhysicalSelection.lean`
5. `Foundation/Rung0_Substrate/BoundedPhysicalUpdateRefinement.lean`
6. `Foundation/Rung0_Substrate/EnergyAccountedLearningStep.lean`
7. `Foundation/Rung0_Substrate/TransactionalGrowthSemantics.lean`
8. `Foundation/Rung0_Substrate/PhysicalNurseryGrowthRefinement.lean`

Each path had multiplicity zero before and exactly one afterward. No existing scope entry was
deleted, reordered, duplicated, or rewritten.

## Receipt

The focused receipt is 3,378 bytes with SHA-256
`bd888fa3f02e2d60070d177e87b89256ae8f22d4092e2df4943d9fb158d7639f`.
It binds the exact WorkSpec, producer, authority commit/tree, command, environment, packet preimage,
and resulting packet. It records exit zero, 212-byte bounded stdout with SHA-256
`4a7b2e451c5304ffb882772de6e5008643d8864a680f9dad3c61faf19fe402b4`, and empty stderr with the
standard empty SHA-256. The embedded command independently checks canonical serialization,
pre-absence, exact ordered append, once-only multiplicity, and immutability of every non-scope
packet field.

No Lean or CI command was run or credited by this review.

## Claim ceiling

This Candidate provides permission topology only. It does not establish that any of the named paths
exists, compiles, contains a theorem, is safe, refines a device, accounts for energy, implements
rollback, enables continual learning, increases coherence, or gives the Nursery any capability.
Rank-to-physical-richness, ideal-to-device update, observation, energy, restoration, and rollback
bridges remain separate future obligations.

## Conclusion

The exact two-path Candidate inventory, ordered eight-path append, non-`write_scope` immutability,
receipt identity, and no-credit boundary all pass. The Candidate is suitable for one distinct
evidence Decision and guarded settlement.
