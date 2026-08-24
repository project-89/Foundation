# Calibrated device-learning bridge packet-scope software review

Verdict: **PASS**

Review target:

- Work: `lmw2-89e57e170cfec5ce13caa6f5ac7af38d`
- WorkSpec: `85f8189a6c86d5a886cd76e28f23bb1db9d8386bca4fde231cc1938b707f9f66`
- Candidate: `cddc3434973e53ac3ed2d42b00bb5d1055280a3c378da4d570a92f7af243b863`
- Candidate content commit/tree: `51e14f6ed23ce05eb49805c8f61327604db94aa3` / `ac12faf426d622272656cb783dd3aa12bb069915`
- Candidate publication: `a6d248059b3f9958cf0025df98c3c87acaad0799`
- Producer-close tip: `1a926335bbf1841d4d3254f1f5c76502795b219f`
- Operational receipt self-digest: `5e2fa099272916400cfa84c56e9a25d43b1d723c20479749fa4084ae0b67e105`

## Candidate topology and receipt custody

The Candidate content commit is the sole-parent child of clean authority commit
`39516dfb1d5d49a3aa07f0874e753c6e7b7544e9`; its sealed parent tree is
`c3370b6a03d8f50f7ef870ce12a44ab53d13d067`. The Candidate changes exactly two paths:

1. `program/packets/LM-CORE-RIG.json`
2. `experiments/lm_core/reconciliation/v2_receipts/lmw2-89e57e170cfec5ce13caa6f5ac7af38d/AMEND_CALIBRATED_DEVICE_LEARNING_BRIDGE_SOURCE_SCOPE.operational.json`

There is no source, theorem, registry, import, hypothesis, policy, architecture, or unrelated delta.
The affected closure is clean and reports only the required missing software review before this
review.

The focused receipt is 3,039 bytes with SHA-256
`eee477dd41a08712fd77b29ccfc5fe2edb4123903ef03f36016d23642c83104b`. It binds the exact
WorkSpec command and environment, exit zero, complete 203-byte stdout at SHA-256
`f49e07a499bf5170c9aea189cd3d31b7dbe705d0701e20be95ab33f464f7f198`, and empty stderr at
SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The external research-runtime receipt is 5,038 bytes. Its content-addressed self-digest recomputes
exactly as `5e2fa099272916400cfa84c56e9a25d43b1d723c20479749fa4084ae0b67e105` over the stable
receipt preimage without the embedded digest field. The full serialized receipt file has SHA-256
`45598e8d6f7a84670e28b412f758afdff182eb6d71960c49c156af101c492fd5`. It records
53.091141 seconds, exit zero, no signal, untruncated stdout/stderr, clean final Git status, empty
lifecycle errors, stopped activity, committed handoff, and the exact Candidate seal/publication.
Lean cache preparation is correctly recorded as not required for this packet-only operation.

## Exact packet amendment

The parent packet is stable sorted JSON, 8,137 bytes, SHA-256
`f5eaba64487d75d3aefb092eeb8ce45b99000645a6ad9c403ccaff1f37028652`. The Candidate packet is
stable sorted JSON, 8,207 bytes, SHA-256
`1395e077aa7a5b38390b4dcb5906283422a1a3f98e5794db05e371ee69cfd8b3`.

Semantic comparison establishes:

- every top-level field other than `write_scope` is exactly equal;
- the previous `write_scope` contains 71 entries;
- the Candidate `write_scope` contains 72 entries;
- the first 71 entries are byte-for-byte and order-for-order identical to the previous array;
- the sole appended final entry is
  `Foundation/Rung0_Substrate/CalibratedDeviceLearningBridge.lean`;
- that path was absent before and occurs exactly once afterward.

The textual diff agrees: the previous final
`PhysicalNurseryGrowthRefinement.lean` entry gains only the comma required by JSON, followed by the
single new path. No existing path is removed, reordered, rewritten, or duplicated.

The sealed command binds the exact packet preimage, requires stable canonical JSON, records all
non-`write_scope` fields before mutation, appends the path to a copied scope array, writes through an
exclusive temporary file and atomic replacement, and rechecks canonical bytes, semantic equality,
prefix preservation, and exact-one occurrence afterward. Its final sentinel explicitly grants
scope only.

## Claim ceiling

This Candidate authorizes only a future writer to place
`Foundation/Rung0_Substrate/CalibratedDeviceLearningBridge.lean` through the LM-CORE-RIG packet's
front door. It creates no such source and grants no source custody, theorem, Lean parse or build,
test, CI, calibration validity, measurement truth, device or skyrmion conformance, physical
coherence, energy or thermodynamic interpretation, physical restoration, integration,
Living Mind/Nursery capability, safety, or architecture-rung credit.

Any later source must receive its own exact byte seals, independent review, formal qualification,
and integration gates. The packet append is permission plumbing, not scientific evidence.

## Adversarial attacks

- **PACKET_PREIMAGE_SUBSTITUTION:** resisted by the exact 8,137-byte parent seal and stable-JSON
  check.
- **NON_SCOPE_FIELD_MUTATION:** resisted by semantic equality of every field except `write_scope`.
- **EXISTING_SCOPE_REWRITE_OR_REORDER:** resisted by exact prefix equality for all 71 prior paths.
- **DUPLICATE_OR_MULTI_PATH_APPEND:** resisted by the 71-to-72 length change, absent-before check,
  exact final entry, and exact-one occurrence after mutation.
- **CANDIDATE_DELTA_ESCAPE:** resisted by sole-parent ancestry and the exact packet-plus-receipt
  inventory.
- **SCOPE_PERMISSION_TO_SOURCE_OR_SCIENTIFIC_CREDIT:** resisted by the WorkSpec, command sentinel,
  runtime `credit: false`, absent source path, and explicit claim ceiling.

There are no punches. This PASS grants only the exact one-path packet-scope amendment authorized by
the WorkSpec. All source, formal, physical, empirical, capability, integration, safety, and
architecture claims remain separate future work.
